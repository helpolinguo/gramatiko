#!/usr/bin/env python3
"""The volume's automatic checks on the transcription.

To be run after EVERY batch of changes:

    python3 tools/checks.py            # everything
    python3 tools/checks.py 3 4 5      # only these checks

 1. Pagination conforms, zero "Overfull \\vbox", inventory of the
    "Overfull \\hbox" one by one.
 2. Line-by-line comparison between the composed PDF and the transcription.
 3. Every \\cc falls between two letters.
 4. No \\nl falls inside a word.
 5. No line begins with : ; ! ?
 6. No line begins with low punctuation or a closing parenthesis.
 7. Minimum effective margin over every page.
 8. Visual comparison at 300 dpi (builds the juxtapositions).

The transcription is the content of content/*.tex: the line breaks there
are all explicit, so the source file IS the survey of the facsimile.
"""
import os, re, sys, json, subprocess, glob, functools

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(P, 'content')
sys.path.insert(0, os.path.join(P, 'tools'))
import syllabify
import pair_up
import cache

RED, GREEN, YELLOW, RESET = '\033[31m', '\033[32m', '\033[33m', '\033[0m'


class Report:
    def __init__(self):
        self.lines = []
        self.failures = 0
        self.warnings = 0

    def ok(self, msg):
        self.lines.append((GREEN + 'OK  ' + RESET, msg))

    def ko(self, msg):
        self.failures += 1
        self.lines.append((RED + 'FAILED' + RESET, msg))

    def warn(self, msg):
        self.warnings += 1
        self.lines.append((YELLOW + 'NOTE' + RESET, msg))

    def print_out(self, title):
        print('\n=== %s ===' % title)
        for tag, m in self.lines:
            print('  %s %s' % (tag, m))


# --------------------------------------------------------------------
# Reading the transcription: the pages and their lines, as encoded
# --------------------------------------------------------------------
# Commands whose arguments must ALSO be thrown away: they set no text
# (type-size settings, vertical space, rules...).
SILENT = {
    'vspace': 1, 'vspace*': 1, 'hspace': 1, 'hspace*': 1, 'kern': 0,
    'fontsize': 2, 'setlength': 2, 'addvspace': 1, 'rule': 2,
    'includegraphics': 1, 'label': 1, 'phantom': 1, 'vskip': 0,
    'VUsaut': 1, 'VUfiletnote': 0, 'VUfilet': 1,
    # The GATHERING SIGNATURE is a bare digit at the foot of the page. It
    # belongs to no line of text: the facsimile detector does not see it (it
    # falls below the block), and on the composed side lines_pdf() discards
    # lines of a single character. Both sides therefore ignore it, and check 2
    # does not verify it -- a limit recorded in the journal. Without this
    # entry, the ordinate passed to the macro read as text: "168.74mm2".
    'VUsignature': 2,
    # Vertical settings: they set nothing, but their argument is a
    # dimension, which the transcription took for text (folio 30 opened on a
    # line "10.38pt").
    'VUinterlignePage': 1, 'VUblanc': 1, 'VUblancAlinea': 0,
    # The note leading of one page (folio 65): « 8.35pt » read as a line,
    # and folio 65 left align_notes, 44 lines transcribed for 43 composed.
    'VUinterligneNotePage': 1,
    # The white under the note rule of one page (121 pages): its length,
    # silent.
    'VUsautFiletPage': 1,
    # And the leading that does not open for an exponent (folios 94, 95, 100).
    'VUinterligneFixe': 0,
    # A table's brace carries no text: only its height and its vertical
    # displacement, two arguments both silent.
    'VUaccolade': 2, 'VUaccoladeD': 2,
    # THE END-OF-PART ORNAMENT is a bare rule: no text. Its single argument
    # is an ordinate, which the transcription read as the first line of folio
    # 114 ("147.14mm").
    'VUornement': 1,
    # THE ASTERISM is a bare ornament: three asterisks, no text. Its single
    # argument is an ordinate, which the transcription read as the first line
    # of folio 186.
    'VUasterismo': 1,
    # \VUpageNote sets nothing: it changes the type size and leading of the
    # whole page (leaf 208, the only page of the volume wholly at the size of
    # the notes). Its argument, "8.13pt", read as the first line of folio 204.
    'VUpageNote': 1,
    # THE HORIZONTAL BRACE of the tree on folio 220 carries no text: its
    # single argument is a width, which the transcription read as the
    # beginning of the row ("45.63mmPetrusPaulus...").
    'VUaccoladeH': 1,
    # Two settings that came after check 2 stopped looking (see check_2):
    # the front matter's rule, \VUfiletA[thickness]{ordinate}{width}, read
    # « 23.79mm12.70mm » before the title of the cover; and the size and
    # leading of a page set tight, \VUpageSerre{8.26pt}{7.95pt}, the first
    # line of the publisher's last two pages.
    'VUfiletA': 2, 'VUpageSerre': 2,
    # And the plates the front matter lays at an absolute ordinate: the
    # cover's vignette, \VUimageA{ordinate}{width}{file} -- « 104.72mm22.38mm
    # ornaments/vignette-3 » before « Editerio » --, and the portrait,
    # \VUplancheA[width]{ordinate}.
    'VUimageA': 3, 'VUplancheA': 1,
    # A local redefinition sets nothing either: the KONSTATO's signature
    # moves its date with \renewcommand{\VUsignatureX}{6.77mm}, and
    # « 6.77mm » read as a line of folio 4.
    'renewcommand': 2,
}
# Commands whose first N arguments are thrown away, keeping the last.
SKIP_THEN_TEXT = {'VUnotes': 1, 'VUserre': 1,
                    # A correction: the letter as printed, then the letter
                    # the PDF sets -- « acuatico », « acuático ».
                    'VUcorrige': 1,
                    # Tables: the surveyed abscissa, then the matter.
                    'VUcase': 1, 'VUdecale': 1,
                    # A title narrowed to the facsimile's width, then the
                    # title: « 0.668KOMPLETA GRAMATIKO DETALOZA ». A line
                    # set flush right short of the margin, then the line:
                    # « 3.47mmL. de Beaufront. » Both came after check 2
                    # stopped looking.
                    'VUetroit': 1, 'VUauFer': 1,
                    # The word space of a title line, widened by a measured
                    # length, then the line (leaf 7).
                    'VUespaceMots': 1}
# Commands whose argument is kept (it carries text).
SPEAKING = {'textbf', 'textit', 'textsc', 'emph', 'textrm', 'MakeUppercase',
             'textsuperscript'}
# Commands WITHOUT an argument that nonetheless set a character. The
# transcription erased them outright, so that check 2 declared a properly
# composed sign lost: at folio 199, the facsimile's STRAIGHT single quote
# -- a true vertical stroke, distinct from the turned comma of folio 201 --
# is written \textquotesingle; it disappeared on the transcription side and
# survived on the PDF side.
LITERALS = {'textquotesingle': "'",
              # ESCAPED BRACES ARE SET. At folio 220 the text cites the signs
              # themselves -- "Embracili \{\}" -- and the transcription erased them
              # outright, so that check 2 opposed "Embracili uzesas" to "Embracili {}
              # uzesas" on a page that was right.
              '{': '{', '}': '}',
              # AND THE AMPERSAND: folio 232's catalogue, « Carmichael \&
              # Cecil », « Feder \& J. », lost it on the transcription side.
              '&': '&'}
# \VUracine[index]: the sign the PDF's ActualText gives -- the same table
# as ROOT_SIGNS in tools/html.py and the \ifcase in the preamble.
ROOT_SIGNS = {'': '\u221a', '2': '\u221a', '3': '\u221b', '4': '\u221c'}
CMD = re.compile(r'\\([a-zA-Z@]+\*?|.)')


def _skip_group(s, i):
    """i points at '{': returns (contents, index after '}')."""
    depth, j = 0, i
    while j < len(s):
        if s[j] == '{':
            depth += 1
        elif s[j] == '}':
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        elif s[j] == '\\':
            j += 1
        j += 1
    return s[i + 1:], len(s)


def _skip_opt(s, i):
    if i < len(s) and s[i] == '[':
        j = s.find(']', i)
        return j + 1 if j >= 0 else i
    return i


def plain_text(s):
    """Strips the LaTeX markup and keeps only the text actually set."""
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c == '%':
            j = s.find('\n', i)
            i = len(s) if j < 0 else j + 1
            continue
        if c == '\\':
            m = CMD.match(s, i)
            if not m:
                i += 1
                continue
            name = m.group(1)
            j = m.end()
            if name in (',', ' ', ';', ':', '!'):
                out.append(' ' if name in (',', ' ') else '')
                i = j
                continue
            if name in LITERALS:
                out.append(LITERALS[name])
                i = j
                if i < len(s) and s[i] == '{' and s[i + 1:i + 2] == '}':
                    i += 2          # the {} that protects the following space
                continue
            while j < len(s) and s[j] in ' \n\t':
                j += 1
            if name == 'VUracine':
                # THE ROOT OF FOLIO 100. The PDF gives « ∛2 », the
                # ActualText \VUracine sets; read as an unknown command it
                # gave « 2 », and check 2 set the one against the other.
                index = ''
                if s.startswith('[', j):
                    k = s.find(']', j)
                    index, j = s[j + 1:k].strip(), k + 1
                if j < len(s) and s[j] == '{':
                    inner, j = _skip_group(s, j)
                    out.append(ROOT_SIGNS.get(index, index + '√')
                               + plain_text(inner))
                i = j
                continue
            j = _skip_opt(s, j)
            if name in SILENT:
                for _ in range(SILENT[name]):
                    if j < len(s) and s[j] == '{':
                        _, j = _skip_group(s, j)
                i = j
                continue
            if name in SKIP_THEN_TEXT:
                for _ in range(SKIP_THEN_TEXT[name]):
                    if j < len(s) and s[j] == '{':
                        _, j = _skip_group(s, j)
                    while j < len(s) and s[j] in ' \n\t':
                        j += 1
                if j < len(s) and s[j] == '{':
                    inner, j = _skip_group(s, j)
                    # Space BEFORE the contents of a table cell: two neighbouring
                    # \VUcase ran together, and "... persono :" followed by "me"
                    # formed the token ":me", which the comparison of rows could
                    # recognise neither as a brace artefact nor as text.
                    out.append((' ' if name in ('VUcase', 'VUdecale') else '')
                               + plain_text(inner))
                i = j
                continue
            if name in SPEAKING:
                if j < len(s) and s[j] == '{':
                    inner, j = _skip_group(s, j)
                    out.append(plain_text(inner))
                i = j
                continue
            i = j          # command with no textual effect (\centering, \par...)
            continue
        if c in '{}':
            i += 1
            continue
        out.append(c)
        i += 1
    return ''.join(out)


# \VUcentreDA{ordinate}{shift}{size}{spacing}{text}: a line of the KONSTATO's
# signatures, at its own ordinate and off the centre -- an apparatus line,
# which came after check 2 stopped looking.
APPARATUS = {'VUcentreA': 4, 'VUcentre': 3, 'VUtitre': 3, 'VUsoustitre': 3,
             'VUcentreDA': 5, 'VUcaseA': 5}
# \VUcaseA{ordinate}{width}{size}{left}{right}: the cover's foot, two texts
# on one line -- « Imprimita en Luxemburg. » and « Preco : 2 Suisa Franki. ».
TEXT_ARGS = {'VUcaseA': 2}
# A LINE LAID AT AN ABSOLUTE ORDINATE stands where its ordinate puts it, not
# where the transcription writes it: folio 176's « FINO. » is written after
# the text, and set under the note; the KONSTATO's signatures and « Opinioni
# pri Ido. » are written before the text, and set inside or below it. Such a
# line is marked (\x05); check 2 looks for it where the composed page has it.
ABSOLUTE = {'VUcentreA', 'VUcentreDA', 'VUcaseA'}


def _dated_signature(body):
    """\\VUsignature{ordinate}{mark} lays a gathering's signature -- a
    digit, which check 2 does not verify (SILENT) -- and, once, a date: the
    KONSTATO's « 15 julio 1925. », moved by \\renewcommand{\\VUsignatureX}.
    A signature that carries a letter is a line of its own, at its own
    ordinate (ABSOLUTE)."""
    out, i = [], 0
    while True:
        j = body.find('\\VUsignature', i)
        if j < 0:
            out.append(body[i:])
            break
        k = j + len('\\VUsignature')
        if body[k:k + 1].isalpha():          # \VUsignatureX, the setting
            out.append(body[i:k])
            i = k
            continue
        args, m = [], k
        for _ in range(2):
            while m < len(body) and body[m] in ' \n\t':
                m += 1
            if m < len(body) and body[m] == '{':
                a, m = _skip_group(body, m)
                args.append(a)
        if len(args) == 2 and re.search(r'[A-Za-z]', plain_text(args[1])):
            out.append(body[i:j] + '\x02\x05' + args[1] + '\x02' + r'\nl')
            i = m
        else:
            out.append(body[i:k])
            i = k
    return ''.join(out)


def unfold_apparatus(body):
    """Each apparatus line (\\VUcentreA{y}{size}{spacing}{text},
    \\VUcentre{size}{spacing}{text}) is a line of the facsimile in its own
    right: we reduce it to "text\\nl" so that the transcription stays
    uniformly a run of lines. Only the LAST argument carries text; the
    preceding ones are measurements."""
    out, i = [], 0
    while i < len(body):
        cands = [(body.find('\\' + name, i), name) for name in APPARATUS]
        cands = [(j, name) for j, name in cands if j >= 0]
        if not cands:
            out.append(body[i:])
            break
        # the nearest, and at equal position the longest (VUcentreA before
        # VUcentre, whose name is a prefix)
        j, name = min(cands, key=lambda t: (t[0], -len(t[1])))
        out.append(body[i:j])
        k = j + 1 + len(name)
        texts = []
        for a in range(APPARATUS[name]):
            while k < len(body) and body[k] in ' \n\t':
                k += 1
            if k < len(body) and body[k] == '{':
                arg, k = _skip_group(body, k)
                if a >= APPARATUS[name] - TEXT_ARGS.get(name, 1):
                    texts.append(arg)
        mark = '\x05' if name in ABSOLUTE else ''
        out.append('\x02' + mark + ' '.join(texts) + '\x02' + r'\nl')
        i = k
    return ''.join(out)


def move_notes(body):
    """The block of notes is declared at the HEAD of the page (it is placed
    at an absolute ordinate), but it is set at the FOOT of the page. Check
    2 compares in visual order: we therefore move it back to the end."""
    j = body.find('\\VUnotes')
    if j < 0:
        return body
    k = j + len('\\VUnotes')
    # \VUnotes has taken an OPTIONAL ARGUMENT (the width of the rule, null
    # on leaf 208, the only page of the volume whose note carries none).
    # Without this skip, "[0pt]" and the ordinate fell into the text of the
    # first line surveyed.
    while k < len(body) and body[k] in ' \n\t':
        k += 1
    k = _skip_opt(body, k)
    for _ in range(2):
        while k < len(body) and body[k] in ' \n\t':
            k += 1
        if k < len(body) and body[k] == '{':
            _, k = _skip_group(body, k)
    return body[:j] + body[k:] + '\n\n\x03' + body[j:k]


def _unfold_rows(body):
    """\\VUrang{...} -> its contents, followed by a \\nl."""
    out = []
    i = 0
    while True:
        j = body.find('\\VUrang{', i)
        if j < 0:
            out.append(body[i:])
            break
        out.append(body[i:j])
        contents, k = _skip_group(body, j + len('\\VUrang'))
        # \x04 marks the line as a table row: its white space is measured
        # spacing, not content.
        out.append('\x04' + contents + '\\nl')
        i = k
    return ''.join(out)


def _unfold_index(body):
    """\\VUindex[opt]{entry}{number} -> "entry number", followed by a \\nl.

    Each entry of the TABELO is ONE line of the facsimile. Without this
    unfolding, plain_text chained them all into the same surveyed line, and
    check 2 opposed the twenty-six entries of folio 225 to the single
    "Pagini." of the composed page.
    They are marked as table rows (\\x04): their white space is measured
    spacing, not content, and their first character is not subject to the
    line-break rules.
    """
    out, i = [], 0
    while True:
        j = len(body)
        # \VUindexLarge, added for the catalogues of folio 232 (whose leader
        # dots have a pitch three times wider), must be unfolded like the other
        # two. Omitted here, its lines are not marked as rows, and the
        # line-opening checks see five "stray spaces" in them.
        for name in ('\\VUindexNu', '\\VUindexLarge', '\\VUindex'):
            k = body.find(name, i)
            # \VUindex must not swallow \VUindexNu or \VUindexRenfoncement
            while k >= 0 and body[k + len(name):k + len(name) + 1].isalpha():
                k = body.find(name, k + 1)
            if k >= 0 and k < j:
                j, which = k, name
        if j >= len(body):
            out.append(body[i:])
            break
        out.append(body[i:j])
        k = j + len(which)
        k = _skip_opt(body, k)
        entry, k = _skip_group(body, k)
        number, k = _skip_group(body, k)
        # \x06: an entry of the Tabelo, which has no brace (check 2).
        out.append('\x04\x06' + entry + ' ' + number + '\\nl')
        i = k
    return ''.join(out)


_BREAK = re.compile(r'\\(?:nl|cc)\b')


def _ruled_lines(body):
    """Marks the lines a ruling re-set, and those it ADDED.

    FOLIO 16 HAS ONE LINE MORE THAN 1925, by ruling: « merkûrdio » added to
    the days of the week, the line breaks in « satûr- / dio (3). » (journal,
    « Satûr- / dio »). A \\VUcorrige whose second argument holds more line
    breaks than its first adds that many lines: each line its second
    argument touches is marked re-set (\\x0e) -- its words are not 1925's,
    and its ink cannot be set against 1925's line -- and each line after
    one of the extra breaks is marked ADDED (\\x08): it has no line of 1925
    at all. The extra breaks are taken to be the last ones. The only such
    correction so far is folio 16's.
    """
    out, i = [], 0
    while True:
        j = body.find('\\VUcorrige', i)
        if j < 0:
            out.append(body[i:])
            break
        k = j + len('\\VUcorrige')
        if body[k:k + 1].isalpha():
            out.append(body[i:k])
            i = k
            continue
        m = k
        while m < len(body) and body[m] in ' \n\t':
            m += 1
        if body[m:m + 1] != '{':
            out.append(body[i:k])
            i = k
            continue
        first, m = _skip_group(body, m)
        while m < len(body) and body[m] in ' \n\t':
            m += 1
        if body[m:m + 1] != '{':
            out.append(body[i:k])
            i = k
            continue
        start = m
        second, m = _skip_group(body, m)
        extra = len(_BREAK.findall(second)) - len(_BREAK.findall(first))
        if extra <= 0:
            out.append(body[i:m])
            i = m
            continue
        cuts = [b.end() for b in _BREAK.finditer(second)]
        marked, p = [], 0
        for n, c in enumerate(cuts):
            marked.append(second[p:c] + '\x0e'
                          + ('\x08' if n >= len(cuts) - extra else ''))
            p = c
        marked.append(second[p:])
        out.append(body[i:start] + '{\x0e' + ''.join(marked) + '}')
        i = m
    return ''.join(out)


def read_transcription():
    """Returns [{'file','folio','lines':[{'text','break'}...]}, ...]

    break = 'cc' if the line ends on a hyphen of division,
            'nl' if it ends without a hyphen,
            None for the last line of a paragraph."""
    pages = []
    for fp in sorted(glob.glob(os.path.join(CONTENT, '*.tex'))):
        src = open(fp, encoding='utf-8').read()
        for m in re.finditer(
                r'\\begin\{VUpage\}(?:\[([^\]]*)\])?\{([^}]*)\}(.*?)\\end\{VUpage\}',
                src, re.S):
            leaf, folio, body = (m.group(1) or '').strip(), m.group(2).strip(), m.group(3)
            body = _ruled_lines(move_notes(body))
            # A PAGE SET TIGHT IS LETTER-SPACED FROM \VUpageSerre ON (leaves 4,
            # 237, 238; the preamble's \VUtrackingSerre): its lines are compared
            # without their spaces, like the notes'. pdftotext reads the
            # tracking as a space where the font changes -- « S ro », « IX e »,
            # « Studien . » -- where the PDF has none.
            body = body.replace('\\VUpageSerre', '\x07\\VUpageSerre')
            body = unfold_apparatus(_dated_signature(body))
            # An end of paragraph is an end of line: the transcription must see it.
            # An end of paragraph IS an end of line, but it is not a \nl: the line
            # there is short, not justified. Confusing the two made the check on line
            # endings unusable, every end of paragraph being claimed "full".
            # A table row is a line: \VUrang{...} returns its contents followed by an
            # end of line. Without this the transcription saw the six rows of the
            # table of folio 31 as a single line.
            body = _unfold_rows(body)
            body = _unfold_index(body)
            body = re.sub(r'\n[ \t]*\n', r'\\pf' + '\n', body)
            lines = []
            # we split on \nl and \cc, keeping which one did the breaking
            pieces = re.split(r'(\\nl\b|\\cc\b|\\pf\b)', body)
            current = ''
            in_note = [False]
            in_serre = [False]
            for k in range(0, len(pieces)):
                p = pieces[k]
                if p in (r'\nl', r'\cc', r'\pf'):
                    lines.append({'brut': current.replace('\x08', '').replace('\x0e', '').replace('\x05', '').replace('\x06', '').replace('\x07', ''),
                                   'absolute': '\x05' in current,
                                   'index': '\x06' in current,
                                   'text': plain_text(current.replace('\x08', '').replace('\x0e', '').replace('\x02', '').replace('\x03', '').replace('\x04', '').replace('\x05', '').replace('\x06', '').replace('\x07', '')).strip(),
                                   'apparat': '\x02' in current,
                                   'rang': '\x04' in current,
                                   'note': in_note[0] or '\x03' in current,
                                   'serre': in_serre[0] or '\x07' in current,
                                   'reset': '\x0e' in current,
                                   'added': '\x08' in current,
                                   'break': p[1:]})   # 'nl', 'cc' or 'pf'
                    if '\x03' in current:
                        in_note[0] = True
                    if '\x07' in current:
                        in_serre[0] = True
                    current = ''
                else:
                    current += p
            if plain_text(current).strip():
                lines.append({'brut': current.replace('\x08', '').replace('\x0e', '').replace('\x05', '').replace('\x06', '').replace('\x07', ''),
                               'absolute': '\x05' in current,
                               'index': '\x06' in current,
                               'text': plain_text(current.replace('\x08', '').replace('\x0e', '').replace('\x02', '').replace('\x03', '').replace('\x04', '').replace('\x05', '').replace('\x06', '').replace('\x07', '')).strip(),
                               'apparat': '\x02' in current,
                               'rang': '\x04' in current,
                               'note': in_note[0] or '\x03' in current,
                               'serre': in_serre[0] or '\x07' in current,
                               'reset': '\x0e' in current,
                               'added': '\x08' in current,
                               'break': None})
            pages.append({'fichier': os.path.basename(fp), 'folio': folio,
                          'leaf': leaf, 'lines': lines})
    return pages


# --------------------------------------------------------------------
# Check 1 -- pagination and overflows
# --------------------------------------------------------------------
def check_1(pages, r):
    log = os.path.join(P, 'gramatiko.log')
    if not os.path.exists(log):
        r.ko('gramatiko.log missing: the document has not been compiled')
        return
    txt = open(log, encoding='utf-8', errors='replace').read()
    vbox = re.findall(r'Overfull \\vbox \(([\d.]+)pt too high\)', txt)
    hbox = re.findall(r'Overfull \\hbox \(([\d.]+)pt too wide\)[^\n]*', txt)
    if vbox:
        r.ko('%d « Overfull \\vbox » : %s' % (len(vbox), ', '.join(vbox[:8])))
    else:
        r.ok('no « Overfull \\vbox »')
    if hbox:
        r.warn('%d « Overfull \\hbox » — inventory in tools/hbox.txt'
             % len(hbox))
        with open(os.path.join(P, 'tools', 'hbox.txt'), 'w') as fh:
            for i, h in enumerate(re.findall(
                    r'(Overfull \\hbox[^\n]*\n(?:[^\n]*\n){0,2})', txt), 1):
                fh.write('%3d. %s\n' % (i, h.strip()))
    else:
        r.ok('no « Overfull \\hbox »')
    pdf = os.path.join(P, 'gramatiko.pdf')
    if os.path.exists(pdf):
        out = subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout
        npages = int(re.search(r'Pages:\s+(\d+)', out).group(1))
        if npages == len(pages):
            r.ok('pagination conforms: %d pages composed for %d pages transcribed'
                 % (npages, len(pages)))
        else:
            r.ko('pagination: %d pages composed for %d pages transcribed'
                 % (npages, len(pages)))


# --------------------------------------------------------------------
# Check 2 -- line-by-line comparison, PDF <-> transcription
# --------------------------------------------------------------------
def _norm(s):
    s = s.replace('\u00a0', ' ').replace('\u2019', "'").replace('\u2018', "'")
    # The grave accent of the LaTeX source IS the opening single quote: at
    # folio 201 the facsimile carries a turned comma, which is written « ` »
    # and which pdftotext renders « ' ». Without this line the check opposed
    # « ` Qua » to « ' Qua » on a page that was right.
    s = s.replace('`', "'")
    s = s.replace('\u201c', '"').replace('\u201d', '"')
    s = s.replace('\u2014', '--').replace('\u2013', '--')
    s = s.replace('---', '--')          # em dash as encoded in the LaTeX source
    # pdftotext inserts a space after a superscript: "IV^a , Papo". A space
    # before a comma or a full stop is never correct in this work -- French
    # spacing applies only to ; : ! ? -- so removing it can mask no real
    # defect.
    # The same reason for the CLOSING PARENTHESIS: "(1,000,000^2 )". The
    # space pdftotext puts after a superscript falls where the table of folio
    # 94 has one. A space before ")" is never correct here, and check 6
    # already verifies that no line BEGINS with a closing parenthesis:
    # nothing is masked.
    s = re.sub(r'\s+([,.)])', r'\1', s)
    # And likewise AFTER an OPENING parenthesis. At folio 204 pdftotext
    # renders "( beluli)" where the source writes "(beluli)": the space is
    # born of the passage from bold to roman just before, like the one it
    # puts after a superscript. A space after "(" is never correct in this
    # work, so removing it masks nothing real.
    s = re.sub(r'\(\s+', '(', s)
    # THE TABELO'S LEADER DOTS are not content: they are typographic
    # filling, laid by \leaders. The transcription writes the entry and its
    # number, the composed page interposes thirty dots. No text in the volume
    # carries six dots in a row -- the longest is "(...)" from folio 219,
    # which has three.
    s = re.sub(r'\.{6,}', ' ', s)
    # FRENCH SPACING, on the other hand, is REAL on both sides -- but it is
    # neither written in the source nor rendered reliably. The source writes
    # "if;"; it is \VUespacePonct that lays the space at the moment of
    # setting. The transcription reads the source and returns "if;". That
    # left pdftotext, which announces the space only when it exceeds its
    # geometric threshold: after a roman letter it does not see it, after an
    # italic -- whose correction is added to the space -- it does. Hence two
    # failures at folios 90 and 91, "E. if ;" against "E. if;", on perfectly
    # correct pages.
    #
    # We therefore normalise on BOTH sides. What that costs can be named: the
    # check can no longer see a missing French space. But it cannot be
    # missing on ONE line: it comes from a macro laid once for the whole
    # volume, and folio 12 verified it by eye. A global defect stays visible,
    # a local one is impossible -- the normalisation therefore masks nothing
    # real.
    s = re.sub(r'\s+([;:!?])', r'\1', s)
    s = s.replace('\u00ab', '<<').replace('\u00bb', '>>')
    s = re.sub(r'\s+', ' ', s)
    return s.strip()


def hidden_mark():
    """The hidden mark's text, as a pattern that lets pdftotext space its
    letters or not."""
    t = open(os.path.join(P, 'preamble.tex'), encoding='utf-8').read()
    m = re.search(r'\\newcommand\{\\VUmarque\}\{([^{}]*)\}', t)
    letters = [c for c in m.group(1) if not c.isspace()]
    return re.compile(r'\s*'.join(re.escape(c) for c in letters))


MARK = hidden_mark()


def lines_pdf():
    """Lines of the composed PDF, page by page, via pdftotext -layout."""
    pdf = os.path.join(P, 'gramatiko.pdf')
    if not os.path.exists(pdf):
        return None
    out = subprocess.run(['pdftotext', '-layout', '-enc', 'UTF-8', pdf, '-'],
                         capture_output=True, text=True).stdout
    # THE SOFT HYPHEN. tools/tags.py gives the hyphen of division (\cc) the
    # text U+00AD, as the PDF format prescribes, and pdftotext reads it so;
    # the page draws a hyphen, and the transcription's line ends on one.
    out = out.replace('\u00ad', '-')
    # The braces of the tables come from the mathematical extension font,
    # which has no Unicode counterpart; pdftotext renders them as control
    # characters (0x1A, 0x08). A line containing nothing else then appeared
    # non-empty, shifted all the following ones, and check 2 declared
    # "<missing>" on a page that was nonetheless right (folio 31).
    # A table brace is taller than a line: pdftotext gives it a line of its
    # own. It comes out as some arbitrary character, according to the font
    # and the piece of brace used -- 0x1A, 0x08, "(" and "n" have all been
    # seen. A list of characters to discard therefore does not hold; the
    # sure criterion is STRUCTURAL: the stray line carries only ONE
    # character. The volume has no legitimate line of a single character --
    # the shortest surveyed has five ("rozi."). Those lines shifted all the
    # following ones, and check 2 declared "missing" on a page that was
    # nonetheless right.
    # THE HIDDEN MARK (\VUmarque, the preamble's section 6) is on every
    # page, unpainted and 0.4 pt high -- and pdftotext reads it like any
    # text, letter-spaced or not, on a line of its own or run into one. It
    # is not a line of the facsimile: it goes, its text read from the
    # preamble, where it is set.
    out = MARK.sub('', out)
    # THE ASTERISM, once laid correctly, takes a line to itself. As long as
    # its two rows fell 63 px apart -- the fault corrected in the preamble --
    # the upper row stuck to the neighbouring text and pdftotext did not
    # separate them. Laid correctly, it comes out as "*" then "* *", which
    # net() reduces to "***": one more line on the composed side, which
    # shifted all the following ones and made check 2 fail on two pages that
    # were nonetheless right (folios 186 and 207).
    # The volume has no line of text made of asterisks alone.
    ASTERISM = re.compile(r'^[*\s]+$')
    LETTER = re.compile(r'[0-9A-Za-zÀ-ÿ]')
    POINTS = re.compile(r'^[.\s]+$')

    def strip_stray(l):
        t = ''.join(c for c in l if c >= ' ' or c == '\t').strip()
        if len(t) <= 1 or ASTERISM.match(t):
            return ''
        # THE HORIZONTAL BRACE breaks into several pieces, and pdftotext throws
        # them onto a line of their own: "}|      {" at folio 220. The
        # single-character rule, written for the VERTICAL brace, does not catch
        # them -- there are two.
        # The sure criterion stays structural: a line of this volume always
        # carries a letter or a digit. The only exception is a row of dots in a
        # plate, which must be kept.
        if not LETTER.search(t) and not POINTS.match(t):
            return ''
        return t
    return [[strip_stray(l) for l in pg.split('\n') if strip_stray(l)]
            for pg in out.split('\f')[:-1]]


def check_2(pages, r):
    # THE PAGES OF THE COMPOSED PDF ARE `composed`, AND A PAGE'S LINES `got`.
    # When the toolchain passed into English (1bd6801, 25 August 2026) both
    # became `got`: the first page was compared with its own lines, and every
    # page after it with the characters of the first's -- folio 2 with « G ».
    # Check 2 failed on every page from then on, and checked nothing.
    composed = lines_pdf()
    if composed is None:
        r.ko('gramatiko.pdf missing')
        return
    gaps = 0
    for i, pg in enumerate(pages):
        lg = [l for l in pg['lines'] if l['text']]
        expected = [_norm(l['text'] + ('-' if l['break'] == 'cc' else '')) for l in lg]
        got = [_norm(x) for x in (composed[i] if i < len(composed) else [])]
        # an apparatus line is letter-spaced: the white space in it is a
        # typographic effect, not content. We compare it with the spaces removed.
        # The apparatus lines AND the notes are letter-spaced: pdftotext reads
        # the tracking as a space ("vokali e , o"). The white space in them is a
        # typographic effect, not content: we compare without it.
        # A table row is also compared with spaces removed: its gaps are
        # geometric (\VUcase), not word spaces.
        # And the pages set tight, letter-spaced since 29 November 2026
        # (read_transcription, \x07).
        matched_pairs = [l.get('apparat') or l.get('note') or l.get('rang') or l.get('serre') for l in lg]
        # the composed folio appears at the head: we exclude it from the comparison
        if got and re.fullmatch(r'--\s*\d*\s*--', got[0]):
            got = got[1:]
        # A LINE AT AN ABSOLUTE ORDINATE (ABSOLUTE, above) is moved to where
        # the composed page has it -- if it has it once, and word for word:
        # otherwise it stays where it is written, and is reported there.
        # All are taken out first, then put back in the order of the page:
        # moved one by one, each shifted the next.
        moves = []
        for k, line in enumerate(lg):
            if line.get('absolute'):
                want = expected[k].replace(' ', '')
                at = [q for q, x in enumerate(got) if x.replace(' ', '') == want]
                if len(at) == 1:
                    moves.append((at[0], k))
        if moves:
            taken = {k for _, k in moves}
            put = sorted((q, lg[k], expected[k]) for q, k in moves)
            expected = [e for k, e in enumerate(expected) if k not in taken]
            lg = [l for k, l in enumerate(lg) if k not in taken]
            for q, line, e in put:
                lg.insert(q, line)
                expected.insert(q, e)
        matched_pairs = [l.get('apparat') or l.get('note') or l.get('rang') or l.get('serre') for l in lg]
        cmp_a = [x.replace(' ', '') if (k < len(matched_pairs) and matched_pairs[k]) else x
                 for k, x in enumerate(expected)]
        cmp_b = [x.replace(' ', '') if (k < len(matched_pairs) and matched_pairs[k]) else x
                 for k, x in enumerate(got)]
        # An element laid between two lines (\VUdecale) leaves the row as far as
        # pdftotext is concerned, which throws it onto a line of its own: at
        # folio 31, "de o ek" detached itself from the row "Supereso maxim". The
        # element IS indeed between two lines in the facsimile; this is therefore
        # not an error of composition but a limit of the extraction. We rejoin
        # the pieces, and only so long as that brings us nearer the
        # transcription: if the union does not give the expected text, the
        # discrepancy is reported as before.
        # Braces come out of pdftotext as arbitrary isolated characters -- "(",
        # "n", "o" according to the piece of font -- and they mingle with the
        # words of the row when they fall at their height. No list of characters
        # distinguishes them.
        # We therefore compare the rows WITHOUT THEIR ONE-LETTER TOKENS, on both
        # sides. What that costs is real and must be said: the "o" of "de o ek"
        # is no longer verified by check 2 at folio 31. All the rest of the row
        # is.
        def _without_short_tokens(t, index=False):
            # On a row, any run of dots is a LEADER, never text: the threshold of
            # six dots in _norm, set to spare the "(...)" of folio 219, let through
            # the two or three dots that survive at the edge of a tight column. Here
            # we can be strict, because no index entry carries two dots in a row.
            t = re.sub(r'\.{2,}', ' ', t)
            # AND THE STOP THAT ENDS AN ENTRY touches the leader dots: on the
            # composed page « Kofman. » and the dots after it are one run, and
            # it goes with them (folio 232). It goes on both sides: a stop
            # just before a row's last number is not verified.
            t = re.sub(r'\.\s+(?=\d[\d.,]*$)', ' ', t)
            # AN ENTRY OF THE TABELO HAS NO BRACE, and keeps its one-letter
            # tokens: folio 232's small capitals « Kaneff » come out of
            # pdftotext as « K aneff », and the « K » went.
            if index:
                return ''.join(t.split())
            return ''.join(m for m in t.split() if len(m) > 1)
        # THE INDICES OF THE COMPOSED PAGE ARE NOT THOSE OF THE TRANSCRIPTION.
        # pdftotext breaks a table row into several lines; the moment it adds
        # one, got[k] and lg[k] no longer designate the same matter. Stripping
        # got[k] according to lg[k].row therefore left row lines unstripped, the
        # rejoining of the pieces failed, and the check accused folio 31 of
        # having lost "minim" -- on a page unchanged for weeks.
        # Here we strip only the TRANSCRIPTION, whose indices are sure; the
        # composed page is stripped below, at the moment of comparison, where we
        # know which row it faces.
        for k, l in enumerate(lg):
            if l.get('rang') and k < len(expected):
                expected[k] = _without_short_tokens(expected[k], l.get('index'))
        weak_rows = sum(1 for l in lg if l.get('rang'))
        if weak_rows:
            r.warn('folio %s: %d table row(s) compared without their '
                 'one-letter tokens (the braces come out of pdftotext '
                 'en caracteres isoles)'
                 % (pg['folio'] or ('f%s' % pg.get('leaf')), weak_rows))
        cmp_a = [x.replace(' ', '') if (k < len(matched_pairs) and matched_pairs[k]) else x
                 for k, x in enumerate(expected)]
        cmp_b = [x.replace(' ', '') if (k < len(matched_pairs) and matched_pairs[k]) else x
                 for k, x in enumerate(got)]
        row = [l.get('rang') for l in lg]
        k = 0
        while k < len(cmp_b) and k < len(cmp_a):
            # A SIGN THROWN OFF ITS BASELINE: pdftotext sets on a line of its
            # own a superscript that opens a line -- folio 175's « S^ro » gave
            # « ro », then « S Pivet... » -- or a number in a font whose box is
            # taller -- folio 230's « 122 », four lines above « Prefixi : ».
            # A composed line of one token of three characters or fewer is put
            # back into the next one, at the place where that gives the
            # transcribed line, and only then. Only on a line compared without
            # its spaces (an apparatus line, a note, a row): the place of a
            # space is not in question there.
            if (cmp_b[k] != cmp_a[k] and k + 1 < len(cmp_b)
                    and k < len(matched_pairs) and matched_pairs[k]
                    and len(got[k].split()) == 1 and len(cmp_b[k]) <= 3):
                head = cmp_b[k + 1].replace(' ', '')
                fits = [p for p in range(len(head) + 1)
                        if head[:p] + cmp_b[k] + head[p:] == cmp_a[k]]
                if fits:
                    p = fits[0]
                    cmp_b[k] = got[k] = head[:p] + cmp_b[k] + head[p:]
                    del cmp_b[k + 1], got[k + 1]
                    continue
            if k < len(row) and row[k]:
                # stripping the composed page: here, and only here, do we know
                # that this line faces a row.
                bare = _without_short_tokens(got[k], lg[k].get('index'))
                if bare != cmp_b[k]:
                    cmp_b[k], got[k] = bare, bare
                if (cmp_b[k] != cmp_a[k] and cmp_a[k].startswith(cmp_b[k])
                        and k + 1 < len(cmp_b)):
                    cmp_b[k] += _without_short_tokens(got[k + 1], lg[k].get('index'))
                    got[k] = cmp_b[k]
                    del cmp_b[k + 1], got[k + 1]
                    continue
            k += 1
        # A PIECE REJOINED SHIFTS THE COMPOSED LINES AFTER IT, and each was
        # stripped of its spaces or not by the transcribed line facing it
        # BEFORE the shift. At folio 31, the table's « de o ek », rejoined,
        # left the body line after the table compared without its spaces
        # against a line with them -- a failure check 2 could not name, its
        # report comparing what faces what now. It is decided again, now.
        cmp_b = [x.replace(' ', '') if (k < len(matched_pairs) and matched_pairs[k]) else x
                 for k, x in enumerate(got)]
        if cmp_a != cmp_b:
            gaps += 1
            n = max(len(expected), len(got))
            for k in range(n):
                a = expected[k] if k < len(expected) else '<missing>'
                b = got[k] if k < len(got) else '<missing>'
                if k < len(matched_pairs) and matched_pairs[k]:
                    a, b = a.replace(' ', ''), b.replace(' ', '')
                if a != b:
                    r.ko('page %s (folio %s), line %d\n        transcribed: %s\n        composed   : %s'
                         % (i + 1, pg['folio'], k + 1, a, b))
                    break
    if not gaps:
        r.ok('the %d composed pages are line for line identical to the transcription'
             % len(pages))



# --------------------------------------------------------------------
# Check 12 -- each note is a PARAGRAPH
# --------------------------------------------------------------------
# THREE RELAPSES, ALWAYS THE SAME. At folios 59-63, then 74, then 93, then
# 106, I chained the notes of a block with \nl instead of treating them as
# paragraphs. The facsimile indents the first word of each: they are
# paragraphs, never extra lines.
#
# Check 10 catches it every time -- but AFTER the fact, and by an indirect
# symptom ("the transcription gives it full but it is only 17 %"). We
# therefore measure the thing itself, and name it.
#
# Facsimile side: within the block of notes, a line that OPENS a note is
# indented. We count the lines whose abscissa exceeds the margin by at
# least MIN_INDENT.
#
# THE MARGIN IS NOT TAKEN FROM THE BLOCK OF NOTES ALONE. It was taken
# there as the minimum of the note lines' abscissas -- which assumes that
# at least one line of the block is at the margin, that is that at least
# one note occupies two lines. At folio 114, the two notes each fit on one
# line and are therefore both indented: the minimum was the indent itself,
# the gap fell to zero, and the check accused a page of \nl that carried
# none.
#
# AND IT IS NOT TAKEN FROM THE BODY ALONE EITHER. First remedy tried:
# median of the body's abscissas. It made twenty-one correct pages cry
# out. The body of folio 34 is a list of which sixteen lines out of twenty
# are indented by 52 px: their median IS the indent, and the openings of
# notes fell below the threshold.
#
# NOR IS THE MARGIN DEDUCIBLE FROM THE VOLUME: the trimming follows the
# paper and not the measure, so that it oscillates from 49 to 280 px
# according to the leaf, recto and verso alternating. It is therefore
# measured page by page, on ALL the bands, the head of the page excepted:
# body or notes, a page always carries a few of them at the margin. We
# take the DECILE of them and not the minimum, so that an isolated speck
# does not drag it leftwards -- and if the minimum departs from the decile
# by more than MARGIN_SPREAD, something is trailing outside the measure
# and the page is not judged.
# Source side: we count the paragraphs of the \VUnotes block.
MIN_INDENT = 25          # px; the indent of the notes is 3.6 mm = 43 px
MARGIN_SPREAD = 10               # px; tolerated spread between minimum and decile


def check_12(pages, r):
    reported = 0
    verified = 0
    for pg in pages:
        lg = [l for l in pg['lines'] if l['text']]
        notes = [l for l in lg if l.get('note')]
        if len(notes) < 2:
            continue
        try:
            leaf = int(pg['leaf']) if pg['leaf'] else int(pg['folio']) + 4
            fl = cache.leaf(leaf)['lines']
        except (ValueError, TypeError, KeyError):
            continue
        dec = 1 if (fl and fl[0]['x1'] - fl[0]['x0']
                    < 0.25 * max(l['x1'] - l['x0'] for l in fl)) else 0
        if len(lg) + dec != len(fl):
            continue                    # diverging counts: page skipped
        # facsimile bands facing the note lines
        bands = [fl[i + dec] for i, l in enumerate(lg) if l.get('note')]
        # A WELDED BAND FALSIFIES THE ABSCISSA. When two note lines weld into
        # one band, that band takes the x0 of the leftmost -- and an indented
        # line passes for being at the margin. At folio 29 "Decido 586" read
        # thus at +7 px whereas the facsimile, under enlargement, indents it
        # like its two neighbours. We therefore do not judge a page one of
        # whose note bands is welded: we say so and pass.
        # DIRT IN THE MARGIN ALSO FALSIFIES THE ABSCISSA -- the same family as
        # the fold of folio 79. At folio 29, "Decido 586" measures at +7 px
        # whereas enlargement shows it indented like its two neighbours: an
        # isolated trace is trailing in its margin. We reuse the detector
        # written for check 10, and declare the page not judged rather than
        # accuse it.
        if any(_fold(leaf, b) for b in bands):
            r.warn('folio %s: a stray trace is lying in the margin of the '
                 'block of notes — abscissas not measurable, page not judged'
                 % (pg['folio'] or ('f%s' % pg.get('leaf'))))
            continue
        top = [b['y1'] - b['y0'] for b in bands]
        med = sorted(top)[len(top) // 2]
        if med > 0 and max(top) >= 1.7 * med:
            r.warn('folio %s: one note band welds two — the '
                 'block\u2019s abscissas cannot be measured, page not judged'
                 % (pg['folio'] or ('f%s' % pg.get('leaf'))))
            continue
        xs = sorted(b['x0'] for b in fl[dec:])
        margin = xs[len(xs) // 10]
        if margin - xs[0] > MARGIN_SPREAD:
            r.warn('folio %s: a band leaves the measure on the left '
                 '(%d px before the margin) — page not judged'
                 % (pg['folio'] or ('f%s' % pg.get('leaf')),
                    margin - xs[0]))
            continue
        indented = sum(1 for b in bands if _core_x0(leaf, b) - margin >= MIN_INDENT)
        # Paragraphs of the source. The transcription carries no "paragraph"
        # flag, but it notes the END of a paragraph: break == 'pf'. A note line
        # following an end of paragraph therefore opens a new one, and the
        # first line of the block opens one by construction.
        # A PARAGRAPH OPENED BY \VUcontinue IS NOT INDENTED: it is the
        # continuation of a note begun on the previous folio. Counted like the
        # others, it cried out for a missing indent on four correct pages.
        def _open(l):
            return '\\VUcontinue' not in l['brut']
        openings = [notes[0]] + [b for a, b in zip(notes, notes[1:])
                                   if a['break'] == 'pf']
        paragraphs = sum(1 for l in openings if _open(l))
        verified += 1
        if indented != paragraphs:
            reported += 1
            r.ko('folio %s: the facsimile indents %d line(s) of the block of '
                 'notes, the source counts %d paragraph(s) there — notes '
                 'chained by \\nl instead of being paragraphs?'
                 % (pg['folio'] or ('f%s' % pg.get('leaf')),
                    indented, paragraphs))
    if not reported:
        r.ok('the note blocks of %d pages have as many paragraphs as the '
             'facsimile has indented lines' % verified)


# --------------------------------------------------------------------
# Checks 3 and 4 -- \cc between two letters, \nl never inside a word
# --------------------------------------------------------------------
# A PARENTHESIS MAY OPEN THE CONTINUATION OF A BROKEN WORD. Folio 160
# carries "flor(vend)isto, flor(kultiv)isto" and the compositor breaks the
# second between "flor-" and "(kultiv)isto" -- the hyphen is indeed printed
# in the facsimile, verified at 5x enlargement. The break therefore falls
# between a letter and a parenthesis, which rule D. 485 does not provide
# for because it speaks only of syllables. We admit the opening parenthesis
# at the head of the continuation; the rest of the rule still applies.
WORD_END = re.compile(r'([A-Za-zÀ-ÿ]+)$')
WORD_START = re.compile(r'^\(?([A-Za-zÀ-ÿ]+)')


def check_3(pages, r):
    bad = 0
    for ip, pg in enumerate(pages):
        for k, l in enumerate(pg['lines']):
            if l['break'] != 'cc':
                continue
            g = WORD_END.search(l['text'])
            # A word may break from one PAGE to another: the facsimile does it
            # at the foot of folio 14. The continuation is then looked for on the
            # next page, or the check believes in an orphaned break.
            # The continuation of a broken word is looked for in the SAME flow:
            # running text continues in running text, a note in a note. The block
            # of notes being brought back to the end of the page for visual order,
            # the last line of the body is followed by the notes: without this
            # filter, the check looked for the end of the word "be-" of folio 14
            # in the note call that follows it.
            flow = l.get('note', False)
            rest = ''
            for x in pg['lines'][k + 1:]:
                if x['text'] and x.get('note', False) == flow:
                    rest = x['text']
                    break
            if not rest:
                for pv in pages[ip + 1:]:
                    available = [x['text'] for x in pv['lines']
                             if x['text'] and x.get('note', False) == flow]
                    if available:
                        rest = available[0]
                        break
            d = WORD_START.match(rest)
            if not rest:
                # The next page is not yet transcribed: we cannot verify the
                # break, but it is not at fault.
                r.warn('folio %s: the word « %s- » breaks at the foot of the page; '
                     'verification deferred to the next page\u2019s transcription'
                     % (pg['folio'], g.group(1) if g else '?'))
                continue
            if not g or not d:
                bad += 1
                r.ko('folio %s line %d: \\cc does not fall between two letters '
                     '(« %s » | « %s »)'
                     % (pg['folio'], k + 1, l['text'][-14:], rest[:14]))
                continue
            ok, why = syllabify.conforming(g.group(1), d.group(1))
            if not ok:
                bad += 1
                r.ko('folio %s line %d: break « %s-/%s » does not conform to D. 485 — %s'
                     % (pg['folio'], k + 1, g.group(1), d.group(1), why))
    if not bad:
        r.ok('every \\cc falls between two letters and conforms to D. 485')


def _lexicon(pages):
    """Every word attested as a whole word in the transcription."""
    lexicon = {}
    for pg in pages:
        for l in pg['lines']:
            for w in re.findall(r"[A-Za-zÀ-ÿ]+", l['text']):
                lexicon[w.lower()] = lexicon.get(w.lower(), 0) + 1
    return lexicon


def check_4(pages, r):
    """A \\nl between two alphabetic fragments is normal: that is the case of
    nearly every end of line. The useful signal is narrower -- OCR and the
    transcription lose end-of-line hyphens, and the break then finds itself
    displaced. We therefore report only the case where:
      - the welding of the two fragments is a word attested elsewhere, AND
      - one of the two fragments is never attested as a whole word.
    That is the signature of a \\cc encoded by mistake as a \\nl."""
    lexicon = _lexicon(pages)
    n = 0
    for pg in pages:
        for k, l in enumerate(pg['lines']):
            if l['break'] != 'nl':
                continue
            rest = pg['lines'][k + 1]['text'] if k + 1 < len(pg['lines']) else ''
            g = WORD_END.search(l['text'])
            d = WORD_START.match(rest)
            if not (g and d):
                continue
            gg, dd = g.group(1).lower(), d.group(1).lower()
            welded = gg + dd
            if lexicon.get(welded, 0) >= 1 and (lexicon.get(gg, 0) <= 1 or lexicon.get(dd, 0) <= 1):
                n += 1
                r.ko('folio %s line %d: \\nl between « %s » and « %s » — the welding '
                     '« %s » is attested: a hyphen of division was probably lost'
                     % (pg['folio'], k + 1, g.group(1), d.group(1), welded))
    if not n:
        r.ok('no \\nl appears to mask a lost hyphen '
             '(%d words in the lexicon)' % len(lexicon))


# --------------------------------------------------------------------
# Checks 5 and 6 -- forbidden line openings
# --------------------------------------------------------------------
HIGH = ':;!?'
LOW = ',.)]}»'


def _starts(pages):
    for pg in pages:
        for k, l in enumerate(pg['lines']):
            if k == 0 or not l['text']:
                continue
            # A TABLE ROW IS NOT A LINE OF TEXT. The three rows of dots in the
            # plate of folio 220 begin with a dot, and checks 5 and 6 saw three
            # faults there. They are not prose: their matter is laid at an
            # abscissa by \VUcase, and no rule of division governs them. The two
            # checks therefore set them aside, as check 2 already does in order
            # to compare without the white space.
            if l.get('rang'):
                continue
            yield pg, k, l['text']


def check_5(pages, r):
    n = 0
    for pg, k, t in _starts(pages):
        if t[0] in HIGH:
            n += 1
            r.ko('folio %s line %d begins with « %s »: %s'
                 % (pg['folio'], k + 1, t[0], t[:30]))
    if not n:
        r.ok('no line begins with : ; ! ?')


def check_6(pages, r):
    n = 0
    for pg, k, t in _starts(pages):
        if t[0] in LOW:
            n += 1
            r.ko('folio %s line %d begins with « %s »: %s'
                 % (pg['folio'], k + 1, t[0], t[:30]))
    if not n:
        r.ok('no line begins with low punctuation '
             'or a closing parenthesis')


# --------------------------------------------------------------------
# Check 7 -- minimum effective margin
# --------------------------------------------------------------------
def check_7(pages, r):
    pdf = os.path.join(P, 'gramatiko.pdf')
    if not os.path.exists(pdf):
        r.ko('gramatiko.pdf missing')
        return
    out = subprocess.run(['pdftotext', '-bbox', pdf, '-'],
                         capture_output=True, text=True).stdout
    pw = ph = None
    m = re.search(r'<page width="([\d.]+)" height="([\d.]+)"', out)
    if m:
        pw, ph = float(m.group(1)), float(m.group(2))
    worst_ones = []
    for i, pg in enumerate(re.findall(r'<page .*?</page>', out, re.S), 1):
        xs = [float(x) for x in re.findall(r'xMin="([\d.]+)"', pg)]
        x_max = [float(x) for x in re.findall(r'xMax="([\d.]+)"', pg)]
        if not xs:
            continue
        left, right = min(xs), pw - max(x_max)
        worst_ones.append((min(left, right), i, left, right))
    if not worst_ones:
        r.warn('no text extracted: check 7 has no object')
        return
    worst_ones.sort()
    mm = 25.4 / 72.0
    worst = worst_ones[0]
    if worst[0] * mm < 5.0:
        r.ko('minimum effective margin %.2f mm (page %d) — word probably trimmed'
             % (worst[0] * mm, worst[1]))
    else:
        r.ok('minimum effective margin %.2f mm (page %d) over %d pages'
             % (worst[0] * mm, worst[1], len(worst_ones)))


# --------------------------------------------------------------------
# Check 8 -- visual juxtaposition at 300 dpi
# --------------------------------------------------------------------
# Left margin of the composed page, in pixels at 300 dpi:
# (116 mm - 91.69 mm) / 2 = 12.155 mm
LEFT_MARGIN_PX = 12.155 / 25.4 * 300.0
# Paragraph indent (\VUalinea = 4.6 mm) in pixels at 300 dpi.
PARA_INDENT_PX = int(round(4.6 / 25.4 * 300.0))
# Indent of the notes (\VUalineaNote = 3.6 mm): the notes have their own.
NOTE_INDENT_PX = int(round(3.6 / 25.4 * 300.0))


def check_8(pages, r, first_one=1, how_many=None):
    import numpy as np
    import cv2
    import page as PG
    pdf = os.path.join(P, 'gramatiko.pdf')
    if not os.path.exists(pdf):
        r.ko('gramatiko.pdf missing')
        return
    dst = os.path.join(P, 'checks', 'juxta')
    os.makedirs(dst, exist_ok=True)
    n = how_many or len(pages)
    comp = cache.compose(pdf, len(pages))
    faits = 0
    for i in range(first_one, first_one + n):
        pg = pages[i - 1]
        try:
            leaf = int(pg['leaf']) if pg.get('leaf') else int(pg['folio']) + 4
        except (ValueError, TypeError):
            r.warn('page %d: neither leaf nor folio usable, juxtaposition skipped' % i)
            continue
        if i not in comp:
            continue
        cp = cv2.imread(comp[i]['fichier'], cv2.IMREAD_GRAYSCALE)
        norm, gm, ang = PG.prepared_img(leaf)
        span = cache.leaf(leaf)['span']
        # We align the two images on the LEFT EDGE OF THE TEXT BLOCK: the scan
        # has a variable border, the composed page has none.
        margin = int(round(LEFT_MARGIN_PX))
        if span:
            g = max(0, span[0] - margin)
            norm = norm[:, g:g + cp.shape[1]]
        if norm.shape[1] < cp.shape[1]:
            norm = np.pad(norm, ((0, 0), (0, cp.shape[1] - norm.shape[1])),
                          constant_values=255)
        h = max(cp.shape[0], norm.shape[0])
        def align(im, w):
            o = np.full((h, w), 255, np.uint8)
            o[:min(h, im.shape[0]), :min(w, im.shape[1])] = \
                im[:min(h, im.shape[0]), :min(w, im.shape[1])]
            return o
        w = cp.shape[1]
        pair = np.hstack([align(norm, w), np.full((h, 24), 160, np.uint8),
                         align(cp, w)])
        cv2.imwrite(os.path.join(dst, 'juxta-%03d.png' % i), pair)
        faits += 1
    r.ok('%d juxtapositions at 300 dpi in checks/juxta/' % faits)


# --------------------------------------------------------------------
# Check 9 -- weight: forgotten emphasis
# --------------------------------------------------------------------
def _composed_ink(pdf, i, dst):
    """Lines of page i of the composed PDF: (y0, y1, ink)."""
    import numpy as np
    import cv2
    subprocess.run(['pdftoppm', '-r', '300', '-png', '-f', str(i), '-l', str(i),
                    pdf, os.path.join(dst, 'p')],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    cand = sorted(glob.glob(os.path.join(dst, 'p-*%d.png' % i)))
    if not cand:
        return None
    bw = (cv2.imread(cand[0], cv2.IMREAD_GRAYSCALE) < 160).astype(np.uint8)
    rows = bw.sum(axis=1)
    on = (rows > 4).astype(np.int8)
    d = np.diff(on)
    st = list(np.where(d == 1)[0] + 1); en = list(np.where(d == -1)[0] + 1)
    if on[0]: st.insert(0, 0)
    if on[-1]: en.append(len(on))
    raw = [(a_, b_, int(bw[a_:b_].sum())) for a_, b_ in zip(st, en) if b_ - a_ >= 8]
    if not raw:
        return raw
    # A line must carry ink, not merely occupy pixels: a speck of 148
    # pixels (accents or descenders detached by the threshold) was counted
    # as a line and shifted all the rest by one rank -- hence absurd
    # deviations of weight (+4720 %).
    full = max(e for _, _, e in raw)
    return [t for t in raw if t[2] >= 0.03 * full]


# CHECK 9 JUDGED THE TABELO'S TEXT AGAINST ITS LEADER DOTS. Its rows were
# grouped with the body, and a page's median taken over all of them; on
# folio 231 that median, 0.458, is the affix rows', « -end- …… 147 », more
# than half of whose composed ink is dots -- and the composed dots weigh
# more against 1925's than the letters do: split by the dots' boxes in the
# PDF's text layer, left of the page numbers (below), the page's rows fit
# ink = 0.77 x text + 0.58 x dots. Its rows of text, « 1e Substantivo kun
# substantivo …… 168 », came out +39 % to +62 %, nine flagged; judged
# among themselves, -3 % to +7 %. Over folios 226 to 231 check 9 flagged
# 47 rows of the TABELO; it now flags five.
#
# Two changes. The rows are measured LEFT OF THEIR PAGE NUMBERS: the scan's
# line band never holds the number, which stands in its own column
# (\VUindexColonne, 8.99 mm, 106 px) past the column the line detector
# cuts at -- on the six TABELO pages paired, the composed band is 100 to
# 111 px wider than the scan's at the median, the same column. And a row
# whose composed ink, so measured, is more than leader_share dots -- half,
# at a threshold of 12 % -- is not judged, and said: a forgotten weight on
# its text, +24 % at most (BOLD_EXCESS), would move the row by less than
# the threshold, and the dots scatter such rows, against their own median,
# from -22 % (folio 227's « tra …… 224 ») to +19 % (folio 228's « certe
# …… 94 »), 22 past the threshold, two of them lines the detection half
# lost. The rows left are judged among themselves, a size of their own
# (\VUindexCorps, 8.26 pt). Over folios 226 to 231 none is flagged but
# five bold heads with dots: folio 229's « Elementi di vorto », « Procedi
# di vortifado », « Nemediata derivado », « Mediata derivado », +21 % to
# +28 %, and folio 230's « Prefixi teknikala (equi-, ko-, mono-) », +16
# % -- bold in both editions, their dots the size of the roman rows' on
# the photograph (20 to 22 px of ink each); why 1925's are heavier is not
# settled.
#
# FOLIO 230 PAIRED ONE LINE OFF, the whole page. The scan's detection kept
# 26 of its 40 lines (the leaf's survey, content/20-part2.tex), and its two
# heads, « Prefixi » and « Sufixi : », have no dots and no number on the
# scan's band: 126 and 113 px, where the composed bands, number included,
# run the measure. Their widths cost the right pairing 70 and the pairing
# one line off 68, and the matching kept one line off: « Prefixi
# teknikala » against « Prepozicioni prefixa », +161 %, « Prepozicioni
# prefixa » against « Sufixi : », +209 %, and eight affix rows flagged
# besides. Measured left of the number, a head's composed band is its
# words', 114 and 100 px, and the page pairs as 1925 sets it.
#
# Tried and not kept: setting each row's ratio against a line in its
# leader share, fitted to its page by Theil and Sen's median of slopes,
# every row judged. Folio 231 came within 15 %, but folio 227's affix
# rows still ran from -22 % to +15 %, eight flagged: the dots' scatter
# stays, whatever line is drawn through it. Least squares on ink = a x
# text + b x dots did no better (folio 227, -21 % to +17 %).
BOLD_EXCESS = 0.24     # folio 11: a line mostly in bold, its bold missing


@functools.lru_cache(maxsize=1)
def _index_column_px():
    """\\VUindexColonne, read from the preamble, at 300 dpi."""
    t = open(os.path.join(P, 'preamble.tex'), encoding='utf-8').read()
    m = re.search(r'\\newcommand\{\\VUindexColonne\}\{([\d.]+)mm\}', t)
    return float(m.group(1)) / 25.4 * 300


def _tabelo_rows(pdf, i, fichier, raw, rows):
    """For the composed bands `rows` of page i, the TABELO's rows: their
    width, their ink and their leader dots' ink, left of the column of the
    page numbers -- {band: (width, ink, dots)}. The dots are the « . » the
    PDF's text layer gives as words of their own, as \\VUindex's leaders
    set them; the ink is read on the page's 300 dpi rendering, at the
    threshold cache.compose reads it at."""
    import numpy as np
    import cv2
    bw = (cv2.imread(fichier, cv2.IMREAD_GRAYSCALE) < 160).astype(np.uint8)
    dots = np.zeros_like(bw)
    xml = subprocess.run(['pdftotext', '-f', str(i), '-l', str(i), '-bbox',
                          pdf, '-'], capture_output=True, text=True).stdout
    k = 300 / 72.0
    for m in re.finditer(r'xMin="([\d.]+)" yMin="([\d.]+)" '
                         r'xMax="([\d.]+)" yMax="([\d.]+)">\.</word>', xml):
        x0, y0, x1, y1 = (float(v) * k for v in m.groups())
        dots[int(y0):int(y1) + 2, max(0, int(x0) - 1):int(x1) + 2] = 1
    cut = int(max(l['x1'] for l in raw) - _index_column_px())
    out = {}
    for j in rows:
        b = bw[raw[j]['y0']:raw[j]['y1'], :cut]
        xs = np.where(b.sum(axis=0) > 0)[0]
        if len(xs):
            out[j] = (int(xs[-1]) - raw[j]['x0'], int(b.sum()),
                      int((b * dots[raw[j]['y0']:raw[j]['y1'], :cut]).sum()))
    return out


def check_9(pages, r, threshold=0.12):
    """Check 2 compares the TEXT; it does not see the markup. A forgotten
    passage in bold therefore escapes it -- which happened at folio 11,
    where the enumeration of the letters of the alphabet is bold in the
    original.

    We compare the QUANTITY OF INK of each line, facsimile against composed
    page. Two precautions, both necessary:

    - the ratio is dominated by the TYPE SIZE (a title in capitals, a note
      in small text and a line of running text have quite different
      densities): we therefore group the lines by height, and each group is
      compared with its own median;
    - comparing the ink profile ALONG the line was tried and abandoned: the
      displacement of the words between the two compositions produces a
      noise that drowns the signal.

    Sensitivity measured at folio 11: a line mostly in bold comes out at
    +24 % when the bold is missing, against -3 % when it is there. A few
    isolated bold letters in a roman line do not exceed +5 %: the check does
    not see them. It catches extended emphasis, not occasional emphasis.
    """
    import numpy as np
    import page as PG
    pdf = os.path.join(P, 'gramatiko.pdf')
    if not os.path.exists(pdf):
        r.ko('gramatiko.pdf missing')
        return
    dst = os.path.join(P, 'checks', 'encre')
    os.makedirs(dst, exist_ok=True)
    reported = compared = 0
    apart = {}
    leader_share = 1.0 - threshold / BOLD_EXCESS
    for i, pg in enumerate(pages, 1):
        try:
            leaf = int(pg['leaf']) if pg.get('leaf') else int(pg['folio']) + 4
        except (ValueError, TypeError):
            continue
        comp = cache.compose(pdf, len(pages))
        if i not in comp:
            continue
        raw = comp[i]['lines']
        cl = [(l['y0'], l['y1'], l['encre']) for l in raw]
        fl = cache.leaf(leaf)['lines']
        if len(fl) < 6:
            continue
        # EACH PAIR WAS NAMED AFTER THE WRONG LINE. The pairs were numbered
        # in their own order, and pair k took the text and the type size of
        # the transcription's line k (txt[k], lg[k]). But the composed
        # page's first band is its folio, which the transcription does not
        # count as a line: on every page with a folio, then, each pair was
        # quoted and grouped as the line under it -- and further off past
        # each line left unmatched. A pair is now named after ITS COMPOSED
        # BAND, the bands set against the transcription's lines as check 10
        # sets them: the folio band dropped (_folio_band), the lines placed
        # absolutely put where they stand (_page_order), and only where the
        # counts then agree. Where they do not, which band is which line
        # cannot be told, and the page is said not compared rather than
        # compared under another line's size.
        name = pg['folio'] or ('f%s' % leaf)
        lg_all = [l for l in pg['lines'] if l['text']]
        text_bands = list(range(_folio_band(pg, raw), len(raw)))
        if len(text_bands) != len(lg_all):
            r.warn('folio %s: %d composed lines for %d transcribed — which '
                   'band is which line is not known, weight not compared'
                   % (name, len(text_bands), len(lg_all)))
            continue
        lg_band = _page_order(pg, lg_all, [(raw[j]['y0'], raw[j]['y1'])
                                           for j in text_bands])
        line_of = {j: (k, lg_band[k]) for k, j in enumerate(text_bands)}
        # THE TABELO'S ROWS ARE MEASURED LEFT OF THEIR PAGE NUMBERS, and
        # their leader dots apart: see _tabelo_rows.
        wc = [l['x1'] - l['x0'] for l in raw]
        leader = {}
        rows = [j for j in text_bands if line_of[j][1].get('index')]
        for j, (w, ink, lead) in (_tabelo_rows(pdf, i, comp[i]['fichier'],
                                               raw, rows) if rows else {}).items():
            wc[j], cl[j], leader[j] = w, (cl[j][0], cl[j][1], ink), lead
        # A LINE ADDED BY RULING HAS NO LINE OF 1925 TO PAIR WITH, and it
        # moves every line under it down one leading. Folio 16 has one, «
        # dio (3). » (_ruled_lines): its 1925 page has 42 lines, the
        # composed one 43, and the scan's lines stand 49-50 px above the
        # composed ones down to « satûr- », 90-93 px under it -- the
        # note rule and the four notes moved down with the text. No one
        # scale and offset fits both, and the pairing took the page one
        # line off from « Kande au, eu » down, all 21 lines, the notes
        # included: four of them over the threshold, -61 % to +64 %. The
        # added band is now left out of the pairing, and the bands under it
        # are raised by its pitch, centre to centre from the band above:
        # the composed page as 1925 sets it. The line it was cut from is
        # re-set by the same ruling, its words not 1925's -- folio 16's
        # « satûr- » holds « merkûrdio » and not « dio (3). », -14 % -- and
        # is left out of the judgment with it, below.
        added = {j for j in text_bands if line_of[j][1].get('added')}
        shift, up = {}, 0.0
        for j in range(len(raw)):
            if j in added:
                if j:
                    up += (raw[j]['y0'] + raw[j]['y1']
                           - raw[j - 1]['y0'] - raw[j - 1]['y1']) / 2.0
                continue
            shift[j] = up
        kept = [j for j in range(len(raw)) if j not in added]
        for j in added:
            apart.setdefault('re-set by a ruling', []).append(name)
        # Matching by POSITION, not by rank: see tools/pair_up.py -- and by
        # width besides, since 6 December 2026.
        pairs_of, sf, sc = pair_up.matched(
            [(l['y0'], l['y1']) for l in fl],
            [(raw[j]['y0'] - shift[j], raw[j]['y1'] - shift[j]) for j in kept],
            [l['x1'] - l['x0'] for l in fl], [wc[j] for j in kept])
        pairs_of = [(a, kept[k]) for a, k in pairs_of]
        if len(pairs_of) < 0.6 * min(len(fl), len(cl)):
            r.warn('folio %s: line matching too uncertain '
                 '(%d pairs for %d/%d lines) — weight not compared'
                 % (name, len(pairs_of), len(fl), len(cl)))
            continue
        if sf or sc:
            r.warn('folio %s: %d line(s) of the facsimile and %d of the composed page '
                 'unmatched — the rest of the page is compared all the same'
                 % (name, len(sf), len(sc)))
        # The folio's pair, which is no line of the text, is left out; and
        # so are a line a ruling re-set and a TABELO row whose composed ink
        # is more than leader_share leader dots: neither is judged, nor
        # counted in its group's median.
        judged = []
        for a, j in pairs_of:
            if j not in line_of:
                continue
            if line_of[j][1].get('reset'):
                apart.setdefault('re-set by a ruling', []).append(name)
            elif leader.get(j, 0) > leader_share * cl[j][2]:
                apart.setdefault('TABELO rows more than %.0f %% leader dots'
                                 % (leader_share * 100), []).append(name)
            else:
                judged.append((a, j))
        pairs_of = judged
        rank = [line_of[j][0] for _, j in pairs_of]
        lines = [line_of[j][1] for _, j in pairs_of]
        fl = [fl[a] for a, _ in pairs_of]
        cl = [cl[j] for _, j in pairs_of]
        ratio_of = np.array([l['encre'] / max(c[2], 1) for l, c in zip(fl, cl)])
        # Groups of type size: we take them from the TRANSCRIPTION, which
        # knows them exactly (running text, note, apparatus line). Deducing
        # them from the measured line height went wrong on the last lines of
        # notes, whose tops and bottoms overhang.
        # [And the TABELO's rows, set at \VUindexCorps, 8.26 pt, are a size
        # of their own since 7 December 2026: on folio 229 they were the
        # body's group, with « DUESMA PARTO » and « VORTIFADO », two titles
        # at 8.5 and 10.27 pt, which no longer make a group of four.]
        cat = np.array(['apparat' if l.get('apparat') else
                        'note' if l.get('note') else
                        'tabelo' if l.get('index') else 'courant'
                        for l in lines])
        groupes = {c: (cat == c)
                   for c in ('courant', 'note', 'apparat', 'tabelo')}
        # Short lines give a noisy ratio (little ink, and the division into
        # lines is less sure there): we exclude them from the test.
        larg = np.array([l['x1'] - l['x0'] for l in fl], float)
        # A BLANK PAGE MADE THE CHECK CRASH. At leaf 182, a blank verso, the
        # facsimile carries seven stray bands (fold and edge of page) when the
        # composed page has no line at all: widths was empty and widths.max()
        # raised an exception. The whole check then stopped -- a check that
        # crashes verifies nothing any more, and it did so in silence for a
        # whole batch.
        if larg.size == 0:
            r.warn('folio %s: blank page in the composed volume — weight not judged'
                 % (pg['folio'] or ('f%s' % pg.get('leaf'))))
            continue
        # [A SHORT LINE WAS JUDGED BY THE FACSIMILE ALONE. The facsimile's
        # band can run the whole measure where the line does not: at folio
        # 130 « III, 2.) » stands in a band 1083 px wide, something faint
        # beside it, and once rightly paired was judged at +41 %; at folio
        # 49 the scan's band where « tita. » stands is a full line's (1082
        # px, 6742 of ink, the line under it lost by the detection, 44
        # lines surveyed for 45), and check 9 found +1822 % on a word of
        # five letters. The composed
        # page is clean, and its width says what the line is: a line is
        # long enough when it is so on BOTH pages.]
        larg_c = np.array([wc[j] for _, j in pairs_of], float)
        enough = (larg > 0.45 * larg.max()) & (larg_c > 0.45 * max(wc))
        for group, sel in groupes.items():
            if sel.sum() < 4:
                continue          # group too small to have a median
            m = float(np.median(ratio_of[sel]))
            if (sel & enough).sum() == 0:
                continue
            for k in np.where(sel & enough)[0]:
                compared += 1
                e = ratio_of[k] / m - 1.0
                if abs(e) > threshold:
                    reported += 1
                    what = ("more ink in the facsimile: emphasis "
                            "probablement oublie" if e > 0 else
                            "less ink in the facsimile: emphasis "
                            "probably in excess")
                    r.warn('folio %s line %d (%+.0f %%, size « %s ») — %s\n'
                         '        %s'
                         % (pg['folio'] or ('f%s' % leaf), rank[k] + 1, e * 100,
                            group, what, lines[k]['text'][:64]))
    # What was set apart is said, not left out in silence.
    for why, folios in sorted(apart.items()):
        r.warn('%d line(s) %s, weight not judged: folio %s'
               % (len(folios), why, ', '.join(
                   '%s (%d)' % (f, folios.count(f))
                   for f in sorted(set(folios), key=folios.index))))
    if not reported:
        r.ok('weight conforms on the %d lines compared' % compared)


# --------------------------------------------------------------------
# Check 10 -- alignment of line openings
# --------------------------------------------------------------------

# The left edge of a line is not always ink: at leaf 83 a FOLD in the
# paper crosses the margin, and the detector takes the trace of the fold
# for the beginning of the line. The measured indent then falls to zero
# on a line which, under enlargement, is clearly indented.
#
# The sign is the same as the one that falsified the folio in
# tools/page.py, and it reads the same way: IN CLUSTERS, not in extent. A
# fold gives a THIN cluster (a few pixels wide) SEPARATED from the rest of
# the line by a gap far wider than a word space. A letter, by contrast,
# touches its neighbours.
#
# We do not correct the measurement -- we declare it not made. A check
# that keeps silent and says so is worth more than a check that accuses a
# correct page, and worth more too than a check disabled in silence.
_FOLD_MAX_WIDTH = 7        # px: beyond this, it is a letter
_FOLD_MIN_GAP = 22         # px: a word space is worth 19


# ONE LEAF PREPARED ONCE. _fold and _core_x0 read the same leaf band after
# band, and PG.prepared_img normalises and deskews the whole page at each
# call: the last two leaves are kept.
@functools.lru_cache(maxsize=2)
def _prepared(leaf):
    import page as PG
    return PG.prepared_img(leaf)


def _fold(leaf, line):
    """Is the left edge of this line the trace of a fold?"""
    try:
        import numpy as np, cv2
        norm, gm, _ = _prepared(leaf)
    except Exception:
        return False
    band = (norm[line['y0']:line['y1'] + 1,
                  line['x0']:line['x0'] + 120] < 185).astype('uint8')
    if band.size == 0:
        return False
    col = band.sum(axis=0)
    full = np.nonzero(col)[0]
    if full.size == 0 or full[0] != 0:
        return False
    # TRACES COME IN NUMBERS. The first version examined only the leading
    # cluster and the gap that follows it; at folio 29 the margin carries TWO
    # specks (2 px then 6 px, 3 px apart), and the test failed on the second.
    # We therefore skip ALL the thin leading clusters, and measure the gap
    # preceding the first wide cluster.
    i = 0
    skip = False
    while i < col.size:
        if not col[i]:
            i += 1
            continue
        a = i
        while i < col.size and col[i]:
            i += 1
        if i - a > _FOLD_MAX_WIDTH:
            return skip and (a - end_pos) >= _FOLD_MIN_GAP
        skip = True
        end_pos = i
    return False


# A BAND IS NOT A LINE: IT CAN HOLD THE DESCENDER OF THE LINE ABOVE. At
# folio 35 « On darfas dicar » and at folio 48 « Memorez bone » are indented
# like their neighbours -- on the scan, +35 px -- and the cache measured both
# at the margin (+1, +2 px): the « p » of « propoziciono » and of
# « praktikesas », at the margin of the line above, lets its descender fall
# into the top row of the next band, and the band's x0 is that descender's.
# Check 12 then counted five indents for six paragraphs on both pages. The
# left edge of a line is therefore measured on its CORE, the rows that carry
# at least 40 % of the band's heaviest row -- the x-height, which a stray
# descender never reaches. Without the image, the cache's x0 stands.
def _core_x0(leaf, line):
    """Left edge of a line on the rows of its own letters."""
    try:
        import numpy as np
        norm, gm, _ = _prepared(leaf)
    except Exception:
        return line['x0']
    seg = norm[line['y0']:line['y1'] + 1, line['x0']:line['x1'] + 1] < 185
    if not seg.size:
        return line['x0']
    rows = seg.sum(axis=1)
    core = rows >= 0.4 * rows.max()
    cols = np.nonzero(seg[core].any(axis=0))[0]
    return line['x0'] + int(cols[0]) if cols.size else line['x0']


# A LINE CAN OPEN ON INK THE MASK DOES NOT KEEP. Folio 136's first line,
# « = stofo ek silko; kotonajo = … », is flush on the photographed spread
# (journal, « The first line of folio 136 is flush »), and the cache puts
# it 60 px in, the width of an indent: check 10 accused it of a missing
# \VUcontinue from the first run on the scan. The line detector reads the
# scan through page.glyph_mask, which keeps a component only if it is 3 to
# 70 px high and less than twelve times as wide as it is high: the thin
# bars of a lightly printed « = » are neither. [On the photographed spread
# the « = » is thicker and the mask keeps it: the line detector puts the
# line at the margin there, 272 against 274, and the failure could not be
# reproduced without the scan.] [Not lightly printed: on the scan, on the
# commissioner's Mac on 7 December 2026, this function read the two bars
# 39 x 4 and 38 x 4 px, darkest 0, as dark as any letter -- and at that
# size they pass every test of the mask. The mask thresholds at Otsu's
# level, not at 185, and before deskewing, and the lines are read on what
# page.text_region keeps of it: which of the two drops the bars is not
# measured yet, and tools/opening_ink.py prints it.] [Measured the same
# night, on the Mac: the mask. Otsu's level on leaf 140 is 132, and there,
# before the deskew, the bars are 38 x 3 and 37 x 3 px, 12.67 and 12.33
# times as wide as high: they pass the height test and fail the last one,
# as folio 42's em dashes did (journal, « 8 nonies »). The 39 x 4 and
# 38 x 4 above were read after the deskew, which spreads a 3 px bar over
# four rows. See the journal, « The mask drops the « = » for its length ».]
# Where the facsimile's first line stands further in than the composed
# page's, the gap between the margin and the line is therefore read again
# on the scan's image, at norm < 185 as _fold and _core_x0 read it, with no
# test of shape. A component counts if it is at least _OPENING_MIN_WIDTH
# wide -- folio 29's specks are 2 and 6 px -- and lies in the rows of the
# line's own letters, which a descender from the line above does not
# reach. The leftmost one is where the line begins. Without the image,
# nothing is read, and the cache's edge stands.
_OPENING_MIN_WIDTH = 8


def _opening_ink(leaf, line, cx, tol):
    """Ink between the margin and this line's detected left edge, on the
    rows of the line's letters: (left edge or None, [(x, w, h, darkest)],
    darkest pixel of those rows in the gap); None without the image."""
    try:
        import numpy as np, cv2
        norm, gm, _ = _prepared(leaf)
    except Exception:
        return None
    y0, y1 = line['y0'], line['y1'] + 1
    seg = norm[y0:y1, line['x0']:line['x1'] + 1] < 185
    if not seg.size:
        return None
    rows = seg.sum(axis=1)
    core = np.nonzero(rows >= 0.4 * rows.max())[0]
    c0, c1 = int(core[0]), int(core[-1])
    a = max(0, cx - tol)
    gap = norm[y0:y1, a:line['x0']]
    if not gap.size:
        return (None, [], 255)
    n, lab, st, _ = cv2.connectedComponentsWithStats(
        (gap < 185).astype(np.uint8), connectivity=8)
    marks = []
    for i in range(1, n):
        x, y, w, h, _ = st[i]
        if w < _OPENING_MIN_WIDTH or y < c0 - 1 or y + h - 1 > c1 + 1:
            continue
        marks.append((a + int(x), int(w), int(h), int(gap[lab == i].min())))
    marks.sort()
    return (marks[0][0] if marks else None, marks,
            int(gap[c0:c1 + 1].min()))


# A LINE LAID AT AN ABSOLUTE ORDINATE IS NOT AT ITS RANK. The KONSTATO (leaf
# 8) writes its four signatures and its date BEFORE the text, and sets them
# below it; check 10 paired the page's lines with the transcription's by
# rank, so the signatures (+568 to +634 px) were judged as the text lines
# written at their rank, and the date's 6.77 mm (+82 px) as a stray space:
# five failures on a page set as measured. Check 2 already looks for such a
# line where the composed page has it (ABSOLUTE, \x05). Check 10 now puts
# each one at the composed band nearest its ordinate -- the first argument
# of its macro, the top of the line from the edge of the paper -- and the
# other lines, in their order, in the bands that remain. If the counts do
# not agree, nothing is moved and the page is read as before.
_ABSOLUTE_MACRO = re.compile(
    r'\\(VUcentreA|VUcentreDA|VUcaseA|VUsignature)(?![A-Za-z])\s*\{([\d.]+)mm\}')


def _absolute_ordinates(pg):
    """Ordinates, in mm from the edge of the paper, of the lines of this page
    laid at an absolute ordinate, in the order of the source."""
    try:
        src = open(os.path.join(CONTENT, pg['fichier']), encoding='utf-8').read()
    except OSError:
        return []
    for m in re.finditer(
            r'\\begin\{VUpage\}(?:\[([^\]]*)\])?\{([^}]*)\}(.*?)\\end\{VUpage\}',
            src, re.S):
        if ((m.group(1) or '').strip(), m.group(2).strip()) != \
           (pg['leaf'], pg['folio']):
            continue
        body, out = m.group(3), []
        for a in _ABSOLUTE_MACRO.finditer(body):
            if a.group(1) == 'VUsignature':
                # only a signature that carries a letter is a line of its
                # own (_dated_signature); a gathering's digit is not
                rest = body[a.end():].lstrip()
                if rest.startswith('{'):
                    arg, _ = _skip_group(rest, 0)
                    if not re.search(r'[A-Za-z]', plain_text(arg)):
                        continue
            out.append(float(a.group(2)))
        return out
    return []


# LINES WELDED BY THEIR EXPONENTS. Folio 94 sets « bilion (1,000²) » over
# « trilion (1,000,000³) », and four rows of millions each with its raised
# digit, at the page's leading since 7 December 2026 (\VUinterligneFixe), as
# 1925 does: the digits rise into the white under the line above, no row
# of pixels stays empty between them, and the composed page's detection
# makes one band of two lines (85 px) and one of four (160 px).
# _split_bands cuts a band into as many pieces as it holds MEDIAN heights,
# and the median is the notes' 31 px: five pieces where there are four, one
# too poor in ink, and the band is kept whole. Check 10 then compared
# the page's lines one rank out from line 10, and accused « plu
# internaciona. » of standing 544 px in: it was the table's heading. A band
# taller than 1.55 median heights (cache.SPLIT_RATIO) is counted for one line
# more per leading beyond the first; where the count then gives the
# transcription's, each line of a welded band is set aside, said, and the
# lines after it are read at their rank. Where it does not, nothing changes.
def _unweld(bands, start_pos, n_lines):
    """(bands, start_pos, welded indices), one entry per line, or None."""
    import numpy as np
    med = float(np.median([b - a for a, b in bands]))
    count = []
    for a, b in bands:
        h = b - a
        count.append(1 if h < cache.SPLIT_RATIO * med
                     else 1 + int(round((h - med) / _LEADING_PX)))
    if sum(count) != n_lines:
        return None
    nb, ns, welded = [], [], set()
    for (band, pos), n in zip(zip(bands, start_pos), count):
        for _ in range(n):
            if n > 1:
                welded.add(len(nb))
            nb.append(band)
            ns.append(pos)
    return nb, ns, welded


def _folio_band(pg, raw):
    """1 if the composed page's first band is its folio, else 0: narrow
    and centred, on a page that has a folio. Check 10's test, shared with
    check 9, which needs to know which band is which line."""
    if not raw or not pg['folio']:
        return 0
    start_pos = [(l['x0'], l['x1']) for l in raw]
    _p = max(y - x for x, y in start_pos)
    _x0, _x1 = start_pos[0]
    _m = min(a for a, _ in start_pos); _d = max(b for _, b in start_pos)
    return int((_x1 - _x0) < 0.30 * _p and
               abs((_x0 + _x1) / 2 - (_m + _d) / 2) < 0.12 * _p)


def _page_order(pg, lg, bands):
    """The transcription's lines in the order of the composed page's bands."""
    absl = [k for k, l in enumerate(lg) if l.get('absolute')]
    if not absl or len(lg) != len(bands):
        return lg
    ords = _absolute_ordinates(pg)
    if len(ords) != len(absl):
        return lg
    slots = [None] * len(bands)
    for k, o in zip(absl, ords):
        px = o / 25.4 * 300.0
        free = [j for j in range(len(bands)) if slots[j] is None]
        j = min(free, key=lambda j: abs(bands[j][0] - px))
        slots[j] = lg[k]
    rest = iter([l for l in lg if not l.get('absolute')])
    return [s if s is not None else next(rest) for s in slots]


# A LINE SET FLUSH RIGHT. \VUauFer lays the two signatures of folio 8,
# « L. de Beaufront. » and « L. B. », at a recess from the RIGHT margin
# (3.47 and 3.64 mm, measured): their left edge is wherever their width puts
# it, +706 and +956 px. Check 10 knew the margin, the indents and the
# centre; it took them for stray spaces. A \VUauFer line whose right edge
# stands at its recess from the right margin is set as measured.
_AU_FER = re.compile(r'\\VUauFer\{([\d.]+)mm\}')


# TWO SLIPS THAT CANCEL. Check 11 pairs the facsimile's lines with the
# composed page's by rank, once the counts agree. At folio 195 they agree by
# accident: the scan's detection misses « tikala. » and the composed page's
# welds « vorto … (qualifikanta) » with « pri ta punto … », 37 lines for
# 37, so that lines 5 to 9 are paired one apart -- the title with
# « tikala. », the subtitle with the title -- and the check reported a drift
# of 76 px (6.43 mm) on a page that is right to within 8 px from
# « pioniro » on, and on the photographed spread everywhere. A slip shows in
# the widths: two consecutive pairs that disagree by more than 30 % of the
# measure, and agree once shifted by one line. Over the 152 pages measured,
# folio 195 is the only one; the page is then said not measurable rather
# than accused.
def _slipped(fl, cl):
    """Index of the first pair of a slipped pairing, or None."""
    w = lambda l: l['x1'] - l['x0']
    tol = 0.30 * max(w(l) for l in fl)
    n = len(fl)
    for k in range(n - 1):
        if abs(w(fl[k]) - w(cl[k])) <= tol or abs(w(fl[k + 1]) - w(cl[k + 1])) <= tol:
            continue
        for s in (1, -1):
            if 0 <= k + s and k + 1 + s < n and \
               abs(w(fl[k]) - w(cl[k + s])) <= tol and \
               abs(w(fl[k + 1]) - w(cl[k + 1 + s])) <= tol:
                return k
    return None


# PAIRING ON THE STEPS, WITH LINES LEFT ALONE. Check 11 and
# tools/align_notes.py paired the two pages line for line, by rank, and
# measured only where the counts agree: 151 pages of 230. On the other 79
# the scan's detection has lost a line (a short one, a pale one: folio
# 194's « --- E -u? », the first of its body), welded two, or found a
# stain at the edge -- and the composed page measured nothing, its notes
# never aligned. Two pairings were tried and abandoned:
#   -- on the ABSOLUTE ordinate less the page's median offset, gaps
#      allowed: a drift of more than half a leading costs more than two
#      lines left alone, so the pairing leaves alone the very lines that
#      have drifted -- folio 194's note (1), 54 px high, went unpaired and
#      its neighbour paired one line off;
#   -- on the STEPS alone, leaving a line alone wherever the steps disagree
#      by more than two gaps: it found the lines lost, and also left alone
#      on 38 pages that pair by rank the last line whose step disagreed --
#      the one a misplaced note block displaces.
# Kept: the cost of a pair is the difference between the two pages' steps
# since the previous pair -- so a drift that accumulates costs nothing and
# a lost line costs a whole leading -- plus the disagreement of its left
# and right edges, each page's against its own margins, which tells an
# indented line, a short one and a full one apart where the steps are all
# 41 px; and a hole left with as many lines on each side is then paired by
# rank, since a line lost on one side is the only reason for a hole.
_PAIR_GAP = 20.0        # px, per line left alone, either side
_PAIR_EDGE = 0.4        # per px of disagreement of an edge
_PAIR_EDGE_CAP = 60.0
_PAIR_SKIP = 4          # at most three lines alone between two pairs, a side


def _edges(ls):
    import numpy as np
    x0 = np.array([l['x0'] for l in ls], float)
    x1 = np.array([l['x1'] for l in ls], float)
    w = x1 - x0
    full = w > 0.9 * w.max()
    return x0 - np.median(x0[full]), x1 - np.median(x1[full])


def _pair_steps(fy, fe, cy, ce):
    n, m = len(fy), len(cy)
    inf = float('inf')
    edge = [[min(_PAIR_EDGE_CAP,
                 _PAIR_EDGE * (abs(fe[0][i] - ce[0][j]) + abs(fe[1][i] - ce[1][j])))
             for j in range(m)] for i in range(n)]
    D = [[inf] * m for _ in range(n)]
    back = [[None] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            best, arg = _PAIR_GAP * (i + j), None
            for pi in range(max(0, i - _PAIR_SKIP), i):
                for pj in range(max(0, j - _PAIR_SKIP), j):
                    v = D[pi][pj]
                    if v == inf:
                        continue
                    v += (abs((fy[i] - fy[pi]) - (cy[j] - cy[pj]))
                          + _PAIR_GAP * ((i - pi - 1) + (j - pj - 1)))
                    if v < best:
                        best, arg = v, (pi, pj)
            D[i][j] = best + edge[i][j]
            back[i][j] = arg
    end = min(((D[i][j] + _PAIR_GAP * ((n - 1 - i) + (m - 1 - j)), i, j)
               for i in range(n) for j in range(m)))
    pairs, at = [], (end[1], end[2])
    while at is not None:
        pairs.append(at)
        at = back[at[0]][at[1]]
    pairs.reverse()
    agree = lambda i, j: _PAIR_EDGE * (abs(fe[0][i] - ce[0][j])
                                       + abs(fe[1][i] - ce[1][j])) < _PAIR_EDGE_CAP
    out = []
    for (a0, c0), (a1, c1) in zip([(-1, -1)] + pairs, pairs + [(n, m)]):
        if a0 >= 0:
            out.append((a0, c0))
        k = a1 - a0 - 1
        if k > 0 and k == c1 - c0 - 1 and \
                all(agree(a0 + t, c0 + t) for t in range(1, k + 1)):
            out.extend((a0 + t, c0 + t) for t in range(1, k + 1))
    return out


def _pair_lines(pg, fl, cl, least=0.85):
    """[(facsimile line, composed line)] for the body of the page, the folio
    left out of both; None when fewer than six pairs, or fewer than `least`
    of the longer side's lines, would be paired."""
    f0 = int(bool(fl) and fl[0]['x1'] - fl[0]['x0']
             < 0.25 * max(l['x1'] - l['x0'] for l in fl))
    c0 = _folio_band(pg, cl)
    fb, cb = fl[f0:], cl[c0:]
    if len(fb) < 6 or len(cb) < 6:
        return None
    pairs = _pair_steps([l['y0'] for l in fb], _edges(fb),
                        [l['y0'] for l in cb], _edges(cb))
    if len(pairs) < 6 or len(pairs) < least * max(len(fb), len(cb)):
        return None
    return [(a + f0, c + c0) for a, c in pairs]


# LINES OF 1925 SET AS TWO, BY RULING. Folio 16's list of the days breaks
# in « satûr- / dio (3). » (journal, « Satûr- / dio »): the volume has one
# body line more than 1925 there, and the rule and the notes move down one
# leading with it. Check 11 pairs the page with that line left alone, and
# the lines under it stand 41 px lower than 1925's -- by decision. {folio:
# the opening of the line added}; the leading is \VUinterligne, 9.99 pt.
_ADDED_LINES = {'16': 'dio (3).'}
_LEADING_PX = 9.99 / 72.27 * 300


def _added_line(pg, cl):
    """Index of the composed band added by ruling on this page, or None."""
    head = _ADDED_LINES.get(pg['folio'])
    if head is None:
        return None
    c0 = _folio_band(pg, cl)
    lg = [l for l in pg['lines'] if l['text']]
    if len(cl) - c0 != len(lg):
        return None
    order = _page_order(pg, lg, [(l['y0'], l['y1']) for l in cl[c0:]])
    for k, l in enumerate(order):
        if l['text'].startswith(head):
            return k + c0
    return None


def _note_flags(pg, raw, pairs):
    """For each pair (facsimile line, composed band): whether the band is a
    line of the notes. None where the composed page's bands do not count the
    transcription's lines, and nothing tells which band is which."""
    lg = [l for l in pg['lines'] if l['text']]
    c0 = _folio_band(pg, raw)
    if len(raw) - c0 != len(lg):
        return None
    order = _page_order(pg, lg, [(l['y0'], l['y1']) for l in raw[c0:]])
    return [c >= c0 and bool(order[c - c0].get('note')) for _, c in pairs]


def _runs(flags, n):
    """(start, end) of each run of equal flags over n items; the whole of
    them, one run, where there are no flags."""
    if flags is None:
        return [(0, n)]
    out, a = [], 0
    for k in range(1, n + 1):
        if k == n or flags[k] != flags[a]:
            out.append((a, k))
            a = k
    return out


def check_10(pages, r, tol_px=12):
    """In a composed page, the beginning of a line can occupy only three
    positions: the block's margin, the margin plus the paragraph indent, or
    the centre (apparatus lines). Any other value betrays a stray space.

    This check was born of a defect check 2 could not see: an active space
    has category code 13 and not 10, so that TeX no longer swallows it after
    a control word. "\\noindent en" therefore set a real space at the head of
    the line. Check 2 compares text, and its text is stripped of its edge
    white space: the discrepancy was invisible to it, whereas it leaps to
    the eye in geometry.
    """
    import numpy as np
    import cv2
    pdf = os.path.join(P, 'gramatiko.pdf')
    if not os.path.exists(pdf):
        r.ko('gramatiko.pdf missing')
        return
    dst = os.path.join(P, 'checks', 'encre')
    os.makedirs(dst, exist_ok=True)
    reported = examined = 0
    for i, pg in enumerate(pages, 1):
        comp = cache.compose(pdf, len(pages))
        if i not in comp:
            continue
        raw = comp[i]['lines']
        start_pos = [(l['x0'], l['x1']) for l in raw]
        bands = [(l['y0'], l['y1']) for l in raw]
        if len(start_pos) < 6:
            continue
        # The folio is set by \VUfolio: it is not part of the transcription. It
        # must be removed BEFORE the loop over line openings, and not only before
        # the loop over line endings: without that lg[k] answers for the previous
        # line. At folio 50 the check accused a table row of a "stray space" of
        # 120 px which was in reality its transcribed indent -- the exemption of
        # rows did not fall on the right line.
        # A LEAF WITHOUT A FOLIO HAS NO FOLIO TO REMOVE. Short and centred, the
        # KONSTATO's title (leaf 8) passed for one and went: 12 bands for 13
        # lines, every line after it compared one rank out.
        if _folio_band(pg, raw):
            start_pos = start_pos[1:]
            bands = bands[1:]
        if not start_pos:
            continue
        lg_text = [l for l in pg['lines'] if l['text']]
        welded = set()
        if len(bands) < len(lg_text):
            spread = _unweld(bands, start_pos, len(lg_text))
            if spread is not None:
                bands, start_pos, welded = spread
        margin = min(x for x, _ in start_pos)
        right = max(y for _, y in start_pos)
        lg = _page_order(pg, lg_text, bands)
        # FIRST LINE OF THE BODY: flush left or indented?
        # The check on openings accepts both, since both are legitimate elsewhere
        # in the page. But for the first line the facsimile decides, and twice I
        # put one \VUcontinue too many (folios 45 and 55) by assuming without
        # checking that the paragraph came from the previous page. We therefore
        # confront that line, and it alone, with the model's measurement.
        try:
            _f = int(pg['leaf']) if pg.get('leaf') else int(pg['folio']) + 4
            _fl = cache.leaf(_f)['lines']
        except (ValueError, TypeError, KeyError):
            _fl = []
        # We skip the pages that open on an apparatus line: the comparison has
        # no meaning there, and the folio landmark confuses a centred title with
        # a folio (folio 18).
        _apparatus0 = bool(lg) and bool(lg[0].get('apparat'))
        if _fl and start_pos and not _apparatus0:
            _dec = 1 if (_fl[0]['x1'] - _fl[0]['x0']
                         < 0.25 * max(l['x1'] - l['x0'] for l in _fl)) else 0
            if len(_fl) > _dec:
                _cx = min(l['x0'] for l in _fl[_dec:])
                _fac = _fl[_dec]['x0'] - _cx
                _comp = start_pos[0][0] - margin
                if abs(_fac - _comp) > 2 * tol_px and _fold(_f, _fl[_dec]):
                    r.warn('folio %s: the left edge of the first line '
                         'falls on a FOLD in the paper — the indent cannot be '
                         'measured on this leaf, the line is not '
                         'verifiee' % (pg['folio'] or ('f%s' % pg.get('leaf'))))
                elif abs(_fac - _comp) > 2 * tol_px:
                    # Further in on the scan than composed: read the gap
                    # again, on the ink the line detector leaves out
                    # (_opening_ink).
                    _seen = (_opening_ink(_f, _fl[_dec], _cx, tol_px)
                             if _fac > _comp else None)
                    _marks = ('; '.join('%+d px, %dx%d px, darkest %d'
                                        % (x - _cx, w, h, d)
                                        for x, w, h, d in _seen[1])
                              if _seen else '')
                    if _seen and _seen[0] is not None and \
                            abs((_seen[0] - _cx) - _comp) <= 2 * tol_px:
                        r.warn('folio %s: the first line of the body is %+d px '
                               'from the margin on the line detector, %+d px on '
                               'the scan\'s ink, as composed (%+d): it opens on '
                               'ink the line detector leaves out (%s)\n        %s'
                               % (pg['folio'] or ('f%s' % pg.get('leaf')),
                                  _fac, _seen[0] - _cx, _comp, _marks,
                                  lg[0]['text'][:44] if lg else ''))
                    else:
                        reported += 1
                        r.ko('folio %s: the first line of the body is %+d px '
                             'from the margin in the facsimile, and %+d px in the composed page '
                             '— a \\VUcontinue too many or missing?\n        %s%s'
                             % (pg['folio'] or ('f%s' % pg.get('leaf')),
                                _fac, _comp, lg[0]['text'][:44] if lg else '',
                                '' if _fac <= _comp else
                                '\n        the gap not read again: no image of the scan'
                                if _seen is None else
                                '\n        the gap on the scan, at norm < 185: %s; '
                                'darkest %d' % (_marks or 'no mark', _seen[2])))
        rows = 0
        if welded:
            r.warn('folio %s: %d lines welded into %d bands of the composed page, '
                   'each band counted for its lines, their openings and endings '
                   'not verified' % (pg['folio'] or ('f%s' % pg.get('leaf')),
                                     len(welded),
                                     len({bands[k] for k in welded})))
        for k, (x0, x1) in enumerate(start_pos):
            if k in welded:
                continue
            # A TABLE ROW begins neither at the margin nor as an indent: each of
            # its elements is laid at an abscissa surveyed from the facsimile
            # (\VUcase). The check on line openings therefore has no meaning here,
            # and that must be said rather than passed over: the count of rows set
            # aside is reported.
            # NOR HAS AN APPARATUS LINE. \VUcentre, \VUtitre and \VUsoustitre lay
            # their line by measurement, as \VUcase does for a row: neither flush
            # left nor indent governs them. The centring test below catches most of
            # them, but not those whose text is long and whose centring is optical
            # (folios 232, 233 and 234, four lines): the sure rule is to set them
            # aside on their nature, not on their position.
            if k < len(lg) and (lg[k].get('rang') or lg[k].get('apparat')):
                rows += 1
                continue
            examined += 1
            centree = abs((x0 + x1) / 2 - (margin + right) / 2) < 3 * tol_px
            if centree:
                continue                      # folio, title, apparatus line
            au_fer = _AU_FER.search(lg[k]['brut']) if k < len(lg) else None
            if au_fer and abs((right - x1) - float(au_fer.group(1)) / 25.4 * 300.0) <= tol_px:
                continue                      # flush right, at its recess
            gap = x0 - margin
            if gap <= tol_px:
                continue                      # flush left
            if abs(gap - PARA_INDENT_PX) <= tol_px:
                continue                      # paragraph indent
            if abs(gap - NOTE_INDENT_PX) <= tol_px:
                continue                      # indent of a note
            reported += 1
            t = lg[k]['text'][:44] if k < len(lg) else ''
            r.ko('folio %s line %d begins %+d px from the margin — neither flush '
                 'left (0), nor indented (%d or %d): stray space?'
                 '\n        %s'
                 % (pg['folio'] or ('f%s' % pg.get('leaf')), k + 1,
                    gap, PARA_INDENT_PX, NOTE_INDENT_PX, t))
        if rows:
            r.warn('folio %s: %d table row(s) set aside from the check on line '
                 'openings — their abscissas are surveyed one by one'
                 % (pg['folio'] or ('f%s' % pg.get('leaf')), rows))
        # Verification of line ENDINGS, WITHOUT going through the facsimile.
        #
        # The first version compared the width of each composed line with that of
        # the corresponding facsimile line. It therefore depended on the matching,
        # which slips by one rank as soon as a line is detected in excess on one
        # side -- and then produced a dozen false positives with a characteristic
        # signature (a full line facing a very short one, alternating).
        #
        # Yet the transcription already knows what needs knowing: a line followed
        # by \nl or \cc is a full line, a line that ends a paragraph is short. We
        # therefore verify the composed page against the TRANSCRIPTION, which
        # requires no matching at all.
        full_c = max(x1 - x0 for x0, x1 in start_pos)
        # The folio is set by \VUfolio, it is not part of the transcription: we
        # remove it from the list of composed lines, or the whole page compares
        # one rank out.
        start_text = list(start_pos)   # the folio has already been removed above
        if False:
            x0, x1 = start_text[0]
            margin_c = min(a for a, _ in start_text)
            right_c = max(b for _, b in start_text)
            # "Short" is measured against the WIDEST line of the page, and
            # "centred" with the same tolerance as check 11. At folio 50, the folio
            # "-- 50 --" missed the centring criterion by a little: the whole page
            # then compared one rank out, and the check accused a table row of a
            # "stray space" of 120 px which was in reality its transcribed indent.
            short = (x1 - x0) < 0.30 * full_c
            centre = abs((x0 + x1) / 2 - (margin_c + right_c) / 2) < 0.12 * full_c
            if short and centre:
                start_text = start_text[1:]
        start_pos = start_text
        lgv = lg                       # in the page's order (_page_order)
        if len(lgv) != len(start_pos):
            r.warn('folio %s: %d composed lines for %d transcribed — '
                 'line endings not verified'
                 % (pg['folio'] or ('f%s' % pg.get('leaf')),
                    len(start_pos), len(lgv)))
            continue
        # The RIGHT EDGE, not the width.
        # A first line of a paragraph is indented by \VUalinea: its width is
        # therefore 94 % of the measure although it is perfectly filled. That is
        # what made folios 18 and 19 fail -- and TeX's own trace
        # (\tracingparagraphs) said so: "b=0", null badness, the line is right.
        # What defines a full line is that it reaches the right margin.
        right_c = max(x1 for _, x1 in start_pos)
        for k, ((x0, x1), l) in enumerate(zip(start_pos, lgv)):
            if k in welded:
                continue                     # a band of several lines
            if l.get('apparat'):
                continue                     # centred line: not applicable
            # A table row is not justified: \VUrang ends it with a line ending,
            # but its matter stops where the facsimile stops it. The check on
            # endings applies to it no more than the check on openings.
            if l.get('rang'):
                continue
            pc = x1 / right_c
            expected_full = l['break'] in ('nl', 'cc')
            if expected_full and pc < 0.94:
                reported += 1
                r.ko('folio %s line %d: the transcription gives it full '
                     '(followed by \\%s) but it is only %.0f %% — '
                     'justification perdue ?\n        %s'
                     % (pg['folio'] or ('f%s' % pg.get('leaf')), k + 1,
                        l['break'], pc * 100, l['text'][:44]))
            elif not expected_full and pc > 0.995:
                # A last line of a paragraph MAY reach the margin without anything
                # being forced: it is enough for the text to fill it. This is
                # therefore only a remark, not a fault -- unlike the converse case,
                # where a line the transcription gives as full turns out short, which
                # is always a defect.
                r.warn('folio %s line %d: end of paragraph running '
                     'to the margin (%.0f %%) — to be verified'
                     '\n        %s'
                     % (pg['folio'] or ('f%s' % pg.get('leaf')), k + 1,
                        pc * 100, l['text'][:44]))
    if not reported:
        r.ok('the %d line openings are at the margin, indented or centred, '
             'and the endings agree with the facsimile' % examined)



def check_11(pages, r, tol_px=14):
    """VERTICAL position of each composed line, compared with the facsimile.

    The compositor justifies his pages vertically: measured on leaves 20 to
    39, the last baseline falls 145.3 mm below the folio to within 0.3 mm,
    whatever the number of lines. A page whose matter does not fill the
    measure is VERTICALLY JUSTIFIED: uniform leads between all the lines of
    the body, and wider white space at the articulations. Without those
    settings the text stays right line by line, but no line falls opposite
    its model: check 2 is content and the juxtaposition is not.

    We compare the tops of lines, with the constant offset removed (each
    scan has its own vertical registration, up to 10 mm). The top of a line
    depends on its ascenders: it is noisy to +/- 8 px. The tolerance is
    therefore 14 px; what we are looking for is the cumulative DRIFT, which
    reaches 100 px and more when the vertical justification is not
    reproduced.

    Line for line where the two pages count the same lines; elsewhere -- 70
    pages of 220 on 7 December 2026, never measured before -- paired on the
    steps between consecutive lines, with lines left alone on either side
    (_pair_lines), and refused rather than accused where too few pair. A
    line added by ruling (_ADDED_LINES) moves every line under it a leading
    down, which is the decision and not a drift. The body and the notes are
    smoothed each on its own (see « THE NOTES APART FROM THE BODY » below).
    """
    import numpy as np
    pdf = os.path.join(P, 'gramatiko.pdf')
    if not os.path.exists(pdf):
        r.ko('gramatiko.pdf missing')
        return
    comp = cache.compose(pdf, len(pages))
    worst = 0.0; worst_page = None; examined = 0; alone = 0
    for i, pg in enumerate(pages, 1):
        try:
            leaf = int(pg['leaf']) if pg.get('leaf') else int(pg['folio']) + 4
        except (ValueError, TypeError):
            continue
        if i not in comp:
            continue
        cl = comp[i]['lines']
        fl = cache.leaf(leaf)['lines']
        name = pg['folio'] or ('f%s' % leaf)
        # Line for line where the counts agree, as on the 151 pages measured
        # since the first cut; elsewhere on the steps, with lines left alone
        # (_pair_lines). Each refusal of the first says why, and the second
        # is tried after it.
        why = None
        if len(cl) != len(fl) or len(cl) < 6:
            why = ('%d composed lines for %d surveyed in the facsimile'
                   % (len(cl), len(fl)))
        elif _slipped(fl, cl) is not None:
            k = _slipped(fl, cl)
            why = ('lines %d and %d pair with the next line once shifted by '
                   'one — a line lost on one side and two welded on the other, '
                   'the counts agree by accident' % (k, k + 1))
        if why is None:
            # A WELD THE WIDTHS DO NOT SEE. Folio 147 was accused of 44 px
            # (3.77 mm), the worst drift of the book, and it is right: the
            # descenders of « bar : papero, plumo » touch the ascenders of
            # « Ta sufixo darfas » under them, and the composed page's
            # detection makes one band of the two (1075-1148 px); the scan's
            # loses a line near the foot of the page. 40 for 40, and lines 21
            # to 30 paired one apart -- by a whole pitch, 41 px, plus 3.
            # _slipped asks two consecutive pairs to disagree in width, and
            # « Ta sufixo » against « plikendo » are both full lines. The
            # composed page's bands are counted against the transcription's
            # lines, as check 9 does: over the 151 pages measured, folio 147
            # alone disagrees, 39 for 40.
            text_bands = len(cl) - _folio_band(pg, cl)
            lg_all = [l for l in pg['lines'] if l['text']]
            if text_bands != len(lg_all):
                why = ('%d composed lines for %d transcribed — two lines '
                       'welded on the composed page, the counts agree by '
                       'accident' % (text_bands, len(lg_all)))
        if why is None:
            pairs = list(zip(range(len(fl)), range(len(cl))))
        else:
            pairs = _pair_lines(pg, fl, cl)
            if pairs is None:
                r.warn('folio %s: %s; paired on the steps, too few lines '
                       'pair — vertical drift not measured' % (name, why))
                continue
            alone += 1
        examined += 1
        # A LINE ADDED BY RULING stands where 1925 has none, and every line
        # under it a leading lower: that is the decision, not a drift.
        lower = _added_line(pg, comp[i]['lines'])
        notes = _note_flags(pg, comp[i]['lines'], pairs)
        fl = [fl[a] for a, _ in pairs]
        cl = [cl[c] for _, c in pairs]
        d = np.array([c['y0'] - a['y0'] - (_LEADING_PX if lower is not None
                                           and k > lower else 0.0)
                      for (a, c), k in zip(zip(fl, cl), (c for _, c in pairs))],
                     float)
        res = d - np.median(d)
        # The line named in a failure: the composed page's, counted from the
        # first under the folio.
        at = [c - _folio_band(pg, comp[i]['lines']) for _, c in pairs]
        # The folio carries only two rules and two digits: its detected top
        # depends on the rule, not on an ascender, and falls outside the ordinary
        # noise. It is placed by \VUfolioY, measured separately; we do not let it
        # weigh on the drift of the text block. (_pair_lines has left it out
        # already, and the first line of its body may be as narrow: folio
        # 194's « --- E -u? ».)
        if why is None and fl and \
                fl[0]['x1'] - fl[0]['x0'] < 0.25 * max(l['x1'] - l['x0'] for l in fl):
            res = res[1:]
            at = at[1:]
            if notes is not None:
                notes = notes[1:]
        if not len(res):
            continue
        # The top of a line depends on its ascenders: it is noisy to +/- 8 px
        # without anything moving in the composition. Taken over the MAXIMUM of
        # 40 lines, that noise alone crosses the tolerance. We filter it with a
        # rolling median of three lines: an offset of vertical justification
        # lasts whole lines and survives it, the ascender noise does not.
        #
        # THE NOTES APART FROM THE BODY. Taken over the whole page, the median
        # read a page's last line as the mean of two: folio 12's one note line
        # stood 20 px over the median while the body's last line stood 20 px
        # under it, and the page read 13 px -- its rule cut the descenders of
        # « Angla give », and the check passed it; folio 172's, 24 px from its
        # body, read 10.5. The note block is placed by \VUnotes, not by the
        # body's leading: its offset is its own, and a median of three that
        # straddles the two blocks averages one block's offset against the
        # other's. The median is taken within each run of body lines and of
        # note lines, where the composed page's bands count the
        # transcription's lines (214 pages of 220 on 7 December 2026); a run
        # of one or two lines is read as it stands. On the PDF of d1c71e3 this
        # accuses folios 12 and 172, 20 px each, and no other page.
        smoothed = np.empty_like(res)
        for a, b in _runs(notes, len(res)):
            seg = res[a:b]
            smoothed[a:b] = ([np.median(seg[max(0, k - 1):k + 2])
                              for k in range(len(seg))]
                             if len(seg) >= 3 else seg)
        amp = float(np.abs(smoothed).max())
        res = smoothed
        if amp > worst:
            worst, worst_page = amp, pg['folio'] or ('f%s' % leaf)
        if amp > tol_px:
            k = int(np.abs(res).argmax())
            r.ko('folio %s: vertical drift of %.0f px (%.2f mm) at '
                 'line %d%s — the page\u2019s vertical justification not '
                 'reproduced' % (name, amp, amp * 25.4 / 300, at[k],
                                 '' if why is None else
                                 ', paired with lines left alone'))
    if examined:
        r.ok('maximum vertical drift %.0f px (%.2f mm, folio %s) over '
             '%d pages, %d of them paired with lines left alone'
             % (worst, worst * 25.4 / 300, worst_page, examined, alone))


CHECKS = {1: check_1, 2: check_2, 3: check_3, 4: check_4,
             5: check_5, 6: check_6, 7: check_7, 8: check_8,
             9: check_9, 10: check_10, 11: check_11,
             12: check_12}
TITLES = {
    1: 'Check 1 — pagination and overflows',
    2: 'Check 2 — line-by-line comparison, PDF / transcription',
    3: 'Check 3 — \\cc between two letters, conforming to D. 485',
    4: 'Check 4 — \\nl never inside a word',
    5: 'Check 5 — no line begins with : ; ! ?',
    6: 'Check 6 — no line begins with low punctuation',
    7: 'Check 7 — minimum effective margin',
    8: 'Check 8 — visual juxtaposition at 300 dpi',
    9: 'Check 9 — weight line by line (bold, italic, size)',
    10: 'Check 10 — alignment of line openings and endings',
    11: 'Check 11 — vertical position of the lines',
    12: 'Check 12 — each note is a paragraph',
}


def main():
    wanted = [int(a) for a in sys.argv[1:] if a.isdigit()] or sorted(CHECKS)
    pages = read_transcription()
    print('Transcription: %d pages, %d lines.'
          % (len(pages), sum(len(p['lines']) for p in pages)))
    total_e = total_a = 0
    for c in wanted:
        r = Report()
        try:
            CHECKS[c](pages, r)
        except Exception as e:
            r.ko('the check raised an exception: %r' % (e,))
        r.print_out(TITLES[c])
        total_e += r.failures
        total_a += r.warnings
    print('\n%s%d failure(s)%s, %d note(s).'
          % (RED if total_e else GREEN, total_e, RESET, total_a))
    return 1 if total_e else 0


if __name__ == '__main__':
    sys.exit(main())
