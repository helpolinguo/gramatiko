#!/usr/bin/env python3
"""THE WHITE UNDER THE NOTE RULE, measured on every page that has one.

\\VUnotes sets its rule \\VUsautFilet (1.6 mm) above the first note's top,
which puts that note's baseline 52 px under the rule on every page [no
longer: since 7 December 2026 each page more than 4 px from 1925's has its
own white, \\VUsautFiletPage, set from this tool's run on the Mac -- 122
pages; see the preamble]. 1925
leaves 66 px at folio 130, 70 at folio 35 and 63 at folio 48 (journal,
« Checks 8 to 12 against the scan, 6 December 2026 »). align_notes places
the notes, so our rule comes 2 to 19 px from where 1925 draws it. Three
pages are not enough to set a constant of the volume: this tool measures
them all, on the scan's pages and on the composed page, both on the
BASELINES -- never on the tops of lines, which follow the ascenders.

The rule is taken at the centre of its dark rows, on both pages: on the
scan it is a pale stroke two to four rows thick, and its first row moves
with the threshold.

With --confirm, it measures besides what was set from scan/cache and the
photographed spreads on 6 December 2026 (journal, « Check 11's five
pages »), on the pages this container did not have:
  - folio 131 (leaf 135): the body's pitch, set at 43.20 px = 10.41 pt;
  - folio 183 (leaf 187): from the baseline of « 16 reguli », the centred
    rule, the title, the subtitle and the text, set at 22.7 / 70.0 /
    94.0 / 141.5 px on the spread at a scale of 2.0;
  - folio 176 (leaf 180): « FINO. », 837 px under the top of « dicar »;
  - folios 13, 21, 22, 23 (leaves 17, 25, 26, 27): the pitch of each
    block of notes, line by line, where a \\VUblancAlinea stands or stood.

Needs scan/pages (the Mac), gramatiko.pdf, and OpenCV.

    python3 tools/note_white.py              # every leaf with a note rule
    python3 tools/note_white.py 39 52 134    # these leaves
    python3 tools/note_white.py --confirm    # the pages of 6 December
"""
import os, sys
import numpy as np
import cv2

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import page as PG
import rule
import baselines as LB
import carding
import cache
import checks as C

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PX2MM = 25.4 / 300.0
# The white \VUsautFilet (1.6 mm) lays, rule centre to first note baseline:
# 52.5 px, measured on the composed page;
# [since 7 December 2026 122 pages carry their own, \VUsautFiletPage, and
# the summary said « the journal says 52 on every page » after it stopped
# being true: the Mac's run of that day printed it under a median of 54.5;
# 133 by the end of that day -- ten more set from the photographed spreads,
# where this tool had no scan figure, then seven of those ten and folio 185
# set from the scan once rule.py found their pale rules].
COMPOSED_WHITE = 52.5
RULE_LENGTH = (195, 260)   # rule.py's window: the rule is 201 to 246 px


def _pages():
    """{leaf: (page index, page)} from the transcription."""
    pages = C.read_transcription()
    out = {}
    for i, pg in enumerate(pages, 1):
        try:
            leaf = int(pg['leaf']) if pg['leaf'] else int(pg['folio']) + 4
        except (ValueError, TypeError):
            continue
        out[leaf] = (i, pg)
    return pages, out


def _rule_centre(dark, y, x_from, x_to):
    """Centre of the dark rows of a rule found at row y, over its length."""
    rows = []
    for yy in range(max(0, y - 4), min(dark.shape[0], y + 6)):
        if dark[yy, x_from:x_to].mean() > 0.6:
            rows.append(yy)
    return float(np.mean(rows)) if rows else float(y)


def scan_rule(leaf):
    """(centre of the rule, its first column, its length) on the scan."""
    # at the darkness the rule was found at: 185, or rule.PALE for the
    # eleven rules paler than that (rule.py, « the pale rule »)
    f = rule.find_rule(leaf, how=True)
    if f is None:
        return None
    norm, gm, ang = PG.prepared_img(leaf)
    dark = norm < f[2]
    gm2, span = PG.text_region(gm)
    row = dark[f[0]]
    lo = max(0, span[0] - 15)
    nz = np.nonzero(row[lo:span[0] + 40])[0]
    x_from = lo + int(nz[0]) if nz.size else span[0]
    return _rule_centre(dark, f[0], x_from + 10, x_from + f[1] - 10), x_from, f[1]


def composed_image(i):
    fp = os.path.join(P, 'checks', 'rendu', 'p-%03d.png' % i)
    return cv2.imread(fp, cv2.IMREAD_GRAYSCALE)


def composed_rule(img, lines):
    """The note rule on the composed page: a run of 195 to 260 px from
    the text block's left margin, alone on its row."""
    if img is None or not lines:
        return None
    dark = img < 185
    x0 = min(l['x0'] for l in lines)
    x1 = max(l['x1'] for l in lines)
    H = img.shape[0]
    for y in range(int(0.10 * H), int(0.95 * H)):
        row = dark[y]
        nz = np.nonzero(row[max(0, x0 - 15):x0 + 40])[0]
        if nz.size == 0:
            continue
        s = max(0, x0 - 15) + int(nz[0])
        n = 0
        while s + n < row.size and row[s + n]:
            n += 1
        if not (RULE_LENGTH[0] <= n <= RULE_LENGTH[1]):
            continue
        if row[s + n + 30:x1].sum() > 6:
            continue
        return _rule_centre(dark, y, s + 10, s + n - 10)
    return None


def composed_baselines(img, lines):
    gm2 = (img < 160).astype(np.uint8) * 255
    return LB.bases(gm2, lines)


def white(leaf, comp, index):
    """(white on the scan, white on the composed page), in px, rule centre
    to the baseline of the first line under it; None where not found."""
    sr = scan_rule(leaf)
    s = None
    if sr is not None:
        fl, bs, _ = LB.analysis(leaf, verbose=False)
        under = [k for k, l in enumerate(fl) if l['y0'] > sr[0] + 2]
        if under and bs[under[0]] is not None:
            s = bs[under[0]] - sr[0]
    c = None
    if leaf in index and index[leaf][0] in comp:
        i = index[leaf][0]
        img = composed_image(i)
        cl = comp[i]['lines']
        cr = composed_rule(img, cl)
        if cr is not None:
            under = [l for l in cl if l['y0'] > cr + 2]
            if under:
                b = composed_baselines(img, under[:1])[0]
                if b is not None:
                    c = b - cr
    return s, c, sr


def survey(leaves):
    pages, index = _pages()
    comp = cache.compose(os.path.join(P, 'gramatiko.pdf'), len(pages))
    rows = []
    for leaf in leaves:
        if not os.path.exists(os.path.join(PG.PAGES, 'f%04d.jpg' % leaf)):
            continue
        s, c, sr = white(leaf, comp, index)
        if s is None and c is None:
            continue
        fo = index[leaf][1]['folio'] if leaf in index else ''
        rows.append((leaf, fo, s, c))
        print('leaf %3d folio %4s  scan %6s  composed %6s  composed - scan %6s'
              % (leaf, fo or '-',
                 '%.1f' % s if s is not None else '--',
                 '%.1f' % c if c is not None else '--',
                 '%+.1f' % (c - s) if s is not None and c is not None else '--'))
    sv = np.array([s for _, _, s, _ in rows if s is not None])
    cv = np.array([c for _, _, _, c in rows if c is not None])
    print()
    if sv.size:
        q = np.percentile(sv, [10, 25, 50, 75, 90])
        print('scan, rule centre to first note baseline: %d pages, median '
              '%.1f px (%.2f mm); 10/25/75/90 %%: %.1f / %.1f / %.1f / %.1f; '
              'min %.1f, max %.1f'
              % (sv.size, q[2], q[2] * PX2MM, q[0], q[1], q[3], q[4],
                 sv.min(), sv.max()))
        h, e = np.histogram(sv, bins=np.arange(np.floor(sv.min() / 2) * 2,
                                               sv.max() + 2, 2))
        for n, a in zip(h, e):
            if n:
                print('  %5.0f-%-5.0f %3d %s' % (a, a + 2, n, '#' * n))
    if cv.size:
        print('composed: %d pages, median %.1f px, min %.1f, max %.1f '
              '(\\VUsautFilet lays %.1f; the pages that carry '
              '\\VUsautFiletPage, their own)'
              % (cv.size, np.median(cv), cv.min(), cv.max(), COMPOSED_WHITE))


# --- the confirmations of 6 December 2026 ----------------------------

def _lines_and_bases(leaf, comp, index):
    """Scan: (lines, baselines); composed: (lines, baselines, image)."""
    fl, bs, _ = LB.analysis(leaf, verbose=False)
    i = index[leaf][0]
    img = composed_image(i)
    cl = comp[i]['lines']
    return fl, bs, cl, composed_baselines(img, cl), img


def _centred_rule(img_dark, x_lo, x_hi, y_lo, y_hi):
    """Row centre of a short centred rule between y_lo and y_hi."""
    mid = (x_lo + x_hi) / 2.0
    rows = []
    for y in range(int(y_lo), int(y_hi)):
        xs = np.nonzero(img_dark[y, x_lo:x_hi])[0]
        if xs.size < 40:
            continue
        a, b = xs[0] + x_lo, xs[-1] + x_lo
        if 60 <= b - a <= 140 and abs((a + b) / 2.0 - mid) < 40 \
           and xs.size > 0.8 * (b - a):
            rows.append(y)
    return float(np.mean(rows)) if rows else None


def _print_lines(name, lines, bases, ref):
    print('  %s:' % name)
    for k, (l, b) in enumerate(zip(lines, bases)):
        print('    %2d  top %5d  baseline %7s  x %4d-%4d  %s'
              % (k, l['y0'], '%.1f' % b if b is not None else '--',
                 l['x0'], l['x1'],
                 '(%+.1f from line %d)' % (b - bases[ref], ref)
                 if b is not None and bases[ref] is not None else ''))


def confirm():
    pages, index = _pages()
    comp = cache.compose(os.path.join(P, 'gramatiko.pdf'), len(pages))
    have = lambda leaf: os.path.exists(os.path.join(PG.PAGES, 'f%04d.jpg' % leaf))

    print('=== folio 131 (leaf 135): the body\'s pitch, set at 43.20 px = 10.41 pt')
    if have(135):
        carding.ratio(135)
    else:
        print('  scan/pages/f0135.jpg missing')

    print('\n=== folio 183 (leaf 187): from the baseline of « 16 reguli », '
          'set at 22.7 / 70.0 / 94.0 / 141.5 px x 2.0 = 45.4 / 140.0 / '
          '188.0 / 283.0 on the scan')
    if have(187):
        fl, bs, cl, cb, img = _lines_and_bases(187, comp, index)
        # « 16 reguli » is the last full line before the title, the title
        # the first line narrower than half the measure under it
        for name, lines, bases, dark in (
                ('scan', fl, bs, PG.prepared_img(187)[0] < 185),
                ('composed', cl, cb, img < 185)):
            full = max(l['x1'] - l['x0'] for l in lines)
            body = [k for k, l in enumerate(lines)
                    if l['x1'] - l['x0'] > 0.9 * full]
            # the title: the first line after line 10 narrower than 0.6 of
            # the measure and centred
            x_lo = min(l['x0'] for l in lines); x_hi = max(l['x1'] for l in lines)
            mid = (x_lo + x_hi) / 2.0
            t = next((k for k, l in enumerate(lines) if k > 10 and
                      l['x1'] - l['x0'] < 0.6 * full and
                      abs((l['x0'] + l['x1']) / 2.0 - mid) < 40), None)
            if t is None or t < 1:
                print('  %s: title not found' % name)
                continue
            # Each line of the window printed with its width: the scan's
            # detection may lose the pale subtitle, and a label assumed
            # would then name the text « subtitle ».
            p = t - 1
            r = _centred_rule(dark, x_lo, x_hi, lines[p]['y1'] + 2,
                              lines[t]['y0'] - 2)
            ref = bases[p]
            print('  %s: the centred rule %s px under line %d\'s baseline'
                  % (name, '%.1f' % (r - ref) if r is not None and ref is not None
                     else 'not found', p))
            _print_lines(name, lines[p:t + 4], bases[p:t + 4], 0)
    else:
        print('  scan/pages/f0187.jpg missing')

    print('\n=== folio 176 (leaf 180): « FINO. », from the baseline of '
          '« dicar », the first line of the body')
    if have(180):
        fl, bs, cl, cb, img = _lines_and_bases(180, comp, index)
        _print_lines('scan', fl, bs, 1)
        _print_lines('composed', cl, cb, 1)
    else:
        print('  scan/pages/f0180.jpg missing')

    for leaf, fo, where in ((17, 13, 'before « Yen la motivi », in note (1)'),
                            (25, 21, 'before « Se o sola suficas », in note (1)'),
                            (26, 22, 'before note (1): taken out'),
                            (27, 23, 'before note (2)')):
        print('\n=== folio %d (leaf %d): the notes\' baselines, a '
              '\\VUblancAlinea %s' % (fo, leaf, where))
        if not have(leaf):
            print('  scan/pages/f%04d.jpg missing' % leaf)
            continue
        fl, bs, cl, cb, img = _lines_and_bases(leaf, comp, index)
        sr = scan_rule(leaf)
        cr = composed_rule(img, cl)
        for name, lines, bases, r in (('scan', fl, bs, sr[0] if sr else None),
                                      ('composed', cl, cb, cr)):
            if r is None:
                print('  %s: rule not found' % name)
                continue
            nb = [b for l, b in zip(lines, bases) if l['y0'] > r + 2 and b is not None]
            print('  %-9s rule %.1f, note baselines %s'
                  % (name + ':', r, ' '.join('%.0f' % b for b in nb)))
            print('  %-9s pitches %s'
                  % ('', ' '.join('%.1f' % (b - a) for a, b in zip(nb, nb[1:]))))


if __name__ == '__main__':
    args = sys.argv[1:]
    if '--confirm' in args:
        confirm()
    else:
        leaves = [int(a) for a in args if a.isdigit()] or list(range(1, 241))
        survey(leaves)
