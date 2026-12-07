#!/usr/bin/env python3
"""Sets the ordinate of the note block against that of the facsimile.

The ordinate passed to \\VUnotes is first estimated from the RULE, surveyed
by tools/rule.py. The rule is a pale 0.4 pt stroke: according to the
threshold and the closing used, one lands on its first dark row or on its
middle, and the whole block shifts by 1 to 3 mm. Measured on the composed
pages: the gap between notes and body ran from -26 to +33 px from one page
to another. It is therefore not an error of formula, but the noise of the
rule survey, page by page.

We correct it on what measures well: the BASELINES of the notes. The mean
gap between the composed notes and the facsimile's notes, once the body's
gap is taken off, is subtracted from the ordinate.

    python3 tools/align_notes.py            # measures, writes nothing
    python3 tools/align_notes.py --write     # writes
"""
import os, re, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cache
import checks as C

P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PX2MM = 25.4 / 300.0
# Under 4 px (0.34 mm) the correction is below the noise of the division
# into lines: we leave it alone.
THRESHOLD_PX = 4.0


def gaps():
    """{folio: (gap_px, file)} for the pages with measurable notes."""
    pages = C.read_transcription()
    comp = cache.compose(os.path.join(P, 'gramatiko.pdf'), len(pages))
    out = {}
    for i, pg in enumerate(pages, 1):
        fo = pg['folio']
        if not fo.isdigit() or i not in comp:
            continue
        leaf = int(pg['leaf']) if pg['leaf'] else int(fo) + 4
        cl = comp[i]['lines']
        fl = cache.leaf(leaf)['lines']
        if not fl:
            continue
        lg = [l for l in pg['lines'] if l['text']]
        dec = 1 if (fl[0]['x1'] - fl[0]['x0']
                    < 0.25 * max(l['x1'] - l['x0'] for l in fl)) else 0
        if len(cl) == len(fl) and len(lg) + dec == len(fl):
            note = np.array([False] * dec + [bool(l.get('note')) for l in lg])
            body = ~note
            body[:dec] = False
            d = np.array([c['y0'] - a['y0'] for a, c in zip(fl, cl)], float)
        else:
            # THE PAGES WHOSE COUNTS DIFFER, 79 of 230, were never aligned:
            # their notes stood where the rule's survey put them, 1 to 3 mm
            # out. They are paired as check 11 pairs them, on the steps with
            # lines left alone (checks._pair_lines), and each composed band
            # knows its line of the transcription when the composed page has
            # as many bands as the transcription lines.
            c0 = C._folio_band(pg, cl)
            if len(cl) - c0 != len(lg):
                continue
            pairs = C._pair_lines(pg, fl, cl)
            if pairs is None:
                continue
            # (y0, y1) bands, as _page_order reads them: the band dicts
            # raised KeyError on a page with an absolute line.
            order = C._page_order(pg, lg, [(l['y0'], l['y1']) for l in cl[c0:]])
            note = np.array([bool(order[c - c0].get('note')) for _, c in pairs])
            body = ~note
            d = np.array([cl[c]['y0'] - fl[a]['y0'] for a, c in pairs], float)
        if note.sum() < 3 or body.sum() < 3:
            continue
        out[fo] = (float(d[note].mean() - d[body].mean()), pg['fichier'])
    return out


def apply_at(write_out=False):
    n = 0
    for folio, (e, file_path) in sorted(gaps().items(), key=lambda t: int(t[0])):
        mark = '' if abs(e) < THRESHOLD_PX else '  <-- to set'
        print('folio %-4s notes/body gap %+6.1f px = %+5.2f mm%s'
              % (folio, e, e * PX2MM, mark))
        if abs(e) < THRESHOLD_PX or not write_out:
            continue
        fp = os.path.join(P, 'content', file_path)
        src = open(fp, encoding='utf-8').read()
        # The search stays on its page. It ran on, by « .*? », to the next
        # \\VUnotes whose ordinate is a bare figure: folio 16's is
        # \\VUcorrige{108.07mm}{111.58mm}, by ruling, and the first run on the
        # pages paired with lines left alone (7 December 2026) rewrote folio
        # 17's notes with folio 16's gap. Caught on the diff, undone.
        m = re.search(r'(\\begin\{VUpage\}(?:\[[^\]]*\])?\{%s\}'
                      r'(?:(?!\\end\{VUpage\}).)*?'
                      r'\\VUnotes\{)([0-9.]+)mm(\})' % re.escape(folio),
                      src, re.S)
        if not m:
            print('        (no \\VUnotes with a bare ordinate on this page)')
            continue
        fresh = float(m.group(2)) - e * PX2MM
        src = src[:m.start(2)] + ('%.2f' % fresh) + src[m.end(2):]
        open(fp, 'w', encoding='utf-8').write(src)
        print('        %s mm -> %.2f mm' % (m.group(2), fresh))
        n += 1
    if write_out:
        print('%d page(s) aligned; recompile and re-run to converge.' % n)


if __name__ == '__main__':
    apply_at('--write' in sys.argv)
