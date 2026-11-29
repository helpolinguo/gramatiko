#!/usr/bin/env python3
"""THE COVER'S EMBLEM, REDRAWN: ornaments/vignette-3-trace.pdf.

The cover (leaf 3) carries the Ido emblem: a white six-pointed star on a
black disk, « IDO » in the star, the legend « LINGUO INTERNACIONA » / « DI
LA DELEGITARO » round it, a ring outside. ornaments/vignette-3.png is the
emblem CUT FROM THE SCAN, 256 x 251 px for 22.38 mm: its black disk is
spotted with the grain of the green cover paper, and its edges are the
scan's pixels. The commissioner asked for it cleaned and vectorized
(29 November 2026). This is a REDRAWING, and it says so: the cut-out stays
in ornaments/, and \\VUvignette in the preamble chooses which one the
cover lays.

WHAT IS CONSTRUCTED, AND WHAT IS TRACED.
- The ring, the disk and the star are GEOMETRY, and are drawn as such,
  measured on the cut-out: each circle fitted by least squares on the
  edge points of 720 rays (sub-pixel, the 0.5 crossing of the alpha); the
  star's twelve edges fitted as straight lines (the middle 60 % of each,
  2,880 rays) and intersected, which gives its vertices where the ink
  spread blunts them. All share one centre.
- THE STAR IS NOT A REGULAR HEXAGRAM, and it is not drawn as one. Its
  side points stand at +-27.2 degrees from the horizontal, not 30; its
  inner corners at 0.48 of its points' radius, not 0.577; its top and
  bottom points 2 % shorter than the four others. The scan is not to
  blame: the circles fit to 0.3-0.6 px. What the measurements do show is
  symmetry about the two axes, to a pixel: the star is drawn with it --
  each vertex the mean of its four (or two) mirror images.
- THE LETTERING IS TRACED, not set in a font: 1925's letters, a
  condensed grotesque cut for this block, are kept as they are. The alpha
  is enlarged four times (bicubic) and cut at half; specks of paper grain
  are dropped; potrace (potracer, the pure-Python port) turns the
  outlines into curves.
- WHAT IS GRAIN. A first cut dropped every black component under 12 px:
  it took the middle arm of INTERNACIONA's first E, printed detached (9
  px, 3.0 px from its stem), and the top of the N after it (4 px, 3.6 px
  away), and the E read as a C. Now: a component of LETTER px is a
  letter; a smaller one of PART px or more, within NEAR px of a letter, is
  a piece of it; anything else -- 34 specks of 1 to 6 px, in the star's
  points and along the ring, all 3.2 px or more from any letter -- is
  grain.

NOT A REGULAR HEXAGRAM: one centred and sized on the measured points
would put its side points 2.8 degrees off 1925's -- 4.3 px at the tip,
0.4 mm -- and its inner corners 8.6 px further out (0.577 of the radius
against 0.48): another star.

Usage: python3 tools/emblem.py          (writes ornaments/vignette-3-trace.pdf)
Needs numpy, Pillow and potracer -- to redraw only: the volume's build
reads the PDF it writes.
"""
import os
import zlib

import numpy as np
from PIL import Image
import potrace

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(R, 'ornaments', 'vignette-3.png')
OUT = os.path.join(R, 'ornaments', 'vignette-3-trace.pdf')
UP = 4            # enlargement before tracing
LETTER = 30       # px, at the cut-out's size: a component this large is a letter
PART = 4          # px: a smaller one, of PART px or more, within NEAR px of a
NEAR = 4.0        # letter, is a piece of it -- an E's middle arm, a N's stem


def load():
    return np.asarray(Image.open(SRC))[:, :, 3].astype(float) / 255


def bilinear(a, x, y):
    x0, y0 = int(np.floor(x)), int(np.floor(y))
    fx, fy = x - x0, y - y0
    return (a[y0, x0] * (1 - fx) * (1 - fy) + a[y0, x0 + 1] * fx * (1 - fy)
            + a[y0 + 1, x0] * (1 - fx) * fy + a[y0 + 1, x0 + 1] * fx * fy)


def crossing(a, c, t, r0, r1, outward):
    """Where the alpha crosses 0.5 along the ray at angle t, between r0 and
    r1: ink to paper going out (outward) or paper to ink."""
    rs = np.arange(r0, r1, 0.05)
    x, y = c[0] + rs * np.cos(t), c[1] + rs * np.sin(t)
    h, w = a.shape
    if x.min() < 1 or y.min() < 1 or x.max() >= w - 2 or y.max() >= h - 2:
        return None
    v = np.array([bilinear(a, xv, yv) for xv, yv in zip(x, y)])
    hit = (v[:-1] >= 0.5) & (v[1:] < 0.5) if outward else (v[:-1] < 0.5) & (v[1:] >= 0.5)
    k = np.where(hit)[0]
    if not len(k):
        return None
    k = k[-1] if outward else k[0]
    f = (0.5 - v[k]) / (v[k + 1] - v[k])
    return rs[k] + f * 0.05


def fit_circle(p):
    """Least squares (Kasa), refitted twice without the outliers."""
    for _ in range(3):
        A = np.c_[2 * p[:, 0], 2 * p[:, 1], np.ones(len(p))]
        sol = np.linalg.lstsq(A, (p ** 2).sum(1), rcond=None)[0]
        r = np.sqrt(sol[2] + sol[0] ** 2 + sol[1] ** 2)
        res = np.hypot(p[:, 0] - sol[0], p[:, 1] - sol[1]) - r
        keep = np.abs(res) < max(2.5 * res.std(), 0.5)
        if keep.all():
            break
        p = p[keep]
    return np.array(sol[:2]), r, float(np.sqrt((res ** 2).mean()))


def circle_edges(a, c, r0, r1, outward, n=720):
    pts = []
    for t in np.linspace(0, 2 * np.pi, n, endpoint=False):
        r = crossing(a, c, t, r0, r1, outward)
        if r is not None:
            pts.append((c[0] + r * np.cos(t), c[1] + r * np.sin(t)))
    return np.array(pts)


def star_vertices(a, c):
    """The twelve vertices, by the twelve edges fitted as lines.
    Rays from r = 38 px, outside « IDO »; the first paper-to-ink crossing
    that stays ink is the star's edge."""
    pts = []
    for t in np.linspace(-np.pi, np.pi, 2880, endpoint=False):
        rs = np.arange(38, 92, 0.05)
        x, y = c[0] + rs * np.cos(t), c[1] + rs * np.sin(t)
        v = np.array([bilinear(a, xv, yv) for xv, yv in zip(x, y)])
        for k in range(len(v) - 60):
            if v[k] < 0.5 <= v[k + 1] and (v[k + 1:k + 60] >= 0.5).mean() > 0.9:
                r = rs[k] + (0.5 - v[k]) / (v[k + 1] - v[k]) * 0.05
                pts.append((t, r))
                break
    t, r = np.array(pts).T
    xy = np.c_[c[0] + r * np.cos(t), c[1] + r * np.sin(t)]
    # the vertices' angles, roughly: the six maxima of r and the minima between
    ang = lambda d: (d + np.pi) % (2 * np.pi) - np.pi
    tips = []
    for target in np.radians([-150, -90, -30, 30, 90, 150]):
        sel = np.abs(ang(t - target)) < np.radians(20)
        tips.append(t[sel][np.argmax(r[sel])])
    marks = []
    for i in range(6):
        a0, a1 = tips[i], tips[(i + 1) % 6]
        span = (a1 - a0) % (2 * np.pi)
        sel = ((t - a0) % (2 * np.pi)) <= span
        marks += [a0, t[sel][np.argmin(r[sel])]]
    lines = []
    for i in range(12):
        a0, a1 = marks[i], marks[(i + 1) % 12]
        span = (a1 - a0) % (2 * np.pi)
        u = ((t - a0) % (2 * np.pi)) / span
        p = xy[(u >= 0.2) & (u <= 0.8)]
        m = p.mean(0)
        d = np.linalg.svd(p - m)[2][0]
        lines.append((m, d))
    out = []
    for i in range(12):
        (p1, d1), (p2, d2) = lines[i - 1], lines[i]
        s = np.linalg.solve(np.c_[d1, -d2], p2 - p1)
        out.append(p1 + s[0] * d1)
    return np.array(out)        # tip, corner, tip, ... from the upper-left tip


def symmetric_star(v, c):
    """The vertices made symmetric about the vertical and horizontal axes
    through c: each the mean of its mirror images."""
    d = v - c
    q = np.abs(d)
    kinds = ['tip', 'corner'] * 6
    # classes: side tips, top/bottom tips, horizontal corners, diagonal corners
    side = [i for i in range(12) if kinds[i] == 'tip' and q[i, 0] > q[i, 1]]
    axis = [i for i in range(12) if kinds[i] == 'tip' and q[i, 0] <= q[i, 1]]
    hcor = [i for i in range(12) if kinds[i] == 'corner' and q[i, 1] < 0.2 * q[i, 0]]
    dcor = [i for i in range(12) if kinds[i] == 'corner' and i not in hcor]
    assert (len(side), len(axis), len(hcor), len(dcor)) == (4, 2, 2, 4)
    ref = {}
    for cls in (side, dcor):
        ref[tuple(cls)] = q[cls].mean(0)
    ref[tuple(axis)] = np.array([0.0, q[axis, 1].mean()])
    ref[tuple(hcor)] = np.array([q[hcor, 0].mean(), 0.0])
    out = np.zeros_like(d)
    for cls, m in ref.items():
        for i in cls:
            out[i] = m * np.sign(np.where(d[i] == 0, 1, d[i]))
    return c + out, ref


def label(mask):
    """Connected components (4-connected) of a small boolean image."""
    lab = np.zeros(mask.shape, int)
    n = 0
    sizes = [0]
    h, w = mask.shape
    for y0, x0 in zip(*np.nonzero(mask)):
        if lab[y0, x0]:
            continue
        n += 1
        stack = [(y0, x0)]
        lab[y0, x0] = n
        s = 0
        while stack:
            y, x = stack.pop()
            s += 1
            for yy, xx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= yy < h and 0 <= xx < w and mask[yy, xx] and not lab[yy, xx]:
                    lab[yy, xx] = n
                    stack.append((yy, xx))
        sizes.append(s)
    return lab, np.array(sizes)


def inside_polygon(px, py, poly):
    """Even-odd test of points (arrays) against a polygon."""
    inside = np.zeros(px.shape, bool)
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        cond = ((y1 > py) != (y2 > py)) & (px < (x2 - x1) * (py - y1) / (y2 - y1 + 1e-12) + x1)
        inside ^= cond
    return inside


def lettering(a, c, r_disk, r_ring_in, star):
    """The legend (in the annulus between disk and ring) and « IDO » (inside
    the star), cleared of grain, enlarged, ready to trace."""
    h, w = a.shape
    yy, xx = np.mgrid[0:h, 0:w]
    rr = np.hypot(xx - c[0], yy - c[1])
    # the star shrunk by 2 px towards the centre: its own edge is not lettering
    shrunk = c + (star - c) * (1 - 2.0 / np.hypot(*(star - c).T))[:, None]
    zone = ((rr > r_disk + 1.0) & (rr < r_ring_in - 1.0)) | inside_polygon(xx + 0.5, yy + 0.5, shrunk)
    ink = (a >= 0.5) & zone
    lab, sizes = label(ink)
    letters = (sizes >= LETTER)[lab] & (lab > 0)
    near = letters.copy()                      # the letters grown by NEAR px
    k = int(np.ceil(NEAR))
    for dy in range(-k, k + 1):
        for dx in range(-k, k + 1):
            if dx * dx + dy * dy <= NEAR * NEAR:
                near |= np.roll(np.roll(letters, dy, 0), dx, 1)
    keep = sizes >= LETTER
    for i in np.nonzero((sizes >= PART) & (sizes < LETTER))[0]:
        if i and near[lab == i].any():
            keep[i] = True
    keep[0] = False
    clean = keep[lab] & zone
    # enlarge the ALPHA, not the cut mask, so that the curves follow the
    # 1925 edge between pixels; then keep only what the cleaned mask holds
    big = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((w * UP, h * UP), Image.BICUBIC), float) / 255
    keepbig = np.asarray(Image.fromarray(clean.astype(np.uint8) * 255).resize((w * UP, h * UP), Image.NEAREST)) > 0
    # grow the kept area by one enlarged pixel so that a letter's edge is not cut
    grown = keepbig.copy()
    grown[1:, :] |= keepbig[:-1, :]
    grown[:-1, :] |= keepbig[1:, :]
    grown[:, 1:] |= keepbig[:, :-1]
    grown[:, :-1] |= keepbig[:, 1:]
    return (big >= 0.5) & grown, int(len(sizes) - 1 - keep.sum()), int(keep.sum())


class Pdf:
    """Path operators in PDF space: x right, y up, in points."""

    def __init__(self, h_px, scale):
        self.h, self.s, self.ops = h_px, scale, []

    def pt(self, x, y):
        return '%.3f %.3f' % (x * self.s, (self.h - y) * self.s)

    def move(self, x, y):
        self.ops.append(self.pt(x, y) + ' m')

    def line(self, x, y):
        self.ops.append(self.pt(x, y) + ' l')

    def curve(self, x1, y1, x2, y2, x3, y3):
        self.ops.append('%s %s %s c' % (self.pt(x1, y1), self.pt(x2, y2), self.pt(x3, y3)))

    def circle(self, c, r):
        k = 0.5522847498 * r
        x, y = c
        self.move(x + r, y)
        self.curve(x + r, y + k, x + k, y + r, x, y + r)
        self.curve(x - k, y + r, x - r, y + k, x - r, y)
        self.curve(x - r, y - k, x - k, y - r, x, y - r)
        self.curve(x + k, y - r, x + r, y - k, x + r, y)
        self.ops.append('h')

    def polygon(self, pts):
        self.move(*pts[0])
        for p in pts[1:]:
            self.line(*p)
        self.ops.append('h')

    def fill_evenodd(self):
        self.ops.append('f*')


def write_pdf(path, w_pt, h_pt, content):
    """A one-page PDF, its page the emblem's box: paths only, DeviceGray,
    no font, no transparency, no metadata to contradict the volume's."""
    data = zlib.compress(content.encode('ascii'), 9)
    objs = [
        '<< /Type /Catalog /Pages 2 0 R >>',
        '<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
        '<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %.3f %.3f] /Contents 4 0 R /Resources << >> >>' % (w_pt, h_pt),
    ]
    out = bytearray(b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n')
    offs = []
    for i, o in enumerate(objs, 1):
        offs.append(len(out))
        out += b'%d 0 obj\n%s\nendobj\n' % (i, o.encode('ascii'))
    offs.append(len(out))
    out += b'4 0 obj\n<< /Length %d /Filter /FlateDecode >>\nstream\n' % len(data) + data + b'\nendstream\nendobj\n'
    x = len(out)
    out += b'xref\n0 5\n0000000000 65535 f \n' + b''.join(b'%010d 00000 n \n' % o for o in offs)
    out += b'trailer\n<< /Size 5 /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n' % x
    with open(path, 'wb') as fh:
        fh.write(out)


def main():
    a = load()
    h, w = a.shape
    # the centre: the disk's edge, then the star's vertices, about it
    c0 = np.array([w / 2, h / 2])
    p = circle_edges(a, c0, 84, 97, True)
    c_disk, r_disk, rms_disk = fit_circle(p)
    star_raw = star_vertices(a, c_disk)
    c = (c_disk + star_raw.mean(0)) / 2
    p_in = circle_edges(a, c, 114.5, 121, False)
    p_out = circle_edges(a, c, 114.5, 124, True)
    c_in, r_in, rms_in = fit_circle(p_in)
    c_out, r_out, rms_out = fit_circle(p_out)
    # one centre: the radii again, about it
    r_disk = float(np.median(np.hypot(*(p - c).T)))
    r_in = float(np.median(np.hypot(*(p_in - c).T)))
    r_out = float(np.median(np.hypot(*(p_out - c).T)))
    star, ref = symmetric_star(star_raw, c)
    print('emblem: centre (%.2f, %.2f) px; disk r %.2f (rms %.2f); ring %.2f-%.2f (rms %.2f, %.2f);'
          ' centres apart by %.2f px at most'
          % (c[0], c[1], r_disk, rms_disk, r_in, r_out, rms_in, rms_out,
             max(np.hypot(*(q - c)) for q in (c_disk, c_in, c_out, star_raw.mean(0)))))
    for k, m in ref.items():
        print('emblem: star vertices %s at (+-%.2f, +-%.2f) px, r %.2f, %.1f deg; raw spread %.2f px'
              % (k, m[0], m[1], np.hypot(*m), np.degrees(np.arctan2(m[1], m[0])),
                 max(np.hypot(*(np.abs(star_raw[i] - c) - m)) for i in k)))
    mask, specks, kept = lettering(a, c, r_disk, r_in, star)
    paths = potrace.Bitmap(~mask).trace(turdsize=PART * UP * UP // 2, alphamax=1.0, opticurve=True, opttolerance=0.2)
    scale = 22.38 / 25.4 * 72 / w            # pt per px of the cut-out: \VUimageA's width
    pdf = Pdf(h, scale)
    pdf.ops.append('0 g')
    pdf.circle(c, r_out)                     # the ring
    pdf.circle(c, r_in)
    pdf.fill_evenodd()
    pdf.circle(c, r_disk)                    # the disk, the star open in it
    pdf.polygon(star)
    pdf.fill_evenodd()
    n = 0
    for curve in paths:                      # the lettering, in the cut-out's px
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
    print('emblem: %d specks of grain dropped, %d components of lettering, %d outlines traced; %s, %d bytes'
          % (specks, kept, n, os.path.relpath(OUT, R), os.path.getsize(OUT)))


if __name__ == '__main__':
    main()
