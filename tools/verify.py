#!/usr/bin/env python3
"""VERIFY: WHAT CLAUDE.md ASKS BEFORE A PUSH, IN ONE RUN, HELD TO THE
FIGURES IT WRITES DOWN.

    make -f build.mk all        # the volume, then the page and its forms
    make -f build.mk verify     # this, after the volume is up to date

Until now the checks were nine commands typed by hand and read by eye,
against figures written in CLAUDE.md -- and a number written by hand in a
second place is a number that will be wrong there (CLAUDE.md, under § 32).
This runs them all and COMPARES; it exits non-zero on any difference.

  1. the produced files: index.html, gramatiko.md, chapitri/, temi/ and
     afixi/ are regenerated, and any file that changes, appears or goes
     was stale or edited by hand -- it is left regenerated, for git diff;
  2. the generators' figures against CLAUDE.md's five « python3 tools/… »
     lines, and temi/index.md's unnumbered count against the rule « THE
     BOOK NUMBERS LESS THAN HALF OF ITSELF »;
  3. the witnesses, their count against CLAUDE.md and README.md;
  4. PDF/A-1a by veraPDF (tools/verapdf.sh): not checked is a failure;
  5. the twelve checks, each held to what CLAUDE.md expects of it -- check
     4 speaks once, at folio 174's « sen / fingro »; with the scan, check
     10 at folio 136 only and check 11 on 7 pages under 3.8 mm. Without
     the scan checks 8 to 12 raise, as in every container since the
     journal's « Folios 82 and 98 »: that is said, « 1 to 7; 8 to 12
     raise without the scan », and is NOT counted a failure, nor a pass.

The interpreters: $PYTHON (python3) for the tools, $CHECKS_PYTHON for
tools/checks.py, which needs OpenCV (cv2) even for checks 1 to 7 -- an
interpreter without it is reported NOT RUN, a failure.

The branch « with the scan » of step 5 has not been run: no container has
had the scan since this file was written (6 December 2026).
"""
import glob, hashlib, os, re, subprocess, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PYTHON = os.environ.get('PYTHON') or sys.executable
CHECKS_PYTHON = os.environ.get('CHECKS_PYTHON') or PYTHON
GENERATED = ['index.html', 'gramatiko.md', 'chapitri', 'temi', 'afixi']
GENERATORS = ['html', 'machine_readable', 'temi', 'afixi']
SCAN = os.path.join(R, 'scan', 'pages', 'f0001.jpg')
ANSI = re.compile(r'\x1b\[[0-9;]*m')

failures, unchecked = [], []


def ok(msg):
    print('  OK      ' + msg)


def ko(msg):
    failures.append(msg)
    print('  FAILED  ' + msg)


def not_checked(msg):
    unchecked.append(msg)
    print('  NOT CHECKED  ' + msg)


def run(argv, env=None):
    p = subprocess.run(argv, cwd=R, capture_output=True, text=True, env=env)
    return p.returncode, p.stdout + p.stderr


def read(path):
    with open(os.path.join(R, path), encoding='utf-8') as fh:
        return fh.read()


def snapshot():
    files = {}
    for g in GENERATED:
        p = os.path.join(R, g)
        paths = [p] if os.path.isfile(p) else glob.glob(os.path.join(p, '**', '*'), recursive=True)
        for f in paths:
            if os.path.isfile(f):
                with open(f, 'rb') as fh:
                    files[os.path.relpath(f, R)] = hashlib.sha256(fh.read()).hexdigest()
    return files


def figure(pattern, text, what):
    m = re.search(pattern, text, re.M)
    if not m:
        raise LookupError('%s: « %s » not found in its output' % (what, pattern))
    return int(m.group(1).replace(',', ''))


# ---------------------------------------------------------------------
print('=== The produced files, regenerated ===')
before = snapshot()
out = {}
for g in GENERATORS:
    code, out[g] = run([PYTHON, 'tools/%s.py' % g])
    if code:
        ko('tools/%s.py exits %d:\n%s' % (g, code, out[g][-2000:]))
after = snapshot()
changed = sorted(f for f in before.keys() & after.keys() if before[f] != after[f])
added = sorted(after.keys() - before.keys())
gone = sorted(before.keys() - after.keys())
if changed or added or gone:
    ko('stale or edited by hand, now regenerated (see git status): %s'
       % '; '.join(x for x in ('changed ' + ', '.join(changed) if changed else '',
                               'new ' + ', '.join(added) if added else '',
                               'removed ' + ', '.join(gone) if gone else '') if x))
else:
    ok('%d files, identical to what the transcription gives' % len(after))

# ---------------------------------------------------------------------
print('\n=== The figures, against CLAUDE.md ===')
claude, readme = read('CLAUDE.md'), read('README.md')
written = dict(re.findall(r'^ +python3 tools/(\w+)\.py +# (.*)$', claude, re.M))
code, out['witnesses'] = run([PYTHON, 'tools/witnesses.py'])
try:
    h, m, t, a, w = (out[k] for k in ('html', 'machine_readable', 'temi', 'afixi', 'witnesses'))
    given = {
        'html': '%d anchors, %d paragraphs, %d notes' % (
            figure(r'^anchors +(\d+) identifiers', h, 'html.py'),
            figure(r'^paragraphs +(\d+)$', h, 'html.py'),
            figure(r'^notes +(\d+) ', h, 'html.py')),
        'machine_readable': '%d chapters, %d blocks, %s bytes' % (
            figure(r'^ +(\d+) chapters, \d+ blocks', m, 'machine_readable.py'),
            figure(r'chapters, (\d+) blocks', m, 'machine_readable.py'),
            '{:,}'.format(figure(r'^ +gramatiko\.md +([\d,]+) bytes', m, 'machine_readable.py'))),
        'temi': '%d topics over %d blocks, %s bytes' % (
            figure(r'^ +(\d+) topic files', t, 'temi.py'),
            figure(r'^ +(\d+) blocks over', t, 'temi.py'),
            '{:,}'.format(figure(r'topic files \+ index, ([\d,]+) bytes', t, 'temi.py'))),
        'afixi': '%d affixes (%d + %d + %d), %s bytes' % (
            figure(r'^ +(\d+) afixi,', a, 'afixi.py'),
            figure(r'^ +(\d+) sufixo$', a, 'afixi.py'),
            figure(r'^ +(\d+) prefixo$', a, 'afixi.py'),
            figure(r'^ +(\d+) prefixo teknikala$', a, 'afixi.py'),
            '{:,}'.format(figure(r'afixi, ([\d,]+) bytes', a, 'afixi.py'))),
        'witnesses': '%d witnesses, exits non-zero if one is lost' % (
            figure(r'^(\d+) witnesses checked', w, 'witnesses.py')),
    }
except LookupError as e:
    ko(str(e))
    given = {}
for tool, g in given.items():
    if tool not in written:
        ko('CLAUDE.md has no « python3 tools/%s.py # … » line; the tool gives « %s »' % (tool, g))
    elif written[tool] != g:
        ko('tools/%s.py: CLAUDE.md says « %s », the tool gives « %s »' % (tool, written[tool], g))
    else:
        ok('tools/%s.py: %s' % (tool, g))
if 'witnesses' in given:
    n = given['witnesses'].split()[0]
    m = re.search(r'It checks \*\*(\d+)\*\* witnesses\.', readme)
    if not m or m.group(1) != n:
        ko('README.md says « It checks **%s** witnesses. », the tool counts %s'
           % (m.group(1) if m else '?', n))
    else:
        ok('README.md: %s witnesses' % n)

index = read('temi/index.md')
m = re.search(r'numerizas (\d+) paragrafi.*?: ([\d,]+) bloki, ([\d,]+) signi, ne portas numero, '
              r'e (\d+) chapitri', index, re.S)
says = re.search(r'(\d+)\s+paragraphs\s+carry\s+a\s+number;\s+([\d,]+)\s+blocks\s+and\s+'
                 r'([\d,]+)\s+characters\s+carry\s+none.*?(\d+)\s+of\s+the\s+(\d+)\s+chapters',
                 claude, re.S)   # the sentence wraps where it will
if not m or not says:
    ko('the unnumbered count not found in %s' % ('temi/index.md' if not m else 'CLAUDE.md'))
else:
    gives = m.groups() + (str(figure(r'^ +(\d+) chapters,', out['machine_readable'], 'machine_readable.py')),)
    text = '%s paragraphs carry a number; %s blocks and %s characters carry none; %s of the %s chapters'
    if says.groups() != gives:
        ko('CLAUDE.md says « %s », temi/index.md and machine_readable.py give « %s »'
           % (text % says.groups(), text % gives))
    else:
        ok('CLAUDE.md: ' + text % gives + ' have no number')

# ---------------------------------------------------------------------
print('\n=== The witnesses ===')
if code:
    ko('tools/witnesses.py exits %d:\n%s' % (code, out['witnesses']))
else:
    ok(out['witnesses'].strip().replace('\n', ' -- '))

# ---------------------------------------------------------------------
print('\n=== PDF/A-1a, by veraPDF ===')
code, v = run(['sh', 'tools/verapdf.sh', 'gramatiko.pdf'])
v = v.strip()
if code == 0:
    ok(v.splitlines()[0] if v else 'PASS')
elif code == 2:
    ko('NOT CHECKED, which is not a pass: ' + v)
else:
    ko(v[-2000:] or 'veraPDF exits %d' % code)

# ---------------------------------------------------------------------
print('\n=== The twelve checks (%s) ===' % CHECKS_PYTHON)
code, c = run([CHECKS_PYTHON, 'tools/checks.py'])
c = ANSI.sub('', c)
sections = {}
for s in re.split(r'^=== Check ', c, flags=re.M)[1:]:
    n = int(s.split()[0])
    sections[n] = [l.strip()[len('FAILED'):].strip() for l in s.splitlines()
                   if l.strip().startswith('FAILED')]
if not c.startswith('Transcription:') or sorted(sections) != list(range(1, 13)):
    ko('tools/checks.py NOT RUN under %s (set CHECKS_PYTHON to an interpreter '
       'with cv2):\n%s' % (CHECKS_PYTHON, c[-1500:]))
else:
    for n in (1, 2, 3, 5, 6, 7):
        if sections[n]:
            ko('check %d: %s' % (n, ' | '.join(sections[n])))
    if len(sections[4]) == 1 and re.match(r'folio 174 line \d+: \\nl between « sen » and « fingro »',
                                          sections[4][0]):
        ok('check 4 speaks once, at folio 174 « sen / fingro », the false alarm')
    else:
        ko('check 4: expected folio 174 « sen / fingro » alone, has: %s' % ' | '.join(sections[4]))
    if not [n for n in (1, 2, 3, 5, 6, 7) if sections[n]]:
        ok('checks 1, 2, 3, 5, 6, 7 pass')
    raised = [n for n in range(8, 13)
              if [f for f in sections[n] if f.startswith('the check raised an exception')]]
    if not os.path.exists(SCAN):
        if raised == list(range(8, 13)):
            not_checked('1 to 7; 8 to 12 raise without the scan (scan/pages/ absent)')
        else:
            ko('without the scan checks 8 to 12 should raise; these did not: %s'
               % ', '.join(str(n) for n in range(8, 13) if n not in raised))
    else:
        for n in (8, 9, 12):
            if sections[n]:
                ko('check %d: %s' % (n, ' | '.join(sections[n])))
            else:
                ok('check %d passes' % n)
        if sections[10] and all(f.startswith('folio 136') for f in sections[10]):
            ok('check 10 flags folio 136 alone, the false alarm')
        else:
            ko('check 10: expected folio 136 alone, has: %s' % (' | '.join(sections[10]) or 'nothing'))
        drift = [float(x) for f in sections[11]
                 for x in re.findall(r'vertical drift of \d+ px \(([\d.]+) mm\)', f)]
        if len(sections[11]) == 7 and len(drift) == 7 and max(drift) < 3.8:
            ok('check 11 fails on 7 pages, all under 3.8 mm (worst %.2f mm)' % max(drift))
        else:
            ko('check 11: expected 7 pages under 3.8 mm, has %d: %s'
               % (len(sections[11]), ' | '.join(sections[11])))

# ---------------------------------------------------------------------
print()
if failures:
    print('verify: %d FAILURE(S).' % len(failures))
else:
    print('verify: nothing differs from what CLAUDE.md writes down.')
for u in unchecked:
    print('verify: NOT CHECKED -- ' + u)
sys.exit(1 if failures else 0)
