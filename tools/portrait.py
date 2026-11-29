#!/usr/bin/env python3
"""THE PORTRAIT, DESCREENED AND RESTORED: ornaments/portrait-3-restored.png.

The plate of leaf 7 -- L. de Beaufront, a halftone -- was the cut-out
ornaments/portrait-3.png, 724 x 1066 px at 300 dpi. Its screen is a 45
degree screen of 2.94 px (some 100 lines to the inch), so close to the
scan's own pixels that the face came out as a chequer of black and white
dots. The commissioner asked for it descreened (29 November 2026), and
gave another print of the same photograph to help: ornaments/
portrait-memoriam.jpg, an « In Memoriam Louis de Beaufront » page that
the commissioner photographed, where the photograph is reproduced larger
and cropped closer -- the face some twice the size, under a screen of
3.58 px of that photograph, i.e. 1.77 px of the plate's. This is a
RESTORATION, and it says so: the cut-out stays, and \\VUportraitImage in
the preamble chooses which one the volume lays.

WHAT COMES FROM WHERE.
- The plate's FRAME, its CROP and its TONES are 1925's: the output has
  the cut-out's box (the same width lays it the same), and wherever the
  memorial is used its local mean is replaced by the 1925 plate's (a
  Gaussian of 8 px of the plate, over the memorial's photograph alone).
- The DETAIL inside the memorial's photograph -- the head and the chest,
  44 % of the plate -- is the memorial's: its high frequencies, scaled by
  the ratio of the two prints' contrast in the band where both carry
  information (3 to 12 px of the plate), measured against the plate
  descreened only: 1.003.
- Outside it -- background, shoulders, the plate's frame -- the 1925 plate
  descreened, its moire and dust taken out, its grain matched to the
  memorial's (below).

HOW.
- Descreening: a Gaussian low-pass under each print's screen -- sigma 1.42
  px for the plate (its response 1 % at the screen), 1.73 px of the
  memorial photograph for its own.
- THE MOIRE'S GRID. The descreened plate's spectrum peaks at 33-48 px
  along both axes (the screen beating against the scan's square grid): a
  faint chequer in the background. The three strongest peaks in the ring
  0.02-0.05 cycles/px, within 15 degrees of an axis, are cut by Gaussian
  notches (0.004 cycles/px): the background's strongest peak there goes
  35,504 -> 13,744. Applied to the whole plate, the notch RANG at its
  edge, where the photograph meets the white margin, and drew a band along
  all four sides: what it removes is taken off only from 50 px inside the
  edge, at full from 100.
- THE PLATE'S MOTTLE. A screen of 2.94 px scanned at 300 dpi beats against
  the scan's grid: under the descreening there is a blotchy mottle at 2 to
  12 px of the plate -- 4.9 in the jacket, 5.1 in the background (std of
  that band), against 1.4-2.5 and 3.75 in the memorial's flat jacket and
  background. Next to the memorial's smooth jacket it showed the seam (the
  commissioner: « quite obvious it is a composite », the bottom left). A
  bilateral filter, colour 9, space 5 px, three passes, takes it to 2.10 and
  2.10, keeps the strongest edges (104 % of their gradient: the shoulders,
  the frame line) and the tones (-0.27 grey level on average). It is the
  plate's base everywhere: its tones under the memorial, the plate itself
  outside.
- THE PLATE'S DUST. Light specks stood in the dark jacket, sharp enough
  for the bilateral filter to keep them as edges: a component standing 14
  grey levels off its 5 px median, under 15 px, is given the median --
  1,333 bright specks and 201 dark at that threshold (at 10, 4,495: the
  halftone's own residue, left alone).
- THE GRAIN. Smoothed of its moire, the plate's area was smoother than
  the memorial's, and the seam showed by that alone: fine grain (the band
  under 2 px of the output) 0.38 in its jacket against the memorial's 1.17,
  0.46 in its background against 1.74. The difference is added where the
  plate shows, as noise of the memorial's spectrum (white noise blurred at
  0.86 px of the plate), measured tone by tone on flat ground -- and
  nothing else: no content is drawn. The seed is fixed (1925), so the
  output is the same at every run.
- THE MEMORIAL'S SCRATCH. A light vertical line runs down the memorial
  photograph, 79 px from its left edge, the whole height (+3.3 grey above
  its neighbours, +5 at the bottom). The left trim is 114 px, not 14: the
  scratch goes, with background and shoulder the plate has anyway.
- Registration of the memorial on the plate: a search over scale (0.45 to
  0.70) and rotation, by normalised correlation of both prints smoothed
  at 3 px (0.950 at 0.495, no rotation), then a homography refined by ECC
  (correlation 0.944) -- the memorial is a photograph of a page, not a scan.
- The seam: the memorial's photograph cut to itself (its white margin and
  frame measured off: 30, 114, 22 and 22 px), then faded in over some 40
  px of the plate inside its edge -- its edges lie in background and
  jacket, far from the face.
- Output at 1.5 TIMES the plate's resolution (1086 x 1599, 450 dpi at
  61.30 mm): the memorial's detail, 1.77 px of the plate, is finer than
  the plate's grid, and 1.5 holds it (Nyquist at 1.33 px of the plate);
  twice (1448 x 2132) makes the PNG 2.01 MB against 1.31.
- Agreement with 1925, smoothed at 3 px, inside the memorial: mean -0.04,
  rms 3.3 grey levels of 255.

Given up on the way: the plate outside the memorial smoothed by a Gaussian
of 2.0 (its frame line kept at 1.42), matched on fine texture only (3 px):
it left the moire's mottle, which is coarser, and the commissioner saw the
seam at the bottom left; the detail gain measured against the plate once
smoothed (0.877: the memorial's detail turned down with the moire); the
notch over the whole plate (the band at the edges); SIFT feature
matching, which, between two different screens, found 28 inliers of 56
and laid the memorial's whole page, title and frame, inside the plate; a first crop of the memorial with its
white margin, which the local means took in and drew as a pale frame.

Usage: python3 tools/portrait.py      (writes ornaments/portrait-3-restored.png)
Needs numpy and opencv-python (cv2) -- to restore only: the volume's
build reads the PNG it writes.
"""
import os

import numpy as np
import cv2

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLATE = os.path.join(R, 'ornaments', 'portrait-3.png')
MEMORIAM = os.path.join(R, 'ornaments', 'portrait-memoriam.jpg')
OUT = os.path.join(R, 'ornaments', 'portrait-3-restored.png')
K = 1.5                                 # output resolution, in plate pixels
SCREEN_PLATE, SCREEN_MEM = 2.94, 3.58   # screens' periods, measured by FFT, px
SIGMA = 1.42                            # Gaussian response 1 % at 1/2.94 cycles/px
CROP = (190, 470, 1300, 1950)           # the memorial's photograph on its page, with margin
TRIM = (30, 114, 22, 22)                # top, left, bottom, right: margin, frame -- and the scratch -- off
BILATERAL = (9, 5, 3)                   # the moire's mottle out of the plate: colour, space, passes
SPECK = (14, 15)                        # dust: grey levels off the 5 px median, under this many px


def plate():
    """The cut-out as grey on white: black ink, alpha its coverage."""
    a = cv2.imread(PLATE, cv2.IMREAD_UNCHANGED).astype(np.float32)
    return 255.0 - a[:, :, 3] * (255.0 - a[:, :, 0]) / 255.0


def memoriam():
    m = cv2.imread(MEMORIAM, cv2.IMREAD_GRAYSCALE).astype(np.float32)
    x0, y0, x1, y1 = CROP
    t, l, b, r = TRIM
    return m[y0 + t:y1 - b, x0 + l:x1 - r]


def denotch(a):
    """The moire's grid out: the descreened plate's spectrum has peaks at
    some 30 px, along both axes -- the 45-degree screen beating against the
    scan's square grid. The strongest peaks in the ring 0.02-0.05 cycles/px,
    within 15 degrees of an axis, are cut by Gaussian notches (sigma 0.004
    cycles/px). Returns the image and the peaks cut."""
    h, w = a.shape
    shade = cv2.GaussianBlur(a, (0, 0), 40)
    F = np.fft.fft2(a - shade)
    fy = np.fft.fftfreq(h)[:, None]
    fx = np.fft.fftfreq(w)[None, :]
    r = np.hypot(fx, fy)
    ang = np.degrees(np.arctan2(np.abs(fy), np.abs(fx)))
    ring = (r > 0.02) & (r < 0.05) & ((ang < 15) | (ang > 75))
    mag = np.abs(F) * ring
    floor = np.median(np.abs(F)[(r > 0.02) & (r < 0.05)])
    keep = np.ones_like(r)
    cut = []
    for _ in range(16):
        i = np.unravel_index(np.argmax(mag), mag.shape)
        if mag[i] < 8 * floor:
            break
        f0 = (fx[0, i[1]], fy[i[0], 0])
        for sx, sy in ((1, 1), (-1, -1)):
            keep *= 1 - np.exp(-((fx - sx * f0[0]) ** 2 + (fy - sy * f0[1]) ** 2) / (2 * 0.004 ** 2))
        mag *= keep
        cut.append((round(1 / np.hypot(*f0), 1), round(float(np.degrees(np.arctan2(f0[1], f0[0]))))))
    removed = a - (np.real(np.fft.ifft2(F * keep)) + shade)
    # THE NOTCH RINGS AT THE PLATE'S EDGE, where the photograph meets the white margin: applied
    # to the whole plate it drew a band along all four sides. What it removes is therefore
    # taken off only inside, faded from 0 at 50 px of the edge to 1 at 100.
    yy, xx = np.mgrid[0:h, 0:w]
    dist = np.minimum(np.minimum(yy, h - 1 - yy), np.minimum(xx, w - 1 - xx)).astype(np.float32)
    weight = np.clip((dist - 50) / 50, 0, 1)
    return (a - weight * removed).astype(np.float32), cut


def despeckle(a):
    """The print's dust: a component standing SPECK[0] grey levels off its
    5 px median, under SPECK[1] px, is given the median. A line, an edge,
    a larger region, is left alone."""
    med = cv2.medianBlur(np.clip(a, 0, 255).astype(np.uint8), 5).astype(np.float32)
    off = (np.abs(a - med) > SPECK[0]).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(off, connectivity=8)
    small = np.zeros(n, bool)
    small[1:] = st[1:, cv2.CC_STAT_AREA] < SPECK[1]
    m = small[lab]
    out = a.copy()
    out[m] = med[m]
    return out, int(small.sum())


def register(p, mp):
    """Homography from the memorial's photograph to the plate."""
    h, w = p.shape
    P = cv2.GaussianBlur(p, (0, 0), 3.0)
    best = None
    for s in np.arange(0.45, 0.70, 0.005):
        M = cv2.resize(cv2.GaussianBlur(mp, (0, 0), 3.0 / s), None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        for rot in (-1.5, -0.75, 0.0, 0.75, 1.5):
            Ms = M
            if rot:
                Rm = cv2.getRotationMatrix2D((M.shape[1] / 2, M.shape[0] / 2), rot, 1.0)
                Ms = cv2.warpAffine(M, Rm, (M.shape[1], M.shape[0]), borderMode=cv2.BORDER_REFLECT)
            mh, mw = int(0.08 * Ms.shape[0]), int(0.08 * Ms.shape[1])
            t = Ms[mh:Ms.shape[0] - mh, mw:Ms.shape[1] - mw]
            if t.shape[0] >= h or t.shape[1] >= w:
                continue
            _, ncc, _, loc = cv2.minMaxLoc(cv2.matchTemplate(P, t, cv2.TM_CCOEFF_NORMED))
            if best is None or ncc > best[0]:
                best = (ncc, s, rot, loc, mh, mw, Ms.shape)
    ncc, s, rot, loc, mh, mw, shp = best
    Rm = np.vstack([cv2.getRotationMatrix2D((shp[1] / 2, shp[0] / 2), rot, 1.0), [0, 0, 1]])
    H0 = np.array([[1, 0, loc[0] - mw], [0, 1, loc[1] - mh], [0, 0, 1]], float) @ Rm @ np.diag([s, s, 1])
    mask = np.zeros(mp.shape, np.uint8)
    mask[40:-40, 40:-40] = 1
    cc, warp = cv2.findTransformECC(cv2.GaussianBlur(p, (0, 0), 2.0), cv2.GaussianBlur(mp, (0, 0), 2.0 / s),
                                    np.linalg.inv(H0).astype(np.float32), cv2.MOTION_HOMOGRAPHY,
                                    (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-7), mask, 5)
    print('portrait: memorial registered at scale %.3f, rotation %.2f deg (correlation %.3f), ECC %.3f'
          % (s, rot, ncc, cc))
    return np.linalg.inv(warp)


def main():
    p = plate()
    mp = memoriam()
    h, w = p.shape
    H = register(p, mp)
    S = np.diag([K, K, 1.0])
    W2, H2 = int(round(w * K)), int(round(h * K))
    B, cut = denotch(cv2.GaussianBlur(p, (0, 0), SIGMA))
    B, specks = despeckle(B)
    for _ in range(BILATERAL[2]):
        B = cv2.bilateralFilter(B, -1, BILATERAL[0], BILATERAL[1])
    D = cv2.resize(B, (W2, H2), interpolation=cv2.INTER_CUBIC)
    Wm = cv2.warpPerspective(cv2.GaussianBlur(mp, (0, 0), SIGMA * SCREEN_MEM / SCREEN_PLATE), S @ H,
                             (W2, H2), flags=cv2.INTER_CUBIC)
    cover = cv2.warpPerspective(np.ones_like(mp), S @ H, (W2, H2), flags=cv2.INTER_NEAREST)
    sL = 8.0 * K
    nz = lambda a: cv2.GaussianBlur(a * cover, (0, 0), sL) / np.maximum(cv2.GaussianBlur(cover, (0, 0), sL), 1e-3)
    muD, muW = nz(D), nz(Wm)
    inner = cv2.erode(cover.astype(np.uint8), np.ones((int(6 * sL), int(6 * sL)), np.uint8)) > 0
    band = lambda a: cv2.GaussianBlur(a, (0, 0), 3.0 * K) - cv2.GaussianBlur(a, (0, 0), 12.0 * K)
    # the gain against the plate DESCREENED ONLY: its notch, despeckling and bilateral smoothing
    # take out the moire, and with it some of the band -- measured against them the gain fell
    # to 0.877, and the memorial's detail with it
    D0 = cv2.resize(cv2.GaussianBlur(p, (0, 0), SIGMA), (W2, H2), interpolation=cv2.INTER_CUBIC)
    g = float(np.sqrt((band(D0)[inner] ** 2).mean() / (band(Wm)[inner] ** 2).mean()))
    Dout = D
    C = np.where(cover > 0, muD + g * (Wm - muW), Dout)
    m = cv2.GaussianBlur(cv2.erode(cover.astype(np.uint8), np.ones((int(40 * K), int(40 * K)), np.uint8)).astype(np.float32),
                         (0, 0), 10.0 * K)
    out = m * C + (1 - m) * Dout
    # GRAIN: the plate's area matched to the memorial's -- the fine band (under 2 px of the output)
    # measured by tone, on flat ground, inside the memorial and outside it; the difference added
    # as noise of the memorial's spectrum, where the plate shows. No content: grain.
    fine = lambda a: a - cv2.GaussianBlur(a, (0, 0), 2.0)
    tone = cv2.GaussianBlur(out, (0, 0), 6.0)
    gx, gy = cv2.Sobel(tone, cv2.CV_32F, 1, 0), cv2.Sobel(tone, cv2.CV_32F, 0, 1)
    flat = np.hypot(gx, gy) < 4.0
    F = fine(out)
    rng = np.random.default_rng(1925)
    noise = cv2.GaussianBlur(rng.standard_normal(out.shape).astype(np.float32), (0, 0), 0.86 * K)
    noise /= fine(noise).std()
    amp = np.zeros_like(out)
    added = []
    for t0 in range(60, 220, 20):
        band_ = (tone >= t0) & (tone < t0 + 20) & flat
        inside, outside = band_ & (m > 0.95), band_ & (m < 0.05)
        if inside.sum() < 2000 or outside.sum() < 2000:
            continue
        need = np.sqrt(max(F[inside].std() ** 2 - F[outside].std() ** 2, 0.0))
        amp[(tone >= t0) & (tone < t0 + 20)] = need
        added.append((t0, F[inside].std(), F[outside].std(), need))
    amp = cv2.GaussianBlur(amp, (0, 0), 4.0)
    out = np.clip(out + (1 - m) * amp * noise, 0, 255)
    lo = lambda a: cv2.GaussianBlur(a, (0, 0), 3.0 * K)
    d = (lo(out) - lo(D))[inner]
    # as the cut-out: black ink, its coverage in the alpha -- the paper transparent
    rgba = np.zeros((H2, W2, 4), np.uint8)
    rgba[:, :, 3] = np.round(255 - out).astype(np.uint8)
    cv2.imwrite(OUT, rgba)
    print('portrait: moire notched at %d peaks (period px, angle deg): %s' % (len(cut), cut))
    for t0, i, o, n in added:
        print('portrait: grain at tones %d-%d: memorial %.2f, plate %.2f, %.2f added' % (t0, t0 + 20, i, o, n))
    print('portrait: %d specks of dust off the plate; memorial covers %.1f %% of the plate; detail gain %.3f; '
          'against 1925 smoothed at 3 px, mean %+.2f, rms %.2f grey levels; %s, %d x %d, %d bytes'
          % (specks, 100 * cover.mean(), g, d.mean(), np.sqrt((d ** 2).mean()), os.path.relpath(OUT, R),
             W2, H2, os.path.getsize(OUT)))


if __name__ == '__main__':
    main()
