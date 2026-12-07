#!/usr/bin/env python3
"""Why the line detector leaves out the ink that opens a page's first line.

    python3 tools/opening_ink.py [LEAF ...] [--pages DIR]

FOLIO 136'S « = » IS DARK, AND THE LINE DETECTOR DROPS IT. On the scan
check 10 read its two bars again at norm < 185, 39 x 4 and 38 x 4 px,
darkest 0, on the commissioner's Mac on 7 December 2026 (journal,
« Check 10 reads the ink the mask leaves out »). At that darkness they
pass every test of the mask, 3 to 70 px high, 2 to 90 wide, 8 to 3000 in
area, less than twelve times as wide as high (39 / 4 = 9.75). [After the
deskew only: before it, at 185, one is 39 x 3 px, 13 times as wide as
high. And at Otsu's level the mask drops both, 38 x 3 and 37 x 3 px --
this script's first run on the scan, the same night: see the journal,
« The mask drops the « = » for its length ».] The mask thresholds at
Otsu's level instead, one per leaf, and before the leaf is deskewed; and
the lines are read on what page.text_region keeps of the mask, which cuts
at the column's edge. This
prints the mask's pixels in the gap and what text_region keeps of them --
which of the two drops the ink -- then Otsu's level and each component in
the gap at it, as the mask sees it, with the test it fails.

The gap is check 10's: from 12 px left of the text column (the leftmost
line of the leaf's cache, the folio aside) to the first line's detected
edge, on the rows of that line. A component is placed in it by its centre,
carried through the deskew; components under 8 px wide are not given, as
check 10's _opening_ink leaves them out. The same components at norm < 185
follow, for comparison. Default leaf: 140, folio 136. --pages reads another
directory of leaves than scan/pages (the photographed stand-ins).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import cv2
import page as PG
import cache


def mask_test(w, h, area):
    """page.glyph_mask's test, and the first part it fails."""
    if not 3 <= h <= 70:
        return 'drops it, %d px high' % h
    if not 2 <= w <= 90:
        return 'drops it, %d px wide' % w
    if not 8 <= area <= 3000:
        return 'drops it, area %d' % area
    if not w / max(h, 1) < 12:
        return 'drops it, %.2f times as wide as high' % (w / max(h, 1))
    return 'keeps it'


def leaf_report(leaf):
    path = os.path.join(PG.PAGES, 'f%04d.jpg' % leaf)
    g = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    if g is None:
        print('leaf %d: no image at %s' % (leaf, path))
        return
    n0 = PG.normalise_img(g)
    t, bw = cv2.threshold(n0, 0, 255, cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU)
    _, gm, ba = PG.deskew(n0, PG.glyph_mask(n0))
    gm2, span = PG.text_region(gm)
    H, W = n0.shape
    M = cv2.getRotationMatrix2D((W / 2, H / 2), ba, 1.0)
    L = cache.leaf(leaf)['lines']
    # check 10's first line: the folio, a short line, set aside
    dec = 1 if (L[0]['x1'] - L[0]['x0']
                < 0.25 * max(l['x1'] - l['x0'] for l in L)) else 0
    cx = min(l['x0'] for l in L[dec:])
    ln = L[dec]
    a, b, y0, y1 = cx - 12, ln['x0'], ln['y0'], ln['y1']
    print('leaf %d: Otsu threshold %d, deskew %.2f deg; first line y %d-%d, '
          'detected edge %+d px; in the gap, glyph mask %d px, kept by '
          'text_region %d px (its column\'s left edge %+d px)'
          % (leaf, t, ba, y0, y1, ln['x0'] - cx,
             int((gm[y0:y1 + 1, a:b] > 0).sum()),
             int((gm2[y0:y1 + 1, a:b] > 0).sum()),
             span[0] - cx if span else 0))
    for name, img in (('Otsu', bw), ('185', ((n0 < 185) * 255).astype(np.uint8))):
        n, lab, st, cen = cv2.connectedComponentsWithStats(img, connectivity=8)
        found = 0
        for i in range(1, n):
            x, y, w, h, area = (int(v) for v in st[i])
            u, v = M @ np.array([cen[i][0], cen[i][1], 1.0])
            if w < 8 or not (a <= u < b and y0 <= v <= y1):
                continue
            found += 1
            print('  at %-4s %+4d px: %2d x %d px, area %4d, darkest %3d: the mask %s'
                  % (name, int(round(u - w / 2)) - cx, w, h, area,
                     int(n0[lab == i].min()), mask_test(w, h, area)))
        if not found:
            print('  at %-4s nothing 8 px wide in the gap' % name)


def main(argv):
    if '--pages' in argv:
        i = argv.index('--pages')
        PG.PAGES = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    for leaf in [int(x) for x in argv] or [140]:
        leaf_report(leaf)


if __name__ == '__main__':
    main(sys.argv[1:])
