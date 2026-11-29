#!/usr/bin/env python3
"""THE FLEURON OF FOLIO 232, TRACED: ornaments/fleuron-232-trace.pdf.

The ornament that closes the text -- a waving stem bearing leaves, berries
and a terminal trefoil, a printer's flower of 1925 -- was the cut-out
ornaments/fleuron-232.png, 209 x 25 px for 17.70 mm (leaf 236). It carried
more grain than ink: 1,074 pixels of alpha between 0 and 0.5 against 956
of ink at 0.5 and over, the paper's grey fog round the flower. The
commissioner asked for it cleaned and vectorized (29 November 2026). This
is a REDRAWING, and it says so: the cut-out stays, and \\VUfleuronImage in
the preamble chooses which one the volume lays.

TRACED, NOT CONSTRUCTED: the flower is drawn, not geometric, and no font
has it. The alpha is enlarged four times (bicubic), cut at half -- the
edge where the ink is half laid, as for the emblem's lettering
(tools/emblem.py) -- and traced by potrace (potracer).

WHAT GOES, AND WHAT STAYS.
- The grain goes by the cut alone: nowhere more than 3 px from the ink
  does its alpha pass 0.13 (99th percentile 0.08).
- The stem's breaks STAY, as 1925 printed them. At the left the stem
  thins under half at x = 19, 22 and 30-31 (alpha 0.35-0.49) and fades at
  x = 23-25 (0.11-0.27): worn type. Cut at half, the stem comes back in
  the pieces the print left it in -- as the emblem's E kept its detached
  arm. Two of them, 4 and 8 px at the cut-out's size, were first taken
  for specks of grain; they are the stem.

Usage: python3 tools/fleuron.py        (writes ornaments/fleuron-232-trace.pdf)
Needs numpy, Pillow and potracer -- to redraw only: the volume's build
reads the PDF it writes.
"""
import os
import sys

import numpy as np
from PIL import Image
import potrace

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from emblem import Pdf, write_pdf, label      # noqa: E402

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(R, 'ornaments', 'fleuron-232.png')
OUT = os.path.join(R, 'ornaments', 'fleuron-232-trace.pdf')
WIDTH_MM = 17.70     # \VUfleuronLargeur: the drawing keeps the cut-out's box
UP = 4


def main():
    a = np.asarray(Image.open(SRC))[:, :, 3].astype(float) / 255
    h, w = a.shape
    ink = a >= 0.5
    near = (a >= 0.3)
    grown = near.copy()
    for dy in range(-3, 4):
        for dx in range(-3, 4):
            grown |= np.roll(np.roll(near, dy, 0), dx, 1)
    _, sizes = label(ink)
    big = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((w * UP, h * UP), Image.BICUBIC), float) / 255
    paths = potrace.Bitmap(~(big >= 0.5)).trace(turdsize=2, alphamax=1.0, opticurve=True, opttolerance=0.2)
    scale = WIDTH_MM / 25.4 * 72 / w
    pdf = Pdf(h, scale)
    pdf.ops.append('0 g')
    n = 0
    for curve in paths:
        sp = curve.start_point
        pdf.move(sp.x / UP, sp.y / UP)
        for seg in curve.segments:
            if seg.is_corner:
                pdf.line(seg.c.x / UP, seg.c.y / UP)
                pdf.line(seg.end_point.x / UP, seg.end_point.y / UP)
            else:
                pdf.curve(seg.c1.x / UP, seg.c1.y / UP, seg.c2.x / UP, seg.c2.y / UP,
                          seg.end_point.x / UP, seg.end_point.y / UP)
        pdf.ops.append('h')
        n += 1
    pdf.fill_evenodd()
    write_pdf(OUT, w * scale, h * scale, '\n'.join(pdf.ops) + '\n')
    grain = a[~grown]
    print('fleuron: %d px of ink at half or more in %d pieces (%s px); %d px of fringe and grain '
          'under half; grain beyond 3 px of the ink at most %.2f; %d outlines traced; %s, %d bytes'
          % (ink.sum(), len(sizes) - 1, ', '.join(str(s) for s in sorted(sizes[1:], reverse=True)),
             ((a > 0.02) & (a < 0.5)).sum(), grain.max(), n, os.path.relpath(OUT, R), os.path.getsize(OUT)))


if __name__ == '__main__':
    main()
