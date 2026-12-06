#!/usr/bin/env python3
"""Matching of the facsimile's lines with the composed lines.

Checks 9 and 10 compared the two pages RANK BY RANK, after verifying that
the number of lines coincided -- and skipped the page otherwise. That was
their gravest defect: line detection is out by one often enough (a pale
folio, a short line, a speck of ink), and the page was then declared not
comparable. The checks therefore returned a green verdict on the very
pages that needed examining: tested by reintroducing a known fault, the
check on paragraph endings did not see it, for want of having compared
the page.

We therefore match the lines by their VERTICAL POSITION. The facsimile
and the composed page having, by construction, the same layout, a line of
the first falls at the same height as the corresponding line of the
second, up to the scanning offset -- the paper does not occupy the same
place in every image of the scan.

Two stages:
  1. estimate the global vertical offset between the two runs;
  2. match by dynamic programming, which allows a supernumerary line on
     either side without derailing all the rest.

[Since 6 December 2026, stage 1 is run from eighteen starts, and stage 2
says which one is right, weighing the lines' widths besides their
heights: see START_SHIFTS and WIDTH_COST. Check 10 no longer calls this
module; check 9 alone does.]

The function returns the list of pairs (facsimile index, composed index)
and the indices left alone, which the caller may report.
"""

# MAX_GAP must stay clearly BELOW the leading (41 px): at 40 px, a line
# could match its neighbour as well as itself, and the matching slipped
# by one rank over a whole page without the total cost suffering. At
# 16 px, such a slip is forbidden. [It is not: it is forbidden LINE BY
# LINE, under a given transformation, and a transformation fitted one
# pitch off moves every line together. Check 9 slipped so on 10 of the
# 147 pages whose lines pair cleanly by rank -- see START_SHIFTS.]
MAX_GAP = 16.0
# The gap must cost more than the worst lawful match, or the algorithm
# prefers to skip lines rather than match them.
GAP_COST = 22.0

# CHECK 9 SET EACH LINE AGAINST THE ONE BELOW IT, on a whole page. At
# folio 130 it paired facsimile line k with composed line k+1 on 28 of its
# 36 pairs -- « sam-centra … (Progreso, » against « III, 2.) », +722 % of
# ink -- where pairing by rank, as check 11 does, puts every line 71 to
# 89 px from its own. Over the 147 pages whose counts agree and whose
# lines all fall within 20 px of their median offset by rank (the folio
# aside), it paired 10 otherwise: folios 37, 119, 130, 132, 188, 205, 219,
# 226, 227, 228.
#
# The fit started from the first and last bands, a = (range of the
# composed) / (range of the facsimile), b aligning the first two. The
# first band is the folio, which stands apart from the body: 136 px at
# folio 130 against 71-89 for every line under it, so the start scale was
# 0.971, a whole pitch over 1700 px, and the iteration, which pairs each
# line with its NEAREST neighbour, held on to the pitch it started in.
#
# Tried and abandoned, measured on those 147 pages (the count paired as by
# rank, against 137 before):
# - starts one pitch apart around that same start, -3 to +3 pitches, the
#   cheapest matching kept: 138, nine of the ten still off;
# - the same from a scale of 1 alone: 117 -- the scan's scale is not 1;
# - from both scales: 145, folio 219 still off, and folio 187, right
#   before, gone wrong;
# - starts taken from the data, below, alone: 146, and folio 29 went
#   wrong. Its 48 lines are so evenly spaced that pairing them TWO lines
#   off, the scale moved 1.7 %, costs 222.9 against 255.4 for the true
#   pairing: four lines left alone (88) are paid back by the smaller
#   residuals of a page that is not quite affine (-7 to +9 px by rank).
#   Heights alone do not tell the lines of a regular page apart.
#
# Hence two changes, each necessary -- the widths with the old start: 138.
# The starts are the median offset of facsimile line j to composed line
# j+k, for k from -4 to 4, at the range scale and at 1: eighteen fits, and
# the matching keeps the one that costs least. 147 of 147.
START_SHIFTS = (0, -1, 1, -2, 2, -3, 3, -4, 4)

# And a pair costs its difference of WIDTH besides its difference of
# height, each width a fraction of its page's widest line. The widths are
# what tells a regular page's lines apart: every paragraph ends on a
# short line, on both pages. Measured on the 5721 pairs of those 147
# pages, the folio aside: the widths differ by 0.5 % of the measure at the
# median, 1.8 % at the 90th percentile, 6.3 % at the 99th; 27 pairs differ
# by more than 30 %, by a mark or a speck the detection took in. At 40, a
# right pair pays 0.2 to 2.5 px, a short line against a full one 12 to 24,
# and the rare right pair at 80 % still pairs (32, against 44 for leaving
# both lines alone). 20 gives 147 of 147 as well; 80 refuses right pairs.
# Over the whole book, the pairs whose widths differ by more than 10 %
# fall from 271 to 133.
WIDTH_COST = 40.0


def _starts(cf, cc):
    """The eighteen starting transformations (a, b): see START_SHIFTS."""
    ar = (max(cc) - min(cc)) / max(max(cf) - min(cf), 1e-6)
    for a0 in (ar, 1.0):
        for k in START_SHIFTS:
            diffs = sorted(cc[j + k] - a0 * cf[j] for j in range(len(cf))
                           if 0 <= j + k < len(cc))
            if diffs:
                yield a0, diffs[len(diffs) // 2]


def _centres(lines):
    return [(a + b) / 2.0 for a, b in lines]


def estimate_transform(cf, cc, start=None):
    """Affine transformation y_composed = a * y_fac + b that best
    superimposes the two runs.

    A simple offset does not suffice: the scanning does not have the same
    scale from one page to another (the width of the double-page images
    runs from 2680 to 2818 px, that is 5 %). On a page of forty lines, a
    scale error of 2 % drifts by more than thirty pixels between top and
    bottom -- enough to match each line with its neighbour, which produces
    a characteristic alternation of false positives.

    We therefore fit scale and offset by least squares on the
    nearest-neighbour pairs, iterated (iterative closest point).
    """
    if len(cf) < 2 or len(cc) < 2:
        return 1.0, (sum(cc) / len(cc)) - (sum(cf) / len(cf)) if cf and cc else 0.0
    a = (max(cc) - min(cc)) / max(max(cf) - min(cf), 1e-6)
    b = min(cc) - a * min(cf)
    if start is not None:
        a, b = start
    for _ in range(8):
        xs, ys = [], []
        for y in cf:
            p = a * y + b
            d = min(cc, key=lambda z: abs(z - p))
            if abs(d - p) < 3 * GAP_COST:
                xs.append(y); ys.append(d)
        if len(xs) < 3:
            break
        n = len(xs)
        mx = sum(xs) / n; my = sum(ys) / n
        num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        denom = sum((x - mx) ** 2 for x in xs)
        if denom <= 0:
            break
        na = num / denom
        if not (0.9 < na < 1.1):        # guard rail: the scale stays near 1
            na = 1.0
        nb = my - na * mx
        if abs(na - a) < 1e-6 and abs(nb - b) < 1e-3:
            a, b = na, nb
            break
        a, b = na, nb
    return a, b


def _dp(cf, cc, a, b, wf=None, wc=None):
    """Monotone matching with gaps of the centres cf, carried by
    y = a * x + b, to the centres cc. Returns (cost, pairs, fac_alone,
    comp_alone)."""
    n, m = len(cf), len(cc)
    # dynamic programming: monotone matching with gaps
    INF = float('inf')
    d = [[INF] * (m + 1) for _ in range(n + 1)]
    ch = [[None] * (m + 1) for _ in range(n + 1)]
    d[0][0] = 0.0
    for i in range(n + 1):
        for j in range(m + 1):
            if d[i][j] == INF:
                continue
            if i < n and j < m:
                e = abs((a * cf[i] + b) - cc[j])
                if e <= MAX_GAP:
                    if wf is not None:
                        e += WIDTH_COST * abs(wf[i] - wc[j])
                    v = d[i][j] + e
                    if v < d[i + 1][j + 1]:
                        d[i + 1][j + 1] = v
                        ch[i + 1][j + 1] = ('=', i, j)
            if i < n:
                v = d[i][j] + GAP_COST
                if v < d[i + 1][j]:
                    d[i + 1][j] = v
                    ch[i + 1][j] = ('f', i, j)
            if j < m:
                v = d[i][j] + GAP_COST
                if v < d[i][j + 1]:
                    d[i][j + 1] = v
                    ch[i][j + 1] = ('c', i, j)
    pairs_of, sf, sc = [], [], []
    i, j = n, m
    while i or j:
        mv = ch[i][j]
        if mv is None:
            break
        k, pi, pj = mv
        if k == '=':
            pairs_of.append((pi, pj))
        elif k == 'f':
            sf.append(pi)
        else:
            sc.append(pj)
        i, j = pi, pj
    pairs_of.reverse(); sf.reverse(); sc.reverse()
    return d[n][m], pairs_of, sf, sc


def matched(fac_lines, lines_comp, fac_widths=None, comp_widths=None):
    """lines_*: runs of pairs (y0, y1); *_widths: the lines' widths, in
    the same order (x1 - x0), without which the matching weighs heights
    alone. Returns (pairs, fac_alone, comp_alone). Of two starts that
    cost the same, the first wins: the range scale, offset by rank."""
    cf = _centres(fac_lines)
    cc = _centres(lines_comp)
    wf = wc = None
    if fac_widths and comp_widths:
        wf = [w / max(max(fac_widths), 1) for w in fac_widths]
        wc = [w / max(max(comp_widths), 1) for w in comp_widths]
    if not cf or not cc:
        return [], list(range(len(cf))), list(range(len(cc)))
    best = None
    for st in _starts(cf, cc):
        a, b = estimate_transform(cf, cc, st)
        found = _dp(cf, cc, a, b, wf, wc)
        if best is None or found[0] < best[0] - 1e-9:
            best = found
    return best[1:]


if __name__ == '__main__':
    a = [(100, 130), (140, 170), (180, 210), (260, 290)]
    b = [(105, 135), (145, 175), (185, 215), (222, 228), (265, 295)]
    c, sf, sc = matched(a, b)
    print('couples :', c)
    print('facsimile only:', sf, ' composed only:', sc)
