#!/usr/bin/env python3
"""THE COVER'S EMBLEM, REDRAWN: ornaments/vignette-3-roboto.pdf and -trace.pdf.

The cover (leaf 3) carries the Ido emblem: a white six-pointed star on a
black disk, « IDO » in the star, the legend « LINGUO INTERNACIONA » / « DI
LA DELEGITARO » round it, a ring outside. ornaments/vignette-3.png is the
emblem CUT FROM THE SCAN, 256 x 251 px for 22.38 mm: its black disk is
spotted with the grain of the green cover paper, and its edges are the
scan's pixels. The commissioner asked for it cleaned and vectorized
(29 November 2026). This is a REDRAWING, and it says so: the cut-out stays
in ornaments/, and \\VUvignette in the preamble chooses which one the
cover lays. Two redrawings, the same geometry, two letterings:
- vignette-3-roboto.pdf, THE ONE THE COVER LAYS: the lettering SET in
  Roboto, the commissioner's choice (29 November 2026) between the trace,
  Helvetica (Nimbus Sans) and Roboto, each set on 1925's measurements;
- vignette-3-trace.pdf: 1925's own letters, traced.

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
- THE LETTERING SET IN ROBOTO. 1925's letters measured one by one
  (letter_table): the legend a regular-width bold grotesque -- an N 0.85
  of its cap height wide, stems 0.19-0.22 of it -- and « IDO » a condensed
  one -- D 0.65, O 0.68, stem 0.18. Roboto Bold (N 0.81, stem 0.205) for
  the legend, Roboto Condensed Bold (D 0.65, O 0.72, stem 0.20) for
  « IDO », AT THEIR OWN WIDTHS: each arc at 1925's cap height and on its
  baseline, letter-spaced evenly from 1925's first letter's start to its
  last letter's end; « IDO » at 1925's cap height, centred on 1925's. The
  face is not embedded: its letters are drawn as outlines (fontTools), and
  the PDF carries no font. Roboto: Apache License 2.0, TeX Live's roboto.
  Two first cuts, given up: each letter put where 1925's stands brought
  1925's hand spacing with it (« DELE GIT ARO »); and condensed faces
  stretched to 1925's widths, up to x1.6, came out heavy -- the legend's
  letters are not condensed at all.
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

Usage: python3 tools/emblem.py          (writes both)
Needs numpy, Pillow, potracer, fontTools, and Roboto from TeX Live -- to
redraw only: the volume's build reads the PDFs it writes.
"""
import os
import zlib

import numpy as np
from PIL import Image
import potrace

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(R, 'ornaments', 'vignette-3.png')
OUT = os.path.join(R, 'ornaments', 'vignette-3-trace.pdf')
OUT_SET = os.path.join(R, 'ornaments', 'vignette-3-roboto.pdf')
ROBOTO, ROBOTO_CONDENSED = 'Roboto-Bold.otf', 'RobotoCondensed-Bold.otf'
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


def clean_letters(a, c, r_disk, r_ring_in, star):
    """The legend (in the annulus between disk and ring) and « IDO » (inside
    the star), cleared of grain, at the cut-out's size. Returns the cleaned
    mask, the mask of the star's inside, the specks dropped, the components
    kept."""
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
    instar = inside_polygon(xx + 0.5, yy + 0.5, shrunk)
    return clean, instar, int(len(sizes) - 1 - keep.sum()), int(keep.sum())


def trace_mask(a, clean):
    """The lettering enlarged UP times, ready to trace."""
    h, w = a.shape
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
    return (big >= 0.5) & grown


LEGEND = {'top': 'LINGUO INTERNACIONA', 'bottom': 'DI LA DELEGITARO'}


def letter_table(a, c, clean, instar):
    """1925's letters, one by one: for the legend, each letter's angle (its
    ink's circular mean), the radii of its foot and its head, its width
    along the circle; for « IDO », each letter's box. A piece of a letter
    (under LETTER px) joins the nearest letter; a letter printed in two --
    the G of LINGUO, its lower half apart -- is one when a part spans under
    60 % of the letters' height."""
    lab, sizes = label(clean)
    big = [k for k in range(1, len(sizes)) if sizes[k] >= LETTER]
    where = {k: np.array(np.nonzero(lab == k)).T for k in big}
    for k in range(1, len(sizes)):
        if sizes[k] < LETTER:
            pts = np.array(np.nonzero(lab == k)).T
            near = min(big, key=lambda b: np.min(np.hypot(*(where[b][:, None, :] - pts[None, :, :]).T)))
            lab[lab == k] = near

    def props(m):
        ys, xs = np.nonzero(m)
        wts = a[ys, xs]
        th = np.arctan2(ys + .5 - c[1], xs + .5 - c[0])
        r = np.hypot(xs + .5 - c[0], ys + .5 - c[1])
        tc = np.arctan2((np.sin(th) * wts).sum(), (np.cos(th) * wts).sum())
        dth = (th - tc + np.pi) % (2 * np.pi) - np.pi
        return dict(theta=float(tc), rmin=float(np.percentile(r, 2)), rmax=float(np.percentile(r, 98)),
                    width=float((dth.max() - dth.min()) * r.mean() + 1),
                    x0=int(xs.min()), x1=int(xs.max()), y0=int(ys.min()), y1=int(ys.max()),
                    star=bool(instar[int(ys.mean()), int(xs.mean())]))

    out = {k: props(lab == k) for k in big}
    legend = [k for k in out if not out[k]['star']]
    height = np.median([out[k]['rmax'] - out[k]['rmin'] for k in legend])
    for k in [k for k in legend if out[k]['rmax'] - out[k]['rmin'] < 0.6 * height]:
        near = min((q for q in legend if q != k and q in out),
                   key=lambda q: abs((out[q]['theta'] - out[k]['theta'] + np.pi) % (2 * np.pi) - np.pi))
        lab[lab == k] = near
        out[near] = props(lab == near)
        del out[k]
    letters = list(out.values())
    top = sorted((o for o in letters if not o['star'] and (o['theta'] < 0 or o['theta'] > 3)), key=lambda o: o['theta'] % (2 * np.pi))
    bottom = sorted((o for o in letters if not o['star'] and 0 <= o['theta'] <= 3), key=lambda o: -o['theta'])
    star = sorted((o for o in letters if o['star']), key=lambda o: o['x0'])
    for group, text in ((top, LEGEND['top']), (bottom, LEGEND['bottom']), (star, 'IDO')):
        letters_only = text.replace(' ', '')
        assert len(group) == len(letters_only), (text, len(group))
        for o, ch in zip(group, letters_only):
            o['ch'] = ch
    return {'top': top, 'bottom': bottom, 'star': star}


class Face:
    """A font's outlines, through fontTools: the face is never embedded,
    only its letters' outlines are drawn."""

    def __init__(self, name):
        import subprocess
        from fontTools.ttLib import TTFont
        path = subprocess.run(['kpsewhich', name], capture_output=True, text=True).stdout.strip()
        if not path:
            raise SystemExit('emblem: %s not found (TeX Live\'s roboto package)' % name)
        f = TTFont(path)
        self.gs, self.cmap = f.getGlyphSet(), f.getBestCmap()
        self.cap = self.bounds('H')[3]

    def glyph(self, ch):
        return self.gs[self.cmap[ord(ch)]]

    def bounds(self, ch):
        from fontTools.pens.boundsPen import BoundsPen
        p = BoundsPen(self.gs)
        self.glyph(ch).draw(p)
        return p.bounds

    def advance(self, ch):
        return self.glyph(ch).width

    def draw(self, ch, pdf, f):
        from fontTools.pens.basePen import BasePen

        class Pen(BasePen):
            def _moveTo(self, p): pdf.move(*f(p))
            def _lineTo(self, p): pdf.line(*f(p))
            def _curveToOne(self, p1, p2, p3): pdf.curve(*f(p1), *f(p2), *f(p3))
            def _qCurveToOne(self, p1, p2):
                p0 = self._getCurrentPoint()
                q1 = (p0[0] + 2 / 3 * (p1[0] - p0[0]), p0[1] + 2 / 3 * (p1[1] - p0[1]))
                q2 = (p2[0] + 2 / 3 * (p1[0] - p2[0]), p2[1] + 2 / 3 * (p1[1] - p2[1]))
                pdf.curve(*f(q1), *f(q2), *f(p2))
            def _closePath(self): pdf.ops.append('h')
            def _endPath(self): pdf.ops.append('h')
        self.glyph(ch).draw(Pen(self.gs))


def set_legend(face, pdf, c, letters, arc):
    """The legend on its arc: the face at 1925's cap height and at its own
    width, letter-spaced evenly so that the line runs from 1925's first
    letter's start to its last letter's end. On the upper arc the letters
    stand on the inner circle, on the lower one they hang from the outer,
    upright to the reader. Returns size, tracking, natural and 1925 lengths."""
    text, top = LEGEND[arc], arc == 'top'
    height = np.median([o['rmax'] - o['rmin'] for o in letters])
    s = height / face.cap
    rb = np.median([o['rmin'] if top else o['rmax'] for o in letters])
    half = [o['width'] / 2 / ((o['rmin'] + o['rmax']) / 2) for o in (letters[0], letters[-1])]
    a0 = letters[0]['theta'] - half[0] if top else letters[0]['theta'] + half[0]
    a1 = letters[-1]['theta'] + half[1] if top else letters[-1]['theta'] - half[1]
    span = abs(a1 - a0) * rb
    x, glyphs = 0.0, []
    for i, ch in enumerate(text):
        if ch != ' ':
            b = face.bounds(ch)
            glyphs.append((ch, i, x + (b[0] + b[2]) / 2, (b[0] + b[2]) / 2))
        x += face.advance(ch)
    ink0 = face.bounds(text[0])[0]
    ink1 = glyphs[-1][2] - glyphs[-1][3] + face.bounds(text[-1])[2]
    natural = (ink1 - ink0) * s
    track = (span - natural) / (len(text) - 1)
    for ch, i, mid, own in glyphs:
        along = (mid - ink0) * s + i * track
        ang = a0 + along / rb * (1 if top else -1)
        u = np.array([np.cos(ang), np.sin(ang)])
        t = np.array([-np.sin(ang), np.cos(ang)])
        up, right = (u, t) if top else (-u, -t)
        f = lambda p, own=own, up=up, right=right, u=u: tuple(c + rb * u + (p[0] - own) * s * right + p[1] * s * up)
        face.draw(ch, pdf, f)
    return s, track, natural, span


def set_ido(face, pdf, letters):
    """« IDO » in the star: 1925's cap height and baseline, the word
    centred on 1925's, at the face's own width and spacing."""
    s = np.median([o['y1'] - o['y0'] + 1 for o in letters]) / face.cap
    base = np.median([o['y1'] + 1 for o in letters])
    centre = (letters[0]['x0'] + letters[-1]['x1'] + 1) / 2
    x, at = 0.0, []
    for ch in 'IDO':
        at.append((ch, x))
        x += face.advance(ch)
    ink0, ink1 = face.bounds('I')[0], at[-1][1] + face.bounds('O')[2]
    for ch, x0 in at:
        f = lambda p, x0=x0: (centre + (x0 + p[0] - (ink0 + ink1) / 2) * s, base - p[1] * s)
        face.draw(ch, pdf, f)
    return (ink1 - ink0) * s, letters[-1]['x1'] + 1 - letters[0]['x0']


def geometry_ops(pdf, c, r_out, r_in, r_disk, star):
    pdf.ops.append('0 g')
    pdf.circle(c, r_out)                     # the ring
    pdf.circle(c, r_in)
    pdf.fill_evenodd()
    pdf.circle(c, r_disk)                    # the disk, the star open in it
    pdf.polygon(star)
    pdf.fill_evenodd()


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
    clean, instar, specks, kept = clean_letters(a, c, r_disk, r_in, star)
    scale = 22.38 / 25.4 * 72 / w            # pt per px of the cut-out: \VUimageA's width
    # 1. the lettering TRACED: 1925's own letters
    paths = potrace.Bitmap(~trace_mask(a, clean)).trace(
        turdsize=PART * UP * UP // 2, alphamax=1.0, opticurve=True, opttolerance=0.2)
    pdf = Pdf(h, scale)
    geometry_ops(pdf, c, r_out, r_in, r_disk, star)
    n = 0
    for curve in paths:                      # in the cut-out's px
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
    # 2. the lettering SET in Roboto, on 1925's measurements
    table = letter_table(a, c, clean, instar)
    pdf = Pdf(h, scale)
    geometry_ops(pdf, c, r_out, r_in, r_disk, star)
    legend, ido = Face(ROBOTO), Face(ROBOTO_CONDENSED)
    for arc in ('top', 'bottom'):
        size, track, natural, span = set_legend(legend, pdf, c, table[arc], arc)
        print('emblem: %-6s legend, %d letters: cap height %.2f px, %s long at its own spacing against'
              ' 1925\'s %.1f px, %+.2f px between letters'
              % (arc, len(table[arc]), size * legend.cap, '%.1f px' % natural, span, track))
    wide, wide1925 = set_ido(ido, pdf, table['star'])
    print('emblem: IDO %.1f px wide against 1925\'s %d' % (wide, wide1925))
    pdf.fill_evenodd()
    write_pdf(OUT_SET, w * scale, h * scale, '\n'.join(pdf.ops) + '\n')
    print('emblem: %s, %d bytes' % (os.path.relpath(OUT_SET, R), os.path.getsize(OUT_SET)))

if __name__ == '__main__':
    main()
