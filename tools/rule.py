#!/usr/bin/env python3
"""Detection of the NOTE RULE, and computation of its typeset ordinate.

Locating the rule by "the largest white space on the page" does not work:
on a page carrying a section heading, the heading's white space is larger,
and the block of notes is then placed centimetres too high.

The rule is an object recognisable in itself: a continuous horizontal
stroke, one to three pixels tall, some twenty millimetres long, set on the
left margin, and alone on its line. We therefore look for it as such, in
the lower half of the page.

The ordinate returned is the one \\VUnotes expects, that is a distance from
the TOP EDGE OF THE PAPER. It cannot be read directly from the scan: each
scanned image has its own vertical offset, the paper not occupying the same
place in it. We therefore compute it relative to the first line of the
body, which we know falls at \\VUmargeSup:

    ordinate = VUmargeSup + (y_rule - y_first_line) x 25.4/300
"""
import os, sys
import numpy as np
import cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import page as PG

VU_TOP_MARGIN_MM = 24.30      # must follow \VUmargeSup from the preamble


def find_rule(leaf, verbose=False, how=False):
    """Returns (y_rule, width_px) or None; with how, (y_rule, width_px,
    darkness), the darkness the rule was found at: 185, or PALE."""
    norm, gm, ang = PG.prepared_img(leaf)
    H, W = norm.shape
    dark = (norm < 185).astype(np.uint8)
    # A scanned rule is rarely continuous: a few light pixels cut it here and
    # there (at folio 11, the break was enough to make it be missed). We
    # therefore weld interruptions of at most three pixels.
    dark = cv2.morphologyEx(dark, cv2.MORPH_CLOSE,
                              np.ones((1, 7), np.uint8))
    # text column, so as to know where the left margin begins
    gm2, span = PG.text_region(gm)
    if span is None:
        return None
    x0 = span[0]
    best = None
    # THE SEARCH WINDOW BEGAN TOO LOW. Fixed at 0.45 H, it assumed that the
    # block of notes occupies at most the lower half of the page. That is
    # true of nearly all of them, but not of leaf 97, whose rule falls at
    # 0.29 H (the page is three-quarters notes), nor of 93, at 0.40 H. On
    # those two the detector returned "rule not found" -- and
    # tools/missing_lines.py, deprived of the rule, mixed the pitch of the
    # body with that of the notes.
    #
    # Widening the CLOSING from 7 to 11 px found them too, but returned FALSE
    # rules: y=1680, 140 px long on leaf 93 where the real one is at 782 with
    # its regulation 213 px. A welded line of text passed for a rule. We
    # therefore rejected that remedy -- a detector that goes wrong in silence
    # is worth less than one that fails.
    # THE WINDOW STARTED TOO LOW -- the third cause of "rule not found".
    # Fixed at 0.25 H, it assumed the block of notes occupies at most the
    # lower three quarters. That is false as soon as the page is lightly
    # filled: on leaf 180, which closes the second part, the rule falls at
    # y = 377 for a window starting at 520; on leaf 194 it is at 450 for a
    # window starting at 516. In both cases the rule passes the tests of
    # length and of remainder -- it is never examined.
    # We therefore go down to 0.10 H. Checked on twenty-two sample leaves: no
    # rule already found is lost or displaced.
    for y in range(int(0.10 * H), int(0.95 * H)):
        line = dark[y]
        # We look for the first dark pixel NEAR the margin, then the length of
        # the continuous segment starting from it. Beginning the count at a fixed
        # abscissa did not work: a few white pixels before the rule were enough
        # to give a length of zero.
        fen = line[max(0, x0 - 15):x0 + 40]
        nz = np.nonzero(fen)[0]
        if nz.size == 0:
            continue
        start_at = max(0, x0 - 15) + int(nz[0])
        n = 0
        while start_at + n < W and line[start_at + n]:
            n += 1
        # A NOTE RULE MEASURES BETWEEN 201 AND 246 px, measured on the
        # twenty-six sample leaves: it is a constant of the volume, not a free
        # quantity. The window was 140 to 470 px, and that width cost two false
        # readings:
        #   -- on leaf 199, a stray stroke of 154 px passed for the rule and
        #      gave 161.63 mm instead of 107.74; the block of notes, set so low,
        #      overran the page and lost a line;
        #   -- on leaf 231, a TABELO page with no note at all, the WELDED SERIFS
        #      of the semi-bold headword "Konjuncioni :" formed a continuous run
        #      of 185 px starting from the margin, and passed all three tests.
        # We tighten to 195-260 px. Checked on twenty-six sample leaves: no real
        # rule is lost (the shortest measures 201 px on leaf 42, the longest 246
        # on leaf 34), and the two false ones fall.
        if not (195 <= n <= 260):
            continue
        # the rest of the TEXT COLUMN must be empty (the edge of the image,
        # for its part, often carries the fore-edge of the neighbouring leaf)
        #
        # ONE PIXEL TOO MANY LOST THE RULE. On leaf 162 this test returned
        # remainder = 7 for a threshold of 6: two pixels of dirt in the middle,
        # and FIVE AT THE EDGE OF THE PAPER. text_region does not always trim
        # that edge -- here it returned span[1] = 1405 when the text column stops
        # around 1390 -- so that the neighbouring leaf's fore-edge counted as
        # ink. We therefore take off a safety margin on the right before summing.
        # Three leaves of the same batch were declared "rule not found" for this
        # reason.
        EDGE = 25
        tail = line[start_at + n + 30:max(start_at + n + 30, span[1] - EDGE)]
        rest_of = tail.sum()
        # FIFTH CAUSE OF "RULE NOT FOUND": dirt IN THE MIDDLE of the column. On
        # leaf 213 the rule is perfect -- 214 px, set on the margin, clean to the
        # eye -- but ten pixels of grime at x = 1073 carried the remainder to 10
        # for a threshold of 6, and the candidate fell. The EDGE margin, set for
        # the neighbouring leaf's fore-edge, protects only against the right
        # edge.
        #
        # A total does not distinguish ten pixels of dirt from a line of text:
        # it is the SHAPE that separates them. A line of text gives long and
        # numerous runs; dirt, one or two short runs. We therefore judge on the
        # longest continuous run, and inflate the threshold of the total
        # accordingly. Checked on twenty-six sample leaves: no rule already found
        # is lost or displaced, and 213 is found again.
        if rest_of:
            d = np.diff(np.concatenate(([0], (tail > 0).astype(np.int8), [0])))
            start_pos = np.nonzero(d == 1)[0]
            end_pos = np.nonzero(d == -1)[0]
            rest = int((end_pos - start_pos).max()) if start_pos.size else 0
        else:
            rest = 0
        # What separates dirt from a line of text is neither the number of
        # specks nor their spread -- two motes at the two ends of the column are
        # very far apart and weigh nothing (this is the case of leaves 93 and
        # 194, which a criterion of extent lost for the space of one attempt). It
        # is the QUANTITY of ink, and the SIZE of the largest cluster. On leaf
        # 213 the grime is ten pixels in one piece; the row of text preceding the
        # rule carries a hundred and fifty-four, in far longer runs. The two
        # thresholds separate the two cases amply.
        if rest > 12 or rest_of > 30:
            continue
        # WE KEEP THE CANDIDATE NEAREST THE REGULATION LENGTH, NOT THE LONGEST.
        # The note rule measures 210 to 216 px on the twenty-six sample leaves --
        # a constant of the volume, not a free quantity. Keeping the longest made
        # it choose, on leaf 199, a false rule of 154 px situated 640 px below
        # the real one, which is 212 px long: the ordinate came out at 161.63 mm
        # instead of 107.74, and the block of notes, set so low, overran the page
        # and lost a line.
        # THIS IS THE FOURTH FAILURE OF THIS DETECTOR, AND THE WORST: the other
        # three make it fail, this one makes it lie.
        RULE_LENGTH = 213
        if best is None or abs(n - RULE_LENGTH) < abs(best[1] - RULE_LENGTH):
            best = (y, n)
    if verbose and best:
        print('  rule found at y=%d, %d px long (%.1f mm)'
              % (best[0], best[1], best[1] * PG.PX2MM))
    if best is not None:
        return (best[0], best[1], 185) if how else best
    pale = _pale_rule(norm, dark, x0, span[1])
    if pale is None:
        return None
    if verbose:
        print('  pale rule found at y=%d, %d px long, reaching %d px from '
              'the column (norm < %d)' % (pale[0], pale[1], pale[2], PALE))
    return (pale[0], pale[1], PALE) if how else pale[:2]


# --- the pale rule, 7 December 2026 ----------------------------------
#
# ELEVEN OF THE SIXTEEN « RULE NOT FOUND » ARE A RULE PALER THAN NORM < 185.
# `--why`, run on the Mac's whole scan, found each of them in the white
# between two of the cache's bands, 38 to 67 px under the one above and
# 27 to 50 over the one below, and alone on its row:
#   -- five clean strokes that begin 18 to 32 px right of the column's
#      edge: leaves 149, 165, 167, 169, 179, 153 to 191 px long. Begun at
#      the edge they would reach 204 to 218 px (leaf 165's at norm < 200),
#      the rule's 213: their gutter end, on a recto, is paler than 185;
#   -- five broken at norm < 185 into runs of 1 to 7 px from the margin
#      while 164 to 199 of their 280 px are dark, and whole at norm < 200,
#      185 to 212 px: leaves 171 (begun at +28 besides), 187, 189, 191 and
#      199 -- whose 212 px this detector once found;
#   -- one left tilted by the deskew over two rows, leaf 47: 138 px on
#      either row, 211 over the two together.
# The other five, leaves 143, 163, 173, 175 and 177, show no row with 60
# dark px in the rule's place: paler still, or begun further in.
#
# The strict search above is left as it is, and THIS RUNS ONLY WHERE IT
# FOUND NOTHING: no leaf whose rule it finds can move. It reads darkness at
# norm < PALE, over three rows together (the tilt), and measures the rule's
# REACH from the column's edge -- the rule is printed from the margin; its
# pale end is the scan's, not the book's -- in the strict window, 195 to
# 260. The remainder is judged as above, at 185, the thresholds having
# been set there. And because a laxer darkness and three rows together
# could weld a line of text into a stroke -- leaf 231's serifs, 185 px from
# the margin, did once at 185 -- the rule must stand in the white: the
# rows 5 to 14 px above and below it carry at most ISOLATION dark px over
# its reach -- 38 px at the least between the band above and the rule, on
# the eleven, and 27 between the rule and the band below.
#
# Tried on stand-ins, 221 leaves made from the photographed spreads, not
# the scan:
#   -- the 32 without notes, leaf 231 among them: nothing, either way;
#   -- the 172 whose rule the strict search finds: run alone, this finds
#      the same rule on 171, within 2 px, nothing on leaf 106, and never
#      anything else;
#   -- the 17 it misses (15 of the Mac's 16, and folios 133 and 197): a
#      rule on 15, each in the white between two of the cache's bands,
#      27 to 69 px from either, reaching 206 to 217 px; nothing on 173 and
#      177, whose rule is whole only at norm < 215, where the paper itself
#      is dark on other leaves.
# What it finds on the scan is the Mac's to say: `--why` prints it.
# [It said it the same evening: a rule on 14 of the 16, reaching 204 to
# 220 px, each on the row the first `--why` showed or, for leaves 143, 163
# and 175, in the white between the cache's bands; nothing on leaves 173
# and 177, as on their stand-ins.]
PALE = 200
ISOLATION = 30


def _pale_candidates(norm, dark, x0, x1):
    """Every row the pale search keeps: (y, start, length, reach, own ink)."""
    H, W = norm.shape
    lax = cv2.morphologyEx((norm < PALE).astype(np.uint8), cv2.MORPH_CLOSE,
                           np.ones((1, 7), np.uint8))
    out = []
    lo = max(0, x0 - 15)
    for y in range(max(15, int(0.10 * H)), min(H - 15, int(0.95 * H))):
        u = lax[y - 1] | lax[y] | lax[y + 1]
        # Of the strokes that begin near the margin, the one that reaches
        # furthest: at 200 a speck before the rule's pale end is dark too,
        # and the first stroke was the speck's, 2 px, on the stand-ins of
        # folios 165 and 175.
        d = np.diff(np.concatenate(([0], u[lo:].astype(np.int8), [0])))
        a, b = np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]
        k = a < x0 + 40 - lo
        if not k.any():
            continue
        i = int(np.argmax(np.where(k, b, -1)))
        s, n = lo + int(a[i]), int(b[i] - a[i])
        reach = s + n - x0
        if not (195 <= reach <= 260):
            continue
        d3 = dark[y - 1] | dark[y] | dark[y + 1]
        tail = d3[s + n + 30:max(s + n + 30, x1 - 25)]
        rest_of = int(tail.sum())
        rest = 0
        if rest_of:
            d = np.diff(np.concatenate(([0], (tail > 0).astype(np.int8), [0])))
            a, b = np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]
            rest = int((b - a).max()) if a.size else 0
        if rest > 12 or rest_of > 30:
            continue
        above = int(dark[y - 14:y - 4, x0:x0 + reach].sum())
        below = int(dark[y + 5:y + 15, x0:x0 + reach].sum())
        if above > ISOLATION or below > ISOLATION:
            continue
        out.append((y, s, n, reach, int(lax[y, x0:x0 + reach].sum())))
    return out


def _pale_rule(norm, dark, x0, x1):
    """(y, length, reach) of a rule the strict search misses, or None.

    The rows that see one rule, three together, come in a run: of each run
    the row with the most ink of its own; of the runs, the reach nearest the
    rule's 213 px, as above."""
    runs = []
    for c in _pale_candidates(norm, dark, x0, x1):
        if runs and c[0] - runs[-1][-1][0] <= 3:
            runs[-1].append(c)
        else:
            runs.append([c])
    best = None
    for r in runs:
        c = max(r, key=lambda c: c[4])
        if best is None or abs(c[3] - 213) < abs(best[3] - 213):
            best = c
    return (best[0], best[2], best[3]) if best else None


def ordinate(leaf, verbose=False):
    """Typeset ordinate of the rule, in mm from the edge of the paper."""
    f = find_rule(leaf, verbose)
    if f is None:
        return None
    norm, gm, ang = PG.prepared_img(leaf)
    gm2, span = PG.text_region(gm)
    fl = PG.lines_of(gm2)
    # Fallback mask: gm bounded to the text column. text_region sometimes
    # erases the folio (leaf 42).
    _sec = gm.copy()
    if span:
        _sec[:, :max(0, span[0] - 12)] = 0
        _sec[:, min(_sec.shape[1], span[1] + 13):] = 0
    f0 = PG.folio_line(gm2, fl, _sec)
    if f0:
        fl.insert(0, f0)
    if not fl:
        return None
    first_one = fl[1]['y0'] if f0 else fl[0]['y0']
    # CAUTION: the computation assumes that the first line found is the
    # first line of the BODY, the one that falls at \VUmargeSup. If the page
    # opens on a section heading (folio 11), that line is lower, and the
    # white space preceding it in the composition must be added.
    # We report it rather than return a false figure in silence.
    first_width = fl[1]['x1'] - fl[1]['x0'] if f0 else fl[0]['x1'] - fl[0]['x0']
    full = max(l['x1'] - l['x0'] for l in fl)
    suspect = first_width < 0.45 * full
    o = VU_TOP_MARGIN_MM + (f[0] - first_one) * PG.PX2MM
    return (o, suspect)


# --- why a rule is not found, 7 December 2026 ------------------------
#
# « RULE NOT FOUND » SAID NOTHING OF WHICH TEST FAILED. On the Mac's whole
# scan, find_rule returns None on sixteen leaves, 47 and 143 to 199, all
# rectos (the docstring above records five earlier causes, each found by
# looking). Leaf 199's rule, 212 px, was found here once: the
# comment on RULE_LENGTH says so, and folio 195's 107.74 mm came from it.
# The code has not changed since (the passage into English renamed, the
# AST proved the same), and the cache shows the text column's left edge
# right on all sixteen. The photographed spreads show a rule on every one of
# them. What is left is the scan's pixels, which are not in the container, so
# the reason has to be printed where the pages are.
#
# why() measures every row whose margin window starts a stroke, as
# find_rule does, and prints the rows that look like a rule: ink near the
# margin, little ink in the rest of the column. For each run of such rows
# it gives each of find_rule's tests and the verdict:
#   n       the continuous run from the margin, after the 7 px closing;
#   ink     the dark pixels in the rule's 280 px, whether continuous or not;
#   n@200   the run at a laxer darkness (norm < 200), for a pale stroke;
#   union   the run over the rows of the cluster OR-ed, for a stroke the
#           deskew left one row higher at one end than the other;
#   rest, rest_of  the remainder tests.
# It repeats find_rule's tests rather than sharing them: the detector does
# not move until the scan shows what to move [it showed it the same day:
# see « the pale rule » above, which runs where these tests find nothing,
# and which why() reports after them]. It calls find_rule as well
# and says if the two disagree. On 189 stand-in leaves made from the
# photographed spreads (not the scan) they agree on every one.
#
#     python3 tools/rule.py --why 47 143 149 163 165 167 169 171 173 175 \
#                                 177 179 187 189 191 199

def why(leaf):
    """Print the rule-like rows of a leaf and the test each one fails."""
    norm, gm, ang = PG.prepared_img(leaf)
    H, W = norm.shape
    raw = (norm < 185).astype(np.uint8)
    dark = cv2.morphologyEx(raw, cv2.MORPH_CLOSE, np.ones((1, 7), np.uint8))
    lax = cv2.morphologyEx((norm < 200).astype(np.uint8), cv2.MORPH_CLOSE,
                           np.ones((1, 7), np.uint8))
    gm2, span = PG.text_region(gm)
    if span is None:
        print('  no text column (text_region): find_rule gives up here')
        return
    x0 = span[0]
    print('  skew %.2f deg, column %d-%d px, image %dx%d'
          % (ang, span[0], span[1], W, H))

    def run(row, s):
        k = 0
        while s + k < W and row[s + k]:
            k += 1
        return k

    rows = []
    for y in range(int(0.10 * H), int(0.95 * H)):
        line = dark[y]
        nz = np.nonzero(line[max(0, x0 - 15):x0 + 40])[0]
        if nz.size == 0:
            continue
        s = max(0, x0 - 15) + int(nz[0])
        ink = int(raw[y, s:s + 280].sum())
        n = run(line, s)
        tail = line[s + 310:max(s + 310, span[1] - 25)]
        # find_rule's remainder starts at s + n + 30, before s + 310 for any
        # n it accepts: a row it could keep never fails this filter
        if max(ink, n) < 60 or tail.sum() > 60:
            continue                      # nothing like a rule on this row
        t = line[s + n + 30:max(s + n + 30, span[1] - 25)]
        rest_of = int(t.sum())
        rest = 0
        if rest_of:
            d = np.diff(np.concatenate(([0], (t > 0).astype(np.int8), [0])))
            a, b = np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]
            rest = int((b - a).max()) if a.size else 0
        rows.append((y, s, n, ink, run(lax[y], s), rest, rest_of))
    if not rows:
        print('  no row with 60 dark px in the rule\'s place and a clean '
              'column: the stroke is paler than norm < 185 throughout')
    clusters = []
    for r in rows:
        if clusters and r[0] - clusters[-1][-1][0] <= 2:
            clusters[-1].append(r)
        else:
            clusters.append([r])
    chosen = None
    for c in clusters:
        y0, y1 = c[0][0], c[-1][0]
        best = max(c, key=lambda r: r[2])
        s = best[1]
        union = run(dark[max(0, y0 - 1):y1 + 2].max(axis=0), s)
        verdict = []
        if not (195 <= best[2] <= 260):
            verdict.append('length %d not in 195-260' % best[2])
        if best[5] > 12 or best[6] > 30:
            verdict.append('remainder %d/%d over 12/30' % (best[5], best[6]))
        ok = [r for r in c if 195 <= r[2] <= 260 and r[5] <= 12 and r[6] <= 30]
        if ok:
            cand = min(ok, key=lambda r: abs(r[2] - 213))
            if chosen is None or abs(cand[2] - 213) < abs(chosen[1] - 213):
                chosen = (cand[0], cand[2])
        # a line of text near the margin is short and has ink further on: shown
        # only what could be a rule, long by one measure or alone on its row
        if not ok and max(best[2], best[4], union) < 80 and \
                not (best[3] >= 80 and best[6] <= 10):
            continue
        print('  y %4d-%-4d from x %4d (margin %+d): n %3d, ink %3d, n@200 %3d, '
              'union %3d, rest %2d/%3d -> %s'
              % (y0, y1, s, s - x0, best[2], best[3], best[4], union,
                 best[5], best[6], 'PASSES' if ok else '; '.join(verdict)))
    f = find_rule(leaf, how=True)
    strict = f[:2] if f and f[2] == 185 else None
    if (strict is None) != (chosen is None) or \
            (strict and chosen and strict[0] != chosen[0]):
        print('  *** why() and find_rule disagree: %s against %s ***'
              % (chosen, strict))
    elif strict:
        print('  find_rule: rule at y %d, %d px' % strict)
        return
    else:
        print('  find_rule, at norm < 185: rule not found')
    # the pale search, which runs only where the strict one found nothing
    runs = []
    for c in _pale_candidates(norm, dark, x0, span[1]):
        if runs and c[0] - runs[-1][-1][0] <= 3:
            runs[-1].append(c)
        else:
            runs.append([c])
    for r in runs:
        c = max(r, key=lambda c: c[4])
        print('  pale: y %4d-%-4d from x %4d (margin %+d): length %3d, reach '
              '%3d, own row %3d px dark' % (r[0][0], r[-1][0], c[1], c[1] - x0,
                                            c[2], c[3], c[4]))
    if f:
        print('  find_rule, at norm < %d: rule at y %d, %d px' % (PALE, f[0], f[1]))
        return
    print('  find_rule, at norm < %d: rule not found' % PALE)
    # Nothing either way: what the white between the bands holds. For each
    # gap of 40 px or more, the row with the most ink at norm < 215 in the
    # rule's place, and at 185, 200 and 215 where its ink begins (from the
    # column's edge), how far it runs from there, and how much there is.
    bands = PG.lines_of(gm2)
    for a, b in zip(bands, bands[1:]):
        if b['y0'] - a['y1'] < 40 or a['y1'] < 0.10 * H:
            continue
        zone = norm[a['y1'] + 3:b['y0'] - 2, max(0, x0 - 15):x0 + 300]
        if not zone.size:
            continue
        y = a['y1'] + 3 + int((zone < 215).sum(axis=1).argmax())
        out = []
        for t in (185, 200, 215):
            row = cv2.morphologyEx((norm[y:y + 1] < t).astype(np.uint8),
                                   cv2.MORPH_CLOSE, np.ones((1, 7), np.uint8))[0]
            nz = np.nonzero(row[max(0, x0 - 15):x0 + 300])[0]
            if nz.size == 0:
                out.append('%d: none' % t)
                continue
            st = max(0, x0 - 15) + int(nz[0])
            out.append('%d: from %+d, run %d, %d px' % (
                t, st - x0, run(row, st), int(row[x0:x0 + 300].sum())))
        print('  white %d-%d, row %d (min norm %d): %s'
              % (a['y1'], b['y0'], y, int(norm[y, x0:x0 + 300].min()),
                 '; '.join(out)))


if __name__ == '__main__':
    if sys.argv[1:2] == ['--why']:
        for a in sys.argv[2:]:
            print('leaf %d (folio %d):' % (int(a), int(a) - 4))
            why(int(a))
        sys.exit(0)
    for a in sys.argv[1:]:
        n = int(a)
        print('leaf %d (folio %d):' % (n, n - 4))
        r = ordinate(n, verbose=True)
        if r is None:
            print('  rule not found')
        else:
            o, suspect = r
            print('  ordinate of \\VUnotes: %.2f mm%s' % (
                o, '   *** the page opens on a title: add the white space '
                   'that precedes it ***' if suspect else ''))
