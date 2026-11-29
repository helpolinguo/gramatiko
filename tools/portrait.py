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
  52 % of the plate -- is the memorial's: its high frequencies, scaled by
  the ratio of the two prints' contrast in the band where both carry
  information (3 to 12 px of the plate): 1.008.
- Outside it -- background, shoulders, the plate's frame -- the 1925 plate
  descreened.

HOW.
- Descreening: a Gaussian low-pass under each print's screen -- sigma 1.42
  px for the plate (its response 1 % at the screen), 1.73 px of the
  memorial photograph for its own. Outside the memorial the plate is
  smoothed further, sigma 2.0, to the grain the composite carries inside
  (fine-texture std 2.2 against 1.3-2.3; at 1.42 the halftone's mottle
  left 4.7) -- but its frame line, within 10 px of the edge, keeps 1.42.
- Registration of the memorial on the plate: a search over scale (0.45 to
  0.70) and rotation, by normalised correlation of both prints smoothed
  at 3 px (0.946 at 0.495, no rotation), then a homography refined by ECC
  (correlation 0.94) -- the memorial is a photograph of a page, not a scan.
- The seam: the memorial's photograph cut to itself (its white margin and
  frame measured off: 30, 14, 22 and 22 px), then faded in over some 40
  px of the plate inside its edge -- its edges lie in background and
  jacket, far from the face.
- Output at 1.5 TIMES the plate's resolution (1086 x 1599, 450 dpi at
  61.30 mm): the memorial's detail, 1.77 px of the plate, is finer than
  the plate's grid, and 1.5 holds it (Nyquist at 1.33 px of the plate);
  twice (1448 x 2132) made the PNG 2.1 MB against 1.35.
- Agreement with 1925, smoothed at 3 px, inside the memorial: mean -0.03,
  rms 3.4 grey levels of 255.

Given up on the way: SIFT feature matching, which, between two different
screens, found 28 inliers of 56 and laid the memorial's whole page,
title and frame, inside the plate; a first crop of the memorial with its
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
SIGMA_OUT = 2.0
CROP = (190, 470, 1300, 1950)           # the memorial's photograph on its page, with margin
TRIM = (30, 14, 22, 22)                 # top, left, bottom, right: margin and frame off


def plate():
    """The cut-out as grey on white: black ink, alpha its coverage."""
    a = cv2.imread(PLATE, cv2.IMREAD_UNCHANGED).astype(np.float32)
    return 255.0 - a[:, :, 3] * (255.0 - a[:, :, 0]) / 255.0


def memoriam():
    m = cv2.imread(MEMORIAM, cv2.IMREAD_GRAYSCALE).astype(np.float32)
    x0, y0, x1, y1 = CROP
    t, l, b, r = TRIM
    return m[y0 + t:y1 - b, x0 + l:x1 - r]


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
    D = cv2.resize(cv2.GaussianBlur(p, (0, 0), SIGMA), (W2, H2), interpolation=cv2.INTER_CUBIC)
    Wm = cv2.warpPerspective(cv2.GaussianBlur(mp, (0, 0), SIGMA * SCREEN_MEM / SCREEN_PLATE), S @ H,
                             (W2, H2), flags=cv2.INTER_CUBIC)
    cover = cv2.warpPerspective(np.ones_like(mp), S @ H, (W2, H2), flags=cv2.INTER_NEAREST)
    sL = 8.0 * K
    nz = lambda a: cv2.GaussianBlur(a * cover, (0, 0), sL) / np.maximum(cv2.GaussianBlur(cover, (0, 0), sL), 1e-3)
    muD, muW = nz(D), nz(Wm)
    inner = cv2.erode(cover.astype(np.uint8), np.ones((int(6 * sL), int(6 * sL)), np.uint8)) > 0
    band = lambda a: cv2.GaussianBlur(a, (0, 0), 3.0 * K) - cv2.GaussianBlur(a, (0, 0), 12.0 * K)
    g = float(np.sqrt((band(D)[inner] ** 2).mean() / (band(Wm)[inner] ** 2).mean()))
    D2 = cv2.resize(cv2.GaussianBlur(p, (0, 0), SIGMA_OUT), (W2, H2), interpolation=cv2.INTER_CUBIC)
    edge = np.zeros((H2, W2), np.float32)
    b = int(round(10 * K))
    edge[:b, :] = edge[-b:, :] = 1
    edge[:, :b] = edge[:, -b:] = 1
    edge = cv2.GaussianBlur(edge, (0, 0), 2.0 * K)
    Dout = edge * D + (1 - edge) * D2
    C = np.where(cover > 0, muD + g * (Wm - muW), Dout)
    m = cv2.GaussianBlur(cv2.erode(cover.astype(np.uint8), np.ones((int(40 * K), int(40 * K)), np.uint8)).astype(np.float32),
                         (0, 0), 10.0 * K)
    out = np.clip(m * C + (1 - m) * Dout, 0, 255)
    lo = lambda a: cv2.GaussianBlur(a, (0, 0), 3.0 * K)
    d = (lo(out) - lo(D))[inner]
    # as the cut-out: black ink, its coverage in the alpha -- the paper transparent
    rgba = np.zeros((H2, W2, 4), np.uint8)
    rgba[:, :, 3] = np.round(255 - out).astype(np.uint8)
    cv2.imwrite(OUT, rgba)
    print('portrait: memorial covers %.1f %% of the plate; detail gain %.3f; against 1925 smoothed at 3 px, '
          'mean %+.2f, rms %.2f grey levels; %s, %d x %d, %d bytes'
          % (100 * cover.mean(), g, d.mean(), np.sqrt((d ** 2).mean()), os.path.relpath(OUT, R),
             W2, H2, os.path.getsize(OUT)))


if __name__ == '__main__':
    main()
