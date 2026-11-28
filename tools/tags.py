#!/usr/bin/env python3
"""THE VOLUME IS TAGGED: PDF/A-2a.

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

THE TABELO (leaves 229-236) is read by html.py only in part -- the reading
page builds its own table of contents: its entries are tagged from the PDF's
lines, one TOCI each, in one TOC.

Marked content never crosses q/Q or BT/ET, and keeps whole the one marked
span already in the file, folio 100's cube root (its /ActualText, « ∛ »).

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
                           NameObject, NumberObject, TextStringObject)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEAF0 = 3                       # page 1 of the PDF is leaf 3
FRONT = range(3, 8)             # cover, half-title, title pages
TABELO = range(229, 237)        # the analytical index, the list of appendices
PORTRAIT_LEAF = 7
TITLE = 'kompletagramatikodetalozadilalinguointernacionaido'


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
    maps = {}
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
                maps[font] = get_encoding(fonts[font].get_object())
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
            t = []
            for e in arr:
                if isinstance(e, (NumberObject, FloatObject)):
                    continue
                for c in bytes(e.original_bytes):
                    ch = chr(c)
                    if ch in cmap:
                        t.append(cmap[ch])
                    elif isinstance(enc, dict) and c in enc:
                        t.append(enc[c])
                    else:
                        t.append(ch)
            text = ''.join(t)
            if actual is not None:          # the span's text, given once
                text = '' if actual[1] else actual[0]
                actual[1] = True
            m = mul(tm, ctm)
            scale = abs(m[3] / tm[3]) if tm[3] else 1.0
            out[i] = {'text': text, 'size': size * scale, 'x': m[4], 'y': m[5], 'bt': bt}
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
    __slots__ = ('type', 'kids', 'mcrs', 'alt', 'ident', 'ref', 'parent')

    def __init__(self, type_, alt=None, ident=None):
        self.type, self.kids, self.mcrs = type_, [], []
        self.alt, self.ident, self.ref, self.parent = alt, ident, None, None


KIND = {'tit': 'H1', 'sub': 'H2', 'p': 'P', 'cen': 'P', 'fer': 'P',
        'rango': 'P', 'tab': 'P', 'avizo': None, 'orn': None, 'fig': None}


def assign(rel, reader):
    """Every text op of the PDF -> an element, or None (an artifact)."""
    by_leaf = collections.defaultdict(list)          # body fragments of a leaf
    for bi, b in enumerate(rel.blocks):
        for leaf, folio, h in b.frags:
            by_leaf[leaf].append((('b', bi), norm(H.plain_text(h))))
    for leaf, key, h in rel.note_frags:
        by_leaf[leaf].append((('n', key), norm(H.plain_text(h))))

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

    toc = Elem('TOC')
    generic = collections.defaultdict(list)          # leaf -> elements of its own
    ops_elem = {}                                     # page index -> {op: elem|None}
    stats = collections.Counter()
    unmatched = []
    for pi, page in enumerate(reader.pages):
        leaf = pi + LEAF0
        ops = ContentStream(page.get_contents(), reader).operations
        runs = decode(page, ops)
        lines = lines_of(runs)
        frs = by_leaf.get(leaf, [])
        text = ''.join(f[1] for f in frs)
        bounds, k = [], 0
        for key, t in frs:
            bounds.append((k, k + len(t), key))
            k += len(t)

        def elem_at(pos):
            for a, b_, key in bounds:
                if a <= pos < b_:
                    if key[0] == 'b':
                        return block_elem.get(key[1])
                    return note_elem.get(key[1])
            return None

        used = [False] * len(text)
        assigned = {}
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
                at = k
                for i in L['ops']:
                    m = norm(runs[i]['text'])
                    if m:
                        assigned[i] = elem_at(at)
                    else:
                        t = runs[i]['text'].strip()
                        forward = t[:1] in OPENING or at == k
                        assigned[i] = elem_at(at if forward else at - 1)
                    at += len(m)
                for j in range(k, k + len(n)):
                    used[j] = True
                pos = k + len(n)
                stats['lines'] += 1
                continue
            # run by run, near where the page has got to
            ok = True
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
                assigned[i] = elem_at(k)
                for j in range(k, k + len(m)):
                    used[j] = True
            if ok:
                prev = None
                for i in L['ops']:
                    if i in assigned:
                        prev = assigned[i]
                    else:
                        assigned[i] = prev
                stats['lines by run'] += 1
                continue
            if leaf in TABELO:
                e = Elem('TOCI')
                toc.kids.append(e)
                e.parent = toc
                for i in L['ops']:
                    assigned[i] = e
                stats['Tabelo entries'] += 1
                continue
            unmatched.append((pi + 1, L['text'][:60]))
            for i in L['ops']:
                assigned[i] = None
        # runs below 1 pt (the hidden credit line) and anything left: artifacts
        for i in runs:
            assigned.setdefault(i, None)
        ops_elem[pi] = (ops, assigned, line_of)
    return block_elem, note_elem, toc, ops_elem, stats, unmatched


# -- the marked content ---------------------------------------------------
PATH_BUILD = {b'm', b'l', b'c', b'v', b'y', b'h', b're'}
PATH_PAINT = {b'S', b's', b'f', b'F', b'f*', b'B', b'B*', b'b', b'b*', b'n'}
CLOSERS = {b'q', b'Q', b'BT', b'ET'}


def mark(writer, page_ref, ops, assigned, line_of, figure, pi):
    """Wrap each element's content in /Tag <</MCID n>> BDC ... EMC and the
    rest in /Artifact BMC ... EMC. Returns the new ops and the MCID list."""
    new, mcids = [], []
    cur = None                  # ('e', elem) or ('a',)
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
                if g is not None and g != cur:
                    close()
                    open_(g)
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
        g = group(i, op)
        if g is None:
            new.append((operands, op))
            continue
        if op in PATH_BUILD and in_path:
            new.append((operands, op))
            continue
        if g != cur:
            close()
            open_(g)
        in_path = op in PATH_BUILD
        if op in PATH_PAINT:
            in_path = False
        new.append((operands, op))
    close()
    return new, mcids


def build(path):
    reader = pypdf.PdfReader(path)
    root = reader.trailer['/Root']
    if '/StructTreeRoot' in root:
        print('tags: %s is already tagged' % path)
        return
    rel = model()
    block_elem, note_elem, toc, ops_elem, stats, unmatched = assign(rel, reader)
    if unmatched:
        for u in unmatched[:20]:
            print('tags: no fragment for page %d: %r' % u)
        raise SystemExit('tags: %d lines found no fragment' % len(unmatched))

    writer = pypdf.PdfWriter(clone_from=reader, keep_initial_header=True)
    figure = Elem('Figure', alt=H.plain_text(H.CAPTION))
    parent_tree = ArrayObject()
    for pi, page in enumerate(writer.pages):
        ops, assigned, line_of = ops_elem[pi]
        fig = figure if pi + LEAF0 == PORTRAIT_LEAF else None
        new, mcids = mark(writer, page.indirect_reference, ops, assigned, line_of, fig, pi)
        cs = ContentStream(None, writer)
        cs.operations = new
        page.replace_contents(cs)
        page.compress_content_streams()
        page[NameObject('/StructParents')] = NumberObject(pi)
        parent_tree.append(NumberObject(pi))
        parent_tree.append(mcids)            # elements, resolved below

    # the reading order: the blocks in order, each followed by the notes it
    # calls; the title, the portrait, the Tabelo where their pages fall
    order, seen = [], set()

    def add(e):
        if e is not None and id(e) not in seen and (e.mcrs or e.kids):
            seen.add(id(e))
            order.append(e)

    first_leaf = {}
    for bi, b in enumerate(rel.blocks):
        if b.frags:
            first_leaf[bi] = b.frags[0][0]
    pending = [(PORTRAIT_LEAF, figure), (min(TABELO), toc)]
    for bi, b in enumerate(rel.blocks):
        while pending and bi in first_leaf and first_leaf[bi] > pending[0][0]:
            add(pending.pop(0)[1])
        add(block_elem.get(bi))
        for key in b.notes_here:
            add(note_elem.get(key))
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

    def materialise(e, parent_ref):
        # COMPACT, AS THE FORMAT ALLOWS. An element names ONE page, /Pg, and
        # its content there by bare MCIDs; a full marked-content reference,
        # <</Type /MCR /Pg ... /MCID ...>>, only for a line on another page
        # (an element continued overleaf). /Type /StructElem is optional and
        # left out. A first cut gave every line a full reference: 9,500 of
        # them, most of the structure tree's 571 KB.
        d = DictionaryObject({NameObject('/S'): NameObject('/' + e.type),
                              NameObject('/P'): parent_ref})
        if e.alt:
            d[NameObject('/Alt')] = TextStringObject(e.alt)
        if e.ident:
            d[NameObject('/ID')] = ByteStringObject(e.ident.encode('ascii'))
        e.ref = writer._add_object(d)
        kids = ArrayObject()
        for k in e.kids:
            materialise(k, e.ref)
            kids.append(k.ref)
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
    struct_root[NameObject('/K')] = doc_ref
    struct_root[NameObject('/ParentTree')] = writer._add_object(
        DictionaryObject({NameObject('/Nums'): nums}))
    struct_root[NameObject('/ParentTreeNextKey')] = NumberObject(len(writer.pages))
    cat = writer._root_object
    cat[NameObject('/StructTreeRoot')] = sr_ref
    cat[NameObject('/MarkInfo')] = DictionaryObject(
        {NameObject('/Marked'): BooleanObject(True)})

    tmp = path + '.tmp'
    with open(tmp, 'wb') as fh:
        writer.write(fh)
    os.replace(tmp, path)
    counts = collections.Counter(e.type for e in order)
    print('tags: %s -- %s; %d lines matched whole, %d run by run, %d Tabelo entries, '
          '%d artifact lines; %d bytes'
          % (path, ', '.join('%d %s' % (n, t) for t, n in sorted(counts.items())),
             stats['lines'], stats['lines by run'], stats['Tabelo entries'],
             stats['artifact lines'], os.path.getsize(path)))


if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'gramatiko.pdf')
