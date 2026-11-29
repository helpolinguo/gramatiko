#!/usr/bin/env python3
"""THE VOLUME IS TAGGED: PDF/A-1a (PDF/A-2a until 29 November 2026; see tools/pdfa.py).

Run by build.mk after tools/word_spaces.py and before tools/pdfa.py. A
tagged PDF says what its content IS -- headings, paragraphs, notes, the
portrait -- and what is only decoration, so that a reader for the blind,
or any program, reads the book and not its layout.

WHERE THE STRUCTURE COMES FROM. Not from the PDF's geometry, which would be
a guess: from the transcription, read by tools/html.py exactly as for the
reading page -- its blocks (chapter titles, sub-headings, paragraphs,
centred lines, rows) and its notes, each with its text page by page. The
PDF and the page therefore agree by construction. The rule that ties the two
is the volume's own: one line of the facsimile is one line of the PDF. Each
line of the PDF (its runs, by baseline, superscripts with it) is found in
its page's fragments by its letters and digits; a paragraph crossing a page
is one element, with its lines on both. What finds no fragment is reported.

WHAT IS DECORATION (an artifact, outside the structure): the folios, the
printer's signature marks at the foot of a sheet, the hidden credit line,
every rule and path, the cover's vignette and the final fleuron, the
ornaments, and the lines that are only marks (the large braces of tables,
the asterisms). The portrait is a Figure, described by its caption.

THE TABLES of folios 31, 32, 94 and 220 are Tables: a row of the
transcription (\\VUrang) is a TR, and a cell (\\VUcase, its leader dots
folded into it) a TD, in the columns and with the spans the reading page
draws -- html.py's table_grid. A first row whose first column is empty,
in a table of three rows or more whose other rows all fill it, is a row of
column heads (TH): « Singularo / Pluralo », « En E. F. I. S. / En D. ».
The braces are artifacts, and so is folio 220's diagram of dots, which
has no letter. Each glyph goes to its cell by the letters of
the cells in the transcription's order, which is the order pdfTeX set
them in; a run of glyphs that crosses two cells is cut in two.

THE TABELO (leaves 229-236): html.py reads its entries, and the reading
page, which builds its own table of contents, sets none of them. Here each
is a TOCI of a TOC; the entries the book indents under an entry, a TOC
within it; and the line is a Link where it is one, the link annotation in
the structure by an object reference. « Pagini. », the head of the column
of numbers, is a paragraph. The two catalogues of the last page, whose
numbers are prices and link nowhere, are lists (L, LI, LBody), an item set
on two lines one item.

A WORD BROKEN AT THE END OF A LINE: the hyphen the typesetter added there
(\\cc) reads as a soft hyphen, U+00AD, by an /ActualText -- what the PDF
format prescribes for a hyphen of division, so that a reader may join
« interna- cionajo ». A hyphen the word itself carries (-\\nl) stays one.
Which is which, the transcription says: html.py's text of the line keeps
the second and not the first.

Marked content never crosses q/Q or BT/ET, and keeps whole the one marked
span already in the file, folio 100's cube root (its /ActualText, « ∛ »).
A run of glyphs cut in two -- between two cells, before a soft hyphen --
is two TJ, the second starting where the first leaves the pen: nothing on
the page moves.

Usage: python3 tools/tags.py gramatiko.pdf     (rewrites it in place)
"""
import collections
import importlib.util
import os
import re
import sys
import warnings

import pypdf
from pypdf._cmap import get_encoding
from pypdf.generic import (ArrayObject, BooleanObject, ByteStringObject,
                           ContentStream, DictionaryObject, FloatObject,
                           NameObject, NumberObject, TextStringObject,
                           create_string_object)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEAF0 = 3                       # page 1 of the PDF is leaf 3
FRONT = range(3, 8)             # cover, half-title, title pages
TABELO = range(229, 237)        # the analytical index, the list of appendices
PORTRAIT_LEAF = 7
TITLE = 'kompletagramatikodetalozadilalinguointernacionaido'
INDENT = r'\VUindexRenfoncement'     # a Tabelo entry indented under the one above
SHY = '\u00ad'                        # the soft hyphen
HYPHENS = ('-', SHY)


def load_html():
    spec = importlib.util.spec_from_file_location(
        'gramatiko_html', os.path.join(ROOT, 'tools', 'html.py'))
    mod = importlib.util.module_from_spec(spec)
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        spec.loader.exec_module(mod)
    return mod


H = load_html()


def norm(t):
    return ''.join(c.lower() for c in t if c.isalnum())


def fragment(h):
    """A fragment's plain text, its letters and digits (as norm() gives
    them), and the place of each of those in the plain text."""
    plain = H.plain_text(h)
    letters, where = [], []
    for j, c in enumerate(plain):
        if c.isalnum():
            for ch in c.lower():
                letters.append(ch)
                where.append(j)
    return plain, ''.join(letters), where


# -- the transcription ----------------------------------------------------
def model():
    """html.py's reading of every leaf -- the reading page takes up leaves 8
    to 228; here all of them -- with the notes attached to their blocks."""
    rel = H.Transcription()
    raw = []
    texts = []
    for name in H.FILES:
        s = H.strip_comments(open(os.path.join(H.CONTENT, name), encoding='utf-8').read())
        texts.append(s)
        for m in re.finditer(r'\\begin\{VUpage\}(\[[^\]]*\])?\{([^}]*)\}', s):
            leaf = int((m.group(1) or '[0]')[1:-1] or 0)
            fo = m.group(2).strip()
            raw.append((leaf, int(fo) if fo else None))
    rel.folios = H.folio_table(raw)
    for s in texts:
        for m in re.finditer(r'\\begin\{VUpage\}(\[[^\]]*\])?\{([^}]*)\}', s):
            leaf = int((m.group(1) or '[0]')[1:-1] or 0)
            end = s.index('\\end{VUpage}', m.end())
            rel.page(leaf, m.group(2), s[m.end():end])
    rel.close_para()
    H.attach_notes(rel)
    return rel


# -- the PDF's text -------------------------------------------------------
def mul(m, n):
    a, b, c, d, e, f = m
    A, B, C, D, E, F = n
    return [a * A + b * C, a * B + b * D, c * A + d * C, c * B + d * D,
            e * A + f * C + E, e * B + f * D + F]


def decode(page, ops):
    """For each text-showing op: its Unicode text (an /ActualText in force
    replaces what it covers), its size and its position on the page."""
    fonts = page['/Resources']['/Font']
    maps, names = {}, {}
    out = {}
    font, size = None, 0.0
    ctm, stack = [1, 0, 0, 1, 0, 0], []
    tm = tlm = [1, 0, 0, 1, 0, 0]
    bt = 0
    actual = None           # the /ActualText of the span we are in
    for i, (operands, op) in enumerate(ops):
        if op == b'q':
            stack.append(ctm)
        elif op == b'Q':
            ctm = stack.pop() if stack else [1, 0, 0, 1, 0, 0]
        elif op == b'cm':
            ctm = mul([float(x) for x in operands], ctm)
        elif op == b'BT':
            bt += 1
            tm = tlm = [1, 0, 0, 1, 0, 0]
        elif op == b'Tf':
            font, size = operands[0], float(operands[1])
            if font not in maps:
                f = fonts[font].get_object()
                maps[font] = get_encoding(f)
                names[font] = str(f.get('/BaseFont', ''))
        elif op == b'Tm':
            tm = tlm = [float(x) for x in operands]
        elif op in (b'Td', b'TD'):
            tlm = mul([1, 0, 0, 1, float(operands[0]), float(operands[1])], tlm)
            tm = tlm
        elif op == b'BDC':
            props = operands[1] if len(operands) > 1 else None
            if isinstance(props, DictionaryObject) and '/ActualText' in props:
                actual = [str(props['/ActualText']), False]
        elif op == b'EMC':
            actual = None
        elif op in (b'TJ', b'Tj'):
            arr = operands[0] if op == b'TJ' else [operands[0]]
            enc, cmap = maps[font]
            glyphs = []                     # (byte, its text), byte by byte
            for e in arr:
                if isinstance(e, (NumberObject, FloatObject)):
                    continue
                for c in bytes(e.original_bytes):
                    ch = chr(c)
                    if ch in cmap:
                        t = cmap[ch]
                    elif isinstance(enc, dict) and c in enc:
                        t = enc[c]
                    else:
                        t = ch
                    glyphs.append((len(glyphs), t))
            text = ''.join(t for _, t in glyphs)
            spanned = actual is not None
            if spanned:                     # the span's text, given once
                text = '' if actual[1] else actual[0]
                actual[1] = True
            m = mul(tm, ctm)
            scale = abs(m[3] / tm[3]) if tm[3] else 1.0
            out[i] = {'text': text, 'size': size * scale, 'x': m[4], 'y': m[5],
                      'bt': bt, 'glyphs': glyphs, 'font': names[font],
                      'spanned': spanned}
    return out


def lines_of(runs):
    lines = []
    for i in sorted(runs):
        r = runs[i]
        if r['size'] < 1:
            continue
        L = lines[-1] if lines else None
        if L and L['bt'] == r['bt'] and abs(L['y'] - r['y']) <= 0.6 * max(r['size'], L['size']):
            L['ops'].append(i)
        else:
            lines.append({'y': r['y'], 'size': r['size'], 'bt': r['bt'], 'ops': [i]})
    for L in lines:
        L['text'] = ''.join(runs[i]['text'] for i in L['ops'])
        L['norm'] = norm(L['text'])
    return lines


OPENING = set('\u00ab([{\u2039\u201c\u2018')
FOLIO = re.compile(r'^\s*[\u2013\u2014-]\s*\d+\s*[\u2013\u2014-]\s*$')
SIGNATURE = re.compile(r'^\s*\d{1,2}\s*\*?\s*$')


# -- the elements ---------------------------------------------------------
class Elem(object):
    __slots__ = ('type', 'kids', 'mcrs', 'alt', 'ident', 'ref', 'attrs', 'objrs')

    def __init__(self, type_, alt=None, ident=None, attrs=None):
        self.type, self.kids, self.mcrs = type_, [], []
        self.alt, self.ident, self.ref = alt, ident, None
        self.attrs = attrs          # /A: a cell's span, a head's scope
        self.objrs = []             # a Link's annotation: (annotation, page)


KIND = {'tit': 'H1', 'sub': 'H2', 'p': 'P', 'cen': 'P', 'fer': 'P',
        'rango': 'P', 'tab': 'Table', 'avizo': None, 'orn': None, 'fig': None}


def tabelo(rel):
    """The Tabelo's entries as elements: ({entry: element}, {block: the
    elements read after it}). A run of entries -- those between two
    headings -- is a TOC if its numbers are pages, which link; a list if
    they are prices, which do not (the catalogues of folio 232)."""
    elem, after = {}, collections.defaultdict(list)
    runs = []
    for n, entry in enumerate(rel.index_entries):
        if not runs or runs[-1][0] != entry[1]:
            runs.append((entry[1], []))
        runs[-1][1].append(n)
    for nb, run in runs:
        linked = any(re.fullmatch(r'\d+', rel.index_entries[n][5].strip()) for n in run)
        box = Elem('TOC' if linked else 'L')
        top = sub = None
        for n in run:
            leaf, _, macro, indent, entry, number = rel.index_entries[n]
            indent = (indent or '').strip()
            if not H.plain_text(H.inline(entry)).strip():
                e = Elem('P')                   # « Pagini. », a column's head
                after[nb - 1].append(e)
            elif indent == INDENT:
                if not linked or top is None:
                    raise SystemExit('tags: leaf %d: an indented entry under nothing' % leaf)
                if sub is None:
                    sub = Elem('TOC')
                    top.kids.append(sub)
                e = Elem('TOCI')
                sub.kids.append(e)
            elif indent:
                e = elem[n - 1]                 # the second line of an item
            elif linked:
                e = top = Elem('TOCI')
                sub = None
                box.kids.append(e)
            else:
                li, e = Elem('LI'), Elem('LBody')
                li.kids.append(e)
                box.kids.append(li)
                top, sub = e, None
            elem[n] = e
        after[nb - 1].append(box)
    return elem, after


def trailing_hyphen(L, runs):
    """(op, byte) of a hyphen that ends a line straight after a letter."""
    seq = [(i, b, t) for i in L['ops'] if not runs[i]['spanned']
           for b, t in runs[i]['glyphs'] if t.strip()]
    if len(seq) >= 2 and seq[-1][2] in HYPHENS and seq[-2][2][-1:].isalnum():
        return seq[-1][0], seq[-1][1]
    return None


def assign(rel, reader):
    """Every text op of the PDF -> an element, or None (an artifact).
    Returns the elements and, page by page, what mark() needs."""
    entry_elem, after = tabelo(rel)
    # each leaf's fragments, in the transcription's order: the blocks, the
    # Tabelo's entries after the block they follow, the notes
    by_leaf = collections.defaultdict(list)
    for bi, b in enumerate(rel.blocks):
        for leaf, folio, h in b.frags:
            by_leaf[leaf].append(((bi, 0), ('b', bi), fragment(h)))
    for n, (leaf, nb, macro, indent, entry, number) in enumerate(rel.index_entries):
        by_leaf[leaf].append(((nb - 1, 1), ('t', n),
                              fragment(H.inline(entry) + ' ' + H.inline(number))))
    for leaf, key, h in rel.note_frags:
        by_leaf[leaf].append(((len(rel.blocks), 0), ('n', key), fragment(h)))
    for leaf in by_leaf:
        by_leaf[leaf].sort(key=lambda f: f[0])

    block_elem, note_elem = {}, {}
    for bi, b in enumerate(rel.blocks):
        t = KIND.get(b.kind)
        if t:
            block_elem[bi] = Elem(t)
    for key, nt in rel.notes.items():
        note_elem[key] = Elem('Note', ident=nt['id'])
    # THE TITLE PAGES: on each, the title's own lines are ONE heading --
    # « KOMPLETA GRAMATIKO DETALOZA » / « DI LA » / « LINGUO INTERNACIONA IDO »
    # are three apparatus lines and one title. A first cut shared one heading
    # among the pages, and the cover's title and the title page's read as
    # one: each page has its own. Every other line there is a paragraph.
    titles = {}
    for bi, b in enumerate(rel.blocks):
        if b.frags and b.frags[0][0] in FRONT and b.kind in ('tit', 'cen'):
            leaf = b.frags[0][0]
            if norm(''.join(H.plain_text(h) for _, _, h in b.frags)) in TITLE:
                block_elem[bi] = titles.setdefault(leaf, Elem('H1'))
            else:
                block_elem[bi] = Elem('P')

    def element(key):
        if key[0] == 'b':
            return block_elem.get(key[1])
        if key[0] == 't':
            return entry_elem[key[1]]
        return note_elem.get(key[1])

    pages = {}
    stats = collections.Counter()
    unmatched = []
    for pi, page in enumerate(reader.pages):
        leaf = pi + LEAF0
        ops = ContentStream(page.get_contents(), reader).operations
        runs = decode(page, ops)
        lines = lines_of(runs)
        bounds, text, k = [], [], 0
        for _, key, (plain, letters, where) in by_leaf.get(leaf, []):
            bounds.append((k, k + len(letters), key, plain, where))
            text.append(letters)
            k += len(letters)
        text = ''.join(text)

        def at(pos):
            for a, b_, key, plain, where in bounds:
                if a <= pos < b_:
                    return key, plain, where[pos - a]
            return None, '', 0

        used = [False] * len(text)
        assigned, hyphens, entries = {}, [], []
        line_of = {i: n for n, L in enumerate(lines) for i in L['ops']}
        lowest = min((L['y'] for L in lines if L['norm']), default=None)
        pos = 0
        for L in lines:
            if not L['norm'] or FOLIO.match(L['text']) or \
                    (SIGNATURE.match(L['text']) and L['y'] == lowest):
                for i in L['ops']:
                    assigned[i] = None
                stats['artifact lines'] += 1
                continue
            n = L['norm']
            k = text.find(n, pos)
            if k < 0 or any(used[k:k + len(n)]):
                start, k = 0, -1
                while True:
                    k = text.find(n, start)
                    if k < 0 or not any(used[k:k + len(n)]):
                        break
                    start = k + 1
            if k >= 0:
                # each op takes the element at its own place in the line. A
                # mark with no letter has no place of its own: a CLOSING mark
                # (. , ; : » ) ...) belongs to what precedes it, an opening one
                # (« ( [) to what follows. A first cut gave every mark the
                # place of the next letter, and folio 2's « . » » opened the
                # paragraph after the one it closed.
                p = k
                for i in L['ops']:
                    m = norm(runs[i]['text'])
                    if m:
                        assigned[i] = element(at(p)[0])
                    else:
                        t = runs[i]['text'].strip()
                        forward = t[:1] in OPENING or p == k
                        assigned[i] = element(at(p if forward else p - 1)[0])
                    p += len(m)
                for j in range(k, k + len(n)):
                    used[j] = True
                pos = k + len(n)
                last = k + len(n) - 1
                stats['lines'] += 1
            else:
                # run by run, near where the page has got to
                ok, last = True, None
                for i in L['ops']:
                    m = norm(runs[i]['text'])
                    if not m:
                        continue
                    k = text.find(m, max(0, pos - 200))
                    while k >= 0 and any(used[k:k + len(m)]):
                        k = text.find(m, k + 1)
                    if k < 0:
                        ok = False
                        break
                    assigned[i] = element(at(k)[0])
                    for j in range(k, k + len(m)):
                        used[j] = True
                    last = k + len(m) - 1
                if not ok:
                    unmatched.append((pi + 1, L['text'][:60]))
                    for i in L['ops']:
                        assigned[i] = None
                    continue
                prev = None
                for i in L['ops']:
                    if i in assigned:
                        prev = assigned[i]
                    else:
                        assigned[i] = prev
                stats['lines by run'] += 1
            key, plain, j = at(last)
            if key and key[0] == 't':
                entries.append((L, entry_elem[key[1]]))
            # A HYPHEN OF DIVISION, OR THE WORD'S OWN: the line's text in the
            # transcription says. After its last letter html.py's text goes
            # on with the word (\cc) or with a hyphen (-\nl).
            h = trailing_hyphen(L, runs)
            if h and key and plain[j + 1:j + 2] not in HYPHENS:
                hyphens.append(h)
        # runs below 1 pt (the hidden credit line) and anything left: artifacts
        for i in runs:
            assigned.setdefault(i, None)
        pages[pi] = {'ops': ops, 'runs': runs, 'lines': lines, 'line_of': line_of,
                     'assigned': assigned, 'cuts': {}, 'hyphens': hyphens,
                     'entries': entries}
    for bi, b in enumerate(rel.blocks):
        if b.kind == 'tab' and b.rows:
            if tabulate(b, block_elem[bi], pages):
                stats['tables'] += 1
    return block_elem, note_elem, after, pages, stats, unmatched


def tabulate(b, table, pages):
    """A table's rows and cells; each of its glyphs to its cell. False if
    the table has no letter (folio 220's rows of dots: artifacts)."""
    cols, grid, scope, sub, mid = H.table_grid(b.rows)
    text_cols = [j for j, (x, brace) in enumerate(cols) if not brace]
    first, nrows = text_cols[0], len(b.rows)
    head = nrows >= 3 and not grid[0][first] and \
        all(grid[r][first] or (r, first) in sub for r in range(1, nrows))
    cell_of = {}
    for r in range(nrows):
        tr = Elem('TR')
        table.kids.append(tr)
        for j in text_cols:
            if (r, j) in sub:
                continue
            attrs = {}
            if scope.get((r, j), 1) > 1:
                attrs['/RowSpan'] = scope[(r, j)]
            if r == 0 and head:
                attrs['/Scope'] = '/Column'
            td = Elem('TH' if r == 0 and head else 'TD', attrs=attrs or None)
            tr.kids.append(td)
            for c in grid[r][j]:
                cell_of[id(c)] = td
    # the cells' letters in the transcription's order, which is pdfTeX's
    seq = [cell_of[id(c)] for row in b.rows for c in row
           for _ in norm(H.plain_text(c['h']))]
    glyphs = []
    for pi in sorted(pages):
        P = pages[pi]
        for i in sorted(P['runs']):
            if P['assigned'].get(i) is table:
                if P['runs'][i]['spanned']:
                    raise SystemExit('tags: a marked span in a table, page %d' % (pi + 1))
                brace = 'CMEX' in P['runs'][i]['font'].upper()
                for byte, t in P['runs'][i]['glyphs']:
                    glyphs.append([pi, i, byte, t, brace, None])
    if not glyphs:
        table.kids = []
        return False
    k = 0
    for g in glyphs:
        m = norm(g[3])
        if m and not g[4]:
            if k + len(m) > len(seq) or len(set(seq[k:k + len(m)])) != 1:
                break
            g[5] = seq[k]
            k += len(m)
    if k != len(seq):
        raise SystemExit('tags: table of leaf %d: %d of its %d letters found'
                         % (b.frags[0][0], k, len(seq)))
    # a mark with no letter: closing, to the cell before it on its line;
    # opening, or first on its line, to the cell after it. A brace: an artifact.
    line = [(g[0], pages[g[0]]['line_of'].get(g[1])) for g in glyphs]
    for n, g in enumerate(glyphs):
        if g[4] or g[5] is not None:
            continue
        back = next((glyphs[q][5] for q in range(n - 1, -1, -1)
                     if line[q] == line[n] and glyphs[q][5] is not None), None)
        ahead = next((glyphs[q][5] for q in range(n + 1, len(glyphs))
                      if line[q] == line[n] and glyphs[q][5] is not None), None)
        g[5] = ahead if (g[3].strip()[:1] in OPENING or back is None) else back
    for pi, i, byte, t, brace, td in glyphs:
        cuts = pages[pi]['cuts'].setdefault(i, [None] * len(pages[pi]['runs'][i]['glyphs']))
        cuts[byte] = td
    return True


def segments(P):
    """The ops of a page cut in pieces: {op: [(first byte, element, actual
    text)]}; an op that stays whole keeps its one element in `assigned`."""
    segs = {}
    shy = collections.defaultdict(set)
    for i, byte in P['hyphens']:
        shy[i].add(byte)
    for i in set(P['cuts']) | set(shy):
        n = len(P['runs'][i]['glyphs'])
        target = P['cuts'].get(i) or [P['assigned'].get(i)] * n
        out = []
        for byte in range(n):
            actual = SHY if byte in shy[i] else None
            if out and out[-1][1] is target[byte] and out[-1][2] is None \
                    and actual is None:
                continue
            out.append((byte, target[byte], actual))
        if len(out) == 1 and out[0][2] is None:
            P['assigned'][i] = out[0][1]
        else:
            segs[i] = out
    return segs


def pieces(operands, op, segs):
    """Cut a TJ (or a Tj) before the first byte of each segment: [(array,
    element, actual text)]. A kern stays with the glyphs before it, and the
    second array starts where the first leaves the pen."""
    arr = operands[0] if op == b'TJ' else [operands[0]]
    cuts = [sg[0] for sg in segs[1:]]
    out, cur, flat, c = [], ArrayObject(), 0, 0
    for e in arr:
        if isinstance(e, (NumberObject, FloatObject)):
            cur.append(e)
            continue
        bs = bytes(e.original_bytes)
        j = 0
        while c < len(cuts) and cuts[c] < flat + len(bs):
            cut = cuts[c] - flat
            if cut > j:
                cur.append(create_string_object(bs[j:cut]))
            out.append(cur)
            cur, j, c = ArrayObject(), cut, c + 1
        if j < len(bs):
            cur.append(create_string_object(bs[j:]))
        flat += len(bs)
    out.append(cur)
    assert len(out) == len(segs)
    return [(a, sg[1], sg[2]) for a, sg in zip(out, segs)]


# -- the marked content ---------------------------------------------------
PATH_BUILD = {b'm', b'l', b'c', b'v', b'y', b'h', b're'}
PATH_PAINT = {b'S', b's', b'f', b'F', b'f*', b'B', b'B*', b'b', b'b*', b'n'}
CLOSERS = {b'q', b'Q', b'BT', b'ET'}


def mark(page_ref, P, segs, figure):
    """Wrap each element's content in /Tag <</MCID n>> BDC ... EMC and the
    rest in /Artifact BMC ... EMC. Returns the new ops and the MCID list."""
    ops, assigned, line_of = P['ops'], P['assigned'], P['line_of']
    new, mcids = [], []
    cur = None                  # ('e', elem, line) or ('a',)
    depth = 0                   # inside a marked span already in the file
    in_path = False

    def close():
        nonlocal cur
        if cur is not None:
            new.append(([], b'EMC'))
            cur = None

    def open_(g):
        nonlocal cur
        if g[0] == 'e':
            mcid = len(mcids)
            mcids.append(g[1])
            g[1].mcrs.append((page_ref, mcid))
            props = DictionaryObject({NameObject('/MCID'): NumberObject(mcid)})
            new.append(([NameObject('/' + g[1].type), props], b'BDC'))
        else:
            new.append(([NameObject('/Artifact')], b'BMC'))
        cur = g

    def switch(g):
        if g != cur:
            close()
            open_(g)

    def group(i, op):
        # ONE SEQUENCE PER LINE: a first cut wrapped all of an element's
        # lines in one sequence, and a reader following the tags got the
        # lines with nothing between them -- « rezultasde la selekto ».
        if op in (b'TJ', b'Tj'):
            e = assigned.get(i)
            return ('e', e, line_of.get(i)) if e is not None else ('a',)
        if op == b'Do':
            return ('e', figure, None) if figure is not None else ('a',)
        if op in PATH_BUILD or op in PATH_PAINT or op in (b'sh', b'BI'):
            return ('a',)
        return None

    for i, (operands, op) in enumerate(ops):
        if op in (b'BDC', b'BMC'):
            # a span already in the file: open ours for what it covers first
            if depth == 0:
                g = None
                for j in range(i + 1, len(ops)):
                    g = group(j, ops[j][1])
                    if g is not None:
                        break
                if g is not None:
                    switch(g)
            depth += 1
            new.append((operands, op))
            continue
        if op == b'EMC' and depth > 0:
            depth -= 1
            new.append((operands, op))
            continue
        if depth > 0:
            new.append((operands, op))
            continue
        if op in CLOSERS:
            close()
            new.append((operands, op))
            continue
        if i in segs:
            for arr, e, actual in pieces(operands, op, segs[i]):
                switch(('e', e, line_of.get(i)) if e is not None else ('a',))
                if actual is not None:
                    new.append(([NameObject('/Span'), DictionaryObject(
                        {NameObject('/ActualText'): TextStringObject(actual)})], b'BDC'))
                new.append(([arr], b'TJ'))
                if actual is not None:
                    new.append(([], b'EMC'))
            in_path = False
            continue
        g = group(i, op)
        if g is None:
            new.append((operands, op))
            continue
        if op in PATH_BUILD and in_path:
            new.append((operands, op))
            continue
        switch(g)
        in_path = op in PATH_BUILD
        if op in PATH_PAINT:
            in_path = False
        new.append((operands, op))
    close()
    return new, mcids


def link(writer_page, P, pi):
    """The Tabelo's link annotations of a page: each to the one entry line
    its rectangle holds, which becomes a Link within the entry's element.
    Returns [(annotation, Link)]."""
    out = []
    for a in writer_page.get('/Annots', []):
        annot = a.get_object()
        if annot.get('/Subtype') != '/Link':
            continue
        x1, y1, x2, y2 = [float(v) for v in annot['/Rect']]
        lo, hi = min(y1, y2), max(y1, y2)
        hit = [(L, e) for L, e in P['entries'] if lo <= L['y'] <= hi]
        if len(hit) != 1:
            raise SystemExit('tags: page %d: a link over %d entries' % (pi + 1, len(hit)))
        L, e = hit[0]
        lk = Elem('Link')
        lk.objrs.append((a, writer_page.indirect_reference))
        at = next((n for n, k in enumerate(e.kids) if k.type == 'TOC'), len(e.kids))
        e.kids.insert(at, lk)
        for i in L['ops']:
            if P['assigned'].get(i) is e:
                P['assigned'][i] = lk
            if i in P['cuts']:
                P['cuts'][i] = [lk if t is e else t for t in P['cuts'][i]]
        out.append((annot, lk))
    return out


def build(path):
    reader = pypdf.PdfReader(path)
    root = reader.trailer['/Root']
    if '/StructTreeRoot' in root:
        print('tags: %s is already tagged' % path)
        return
    rel = model()
    block_elem, note_elem, after, pages, stats, unmatched = assign(rel, reader)
    if unmatched:
        for u in unmatched[:20]:
            print('tags: no fragment for page %d: %r' % u)
        raise SystemExit('tags: %d lines found no fragment' % len(unmatched))

    writer = pypdf.PdfWriter(clone_from=reader, keep_initial_header=True)
    figure = Elem('Figure', alt=H.plain_text(H.CAPTION))
    parent_tree = ArrayObject()
    links = []
    for pi, page in enumerate(writer.pages):
        P = pages[pi]
        here = link(page, P, pi)
        if here:
            page[NameObject('/Tabs')] = NameObject('/S')
            links.extend(here)
        segs = segments(P)
        stats['soft hyphens'] += sum(1 for sg in segs.values() for x in sg if x[2])
        fig = figure if pi + LEAF0 == PORTRAIT_LEAF else None
        new, mcids = mark(page.indirect_reference, P, segs, fig)
        cs = ContentStream(None, writer)
        cs.operations = new
        page.replace_contents(cs)
        page.compress_content_streams()
        page[NameObject('/StructParents')] = NumberObject(pi)
        parent_tree.append(NumberObject(pi))
        parent_tree.append(mcids)            # elements, resolved below

    # the reading order: the blocks in order, each followed by the notes it
    # calls and by what the Tabelo sets after it; the portrait where its
    # page falls
    order, seen = [], set()

    def add(e):
        if e is not None and id(e) not in seen and (e.mcrs or e.kids):
            seen.add(id(e))
            order.append(e)

    pending = [(PORTRAIT_LEAF, figure)]
    for bi, b in enumerate(rel.blocks):
        while pending and b.frags and b.frags[0][0] > pending[0][0]:
            add(pending.pop(0)[1])
        add(block_elem.get(bi))
        for key in b.notes_here:
            add(note_elem.get(key))
        for e in after.get(bi, []):
            add(e)
    for _, e in pending:
        add(e)
    for e in note_elem.values():             # a note no block called
        add(e)

    struct_root = DictionaryObject({NameObject('/Type'): NameObject('/StructTreeRoot')})
    sr_ref = writer._add_object(struct_root)
    doc = DictionaryObject({NameObject('/Type'): NameObject('/StructElem'),
                            NameObject('/S'): NameObject('/Document'),
                            NameObject('/P'): sr_ref})
    doc_ref = writer._add_object(doc)
    counts = collections.Counter()

    def materialise(e, parent_ref):
        # COMPACT, AS THE FORMAT ALLOWS. An element names ONE page, /Pg, and
        # its content there by bare MCIDs; a full marked-content reference,
        # <</Type /MCR /Pg ... /MCID ...>>, only for a line on another page
        # (an element continued overleaf). /Type /StructElem is optional and
        # left out. A first cut gave every line a full reference: 9,500 of
        # them, most of the structure tree's 571 KB.
        # Its text first, then the elements within it (a TOCI's line, then
        # the entries indented under it), then a Link's annotation.
        if not (e.mcrs or e.kids or e.objrs or e.type in ('TD', 'TH')):
            raise SystemExit('tags: an empty %s' % e.type)
        counts[e.type] += 1
        d = DictionaryObject({NameObject('/S'): NameObject('/' + e.type),
                              NameObject('/P'): parent_ref})
        if e.alt:
            d[NameObject('/Alt')] = TextStringObject(e.alt)
        if e.ident:
            d[NameObject('/ID')] = ByteStringObject(e.ident.encode('ascii'))
        if e.attrs:
            a = DictionaryObject({NameObject('/O'): NameObject('/Table')})
            for k, v in e.attrs.items():
                a[NameObject(k)] = NameObject(v) if isinstance(v, str) else NumberObject(v)
            d[NameObject('/A')] = a
        e.ref = writer._add_object(d)
        kids = ArrayObject()
        home = None
        if e.mcrs:
            home = collections.Counter(r.idnum for r, _ in e.mcrs).most_common(1)[0][0]
            d[NameObject('/Pg')] = next(r for r, _ in e.mcrs if r.idnum == home)
        for page_ref, mcid in e.mcrs:
            if page_ref.idnum == home:
                kids.append(NumberObject(mcid))
            else:
                kids.append(DictionaryObject({NameObject('/Type'): NameObject('/MCR'),
                                              NameObject('/Pg'): page_ref,
                                              NameObject('/MCID'): NumberObject(mcid)}))
        for k in e.kids:
            materialise(k, e.ref)
            kids.append(k.ref)
        for annot_ref, page_ref in e.objrs:
            kids.append(DictionaryObject({NameObject('/Type'): NameObject('/OBJR'),
                                          NameObject('/Obj'): annot_ref,
                                          NameObject('/Pg'): page_ref}))
        if kids:
            d[NameObject('/K')] = kids[0] if len(kids) == 1 else kids

    doc_kids = ArrayObject()
    for e in order:
        materialise(e, doc_ref)
        doc_kids.append(e.ref)
    doc[NameObject('/K')] = doc_kids

    nums = ArrayObject()
    for j in range(0, len(parent_tree), 2):
        nums.append(parent_tree[j])
        nums.append(writer._add_object(ArrayObject([e.ref for e in parent_tree[j + 1]])))
    # each link annotation, by its /StructParent, to its Link
    key = len(writer.pages)
    for annot, lk in links:
        if lk.ref is None:
            raise SystemExit('tags: a Link outside the structure')
        annot[NameObject('/StructParent')] = NumberObject(key)
        nums.append(NumberObject(key))
        nums.append(lk.ref)
        key += 1
    struct_root[NameObject('/K')] = doc_ref
    struct_root[NameObject('/ParentTree')] = writer._add_object(
        DictionaryObject({NameObject('/Nums'): nums}))
    struct_root[NameObject('/ParentTreeNextKey')] = NumberObject(key)
    cat = writer._root_object
    cat[NameObject('/StructTreeRoot')] = sr_ref
    cat[NameObject('/MarkInfo')] = DictionaryObject(
        {NameObject('/Marked'): BooleanObject(True)})

    tmp = path + '.tmp'
    with open(tmp, 'wb') as fh:
        writer.write(fh)
    os.replace(tmp, path)
    print('tags: %s -- %s; %d lines matched whole, %d run by run, %d artifact '
          'lines; %d tables, %d links, %d soft hyphens; %d bytes'
          % (path, ', '.join('%d %s' % (n, t) for t, n in sorted(counts.items())),
             stats['lines'], stats['lines by run'], stats['artifact lines'],
             stats['tables'], len(links), stats['soft hyphens'],
             os.path.getsize(path)))


if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'gramatiko.pdf')
