# Working notes

This file says how we work on this repository. The *what* is in
`README.md`, which is the project's documentation; we do not repeat it
here, we point at it.

## Branches and pull requests

**The project lives on `main`**, which is the default branch.

We never write to `main` directly. We work on a branch, and bring it in
through a **pull request whose base is `main`**, opened as a draft. A
branch always starts again from the current `main`:

    git fetch origin main
    git checkout -B <branch> origin/main

**A branch is named after its subject**, in English, in lower case, the
words joined by hyphens: `claude/working-notes`,
`claude/check-labels`, `claude/leaves-15-20`. No session identifier, no
random suffix — a name like that says nothing six months later, and it
lies the moment the branch serves something other than what it was
opened for. The `claude/` prefix stays: it says who held the pen.

A merged pull request is finished: it cannot carry a sequel. The next
piece of work starts again from `main`, and it is a new pull request.

## What we check before pushing

All of it is two commands:

    make -f build.mk all      # the volume, then the page and its machine-readable forms
    make -f build.mk verify   # everything below, held to the figures below

`tools/verify.py` takes what it expects from THIS FILE -- the five
« python3 tools/… » lines below, and the counts under « THE BOOK NUMBERS
LESS THAN HALF OF ITSELF » -- and from README.md's witness count, and
exits non-zero on any difference: a figure that moves is written here in
the same commit, or verify says so. It regenerates the produced files and
fails if one changed, being stale or edited by hand. It fails if veraPDF
could not run, and it says « 1 to 7; 8 to 12 raise without the scan,
NOT CHECKED » without counting that a pass. `tools/checks.py` needs
OpenCV (cv2), even for checks 1 to 7; where the `python3` that has pypdf
lacks it, name another interpreter:
`make -f build.mk verify CHECKS_PYTHON=/usr/bin/python3.12`.

What it runs, each of which runs alone too. The volume compiles, always,
and the twelve checks run against it:

    make -f build.mk          # gramatiko.pdf, its word spaces, its tags, PDF/A-1a (pypdf)
    make -f build.mk validate # PDF/A-1a, by veraPDF
    make -f build.mk checks   # the twelve checks

One of them is expected to speak [two until 6 December 2026: check 11
failed on 5 pages, all under 3.8 mm -- folios 22, 131, 147, 176 and
183, the worst 3.77 mm -- until four were set on their measured whites
and leading and the fifth found a weld of the detection: see the
journal, « Check 11's five pages, 6 December 2026 »] [none, check 4's
false alarm below aside, since 7 December 2026: check 10 at folio 136
was the one, until it read the « = » the line detector leaves out --
see the journal, « Check 10 reads the ink the mask leaves out »], and a
second figure that moves without a reason is a defect, not a detail:

* **check 11 (carding)** passes -- on 6 December 2026 its worst drift
  was 14 px (1.19 mm), folio 63, within its tolerance [over the 151
  pages whose line counts agree; on 7 December 2026 it measured the
  others too, paired with lines left alone, 220 pages and 70 of them so:
  24 failed, and were set on their measures -- whites, three leadings,
  note ordinates -- or found the detection's; the worst is folio 63's
  14 px still. See the journal, « Check 11 on the pages whose counts
  differ »; and later that day the notes' leading went to its measured
  7.88 pt, eight carded note blocks to their own and folio 119's body to
  10.45 pt: the worst is 13.5 px (1.14 mm), folio 32, and no page's note
  lines stray past 10 px, where 23 did. See the journal, « The notes'
  leading, on the baselines ». [Not so: the measure took a single note
  line's median with its body's last line, and folios 12 and 172 stood
  20 px off -- folio 12's rule cut « Angla give » -- seen on the Mac's
  run of the whole scan that night. Check 11 now smooths the body and
  the notes apart, six pages with one or two note lines are set on the
  scan and the spread, and the worst is still 13.5 px, folio 32; note
  lines past 10 px: folios 82 and 162, 12 and 13.5. See the journal,
  « One or two note lines ».]];
* **check 10** passes -- with one NOTE more than it had, folio 136:
  « -3 px on the scan's ink, as composed (+10) » [it flagged folio 136
  until 7 December 2026, a false alarm: measured on the photographed
  spread on 5 December, the first line is flush, as composed, and the
  detector misses the « = » that opens it. Not pale: on the scan its two
  bars are 39 x 4 and 38 x 4 px, darkest 0. Where the facsimile's first
  line stands further in than composed, check 10 now reads the gap again
  on the scan's image; on the Mac's run of that day nothing else in it
  moved, 0 failures and 254 notes. See the journal, « Check 10 reads the
  ink the mask leaves out »].

**Checks 8 to 12 compare the PDF with the scan, and without it they raise
at once.** The two figures above were first written when the checks still
opened `main.pdf`, a file the build never made, and were not seen again
until 6 December 2026, when the commissioner ran checks 8 to 12 on the
whole scan, on their Mac: check 11 then said 7 pages, two of them over
3.8 mm, check 10 spoke on seven more lines and check 12 on two pages. One
was the volume's -- folio 130's notes stood 4.7 mm high, corrected -- and
the rest the detectors', corrected in `tools/checks.py`: see the journal,
« Checks 8 to 12 against the scan, 6 December 2026 ». A run without the
scan compares checks 1 to 7 only -- say « 1 to 7; 8 to 12 raise without
the scan », never « the checks », which the journal wrote 29 times for
that and has bracketed. With `scan/cache` and not the pages, checks 9 to
12 run, but 10 and 12 cannot look for a fold or a speck in the margin on
the page's image: they accuse folios 29, 79, 161 and 171, and their
figures are not the ones above -- `verify` says NOT CHECKED. [`scan/cache`
is in the repository since 6 December 2026, so a container has it: there,
say « 1 to 7; 8 raises without the scan's pages, 9 to 12 not held to the
figures », as `verify` does. And check 12 accuses folios 35 and 48
besides, whose left edges `_core_x0()` measures on the page's image: the
container that wrote « 29, 79, 161 and 171 » held five leaves of the scan,
39 and 52 among them; one with none gives check 12 five failures, not three.
See the journal, « Why the rule is not found ».] [And check 10 folio 136
besides, since 7 December 2026: it reads that page's « = » on the image
too.] And check 4
speaks once, at folio 174's « sen / fingro », a false alarm: the note
sets « sen fingro » against « senfingro » (README.md, under the checks).

Then the page and its machine-readable forms, which come from the
transcription and from nothing else:

    python3 tools/html.py             # 868 anchors, 1230 paragraphs, 412 notes
    python3 tools/machine_readable.py # 49 chapters, 1730 blocks, 495,561 bytes
    python3 tools/temi.py             # 9 topics over 1668 blocks, 179,053 bytes
    python3 tools/afixi.py            # 65 affixes (43 + 19 + 3), 133,636 bytes
    python3 tools/witnesses.py        # 425 witnesses, exits non-zero if one is lost

**THE FIGURES ABOVE HAVE MOVED THIRTY-NINE TIMES. THE FIRST TIME:** `gramatiko.md` gave
492,417 bytes and `temi/` 171,327 — the line here said 171,328, off by one
since it was written. A word broken across a line of the facsimile comes
back as two runs, the transcription reopening the emphasis on the second
half, so « maledukita » was `<i>male</i><i>dukita</i>`. The page is right
either way, two touching italic runs drawing as one; **the Markdown was
not**: it became « male\*\*dukita\* », which is unmatched markup and an
unreadable word for whoever reads the `.md` rather than the page.
MEASURED: 127 such words, 40 of them in SUFIXI — ama|bas, deses|timo,
male|dukita, paro|ladar, pik|turo, skul|tata. `as_markdown()` now joins two
runs of the SAME tag with nothing between them, which is invisible because
they already drew as one, and the space is what tells this apart from two
separate emphasised words. 124 of the 127 are joined; the other 3 are
text-plus-bold across a folio mark, which is well-formed already.

**And `temi/kondicionalo.md` went from 20 blocks to 21 by that alone** — the
recovered block is a note in which « kondicionalo » had been split, so no
search for it could ever have found it. A topic file is only as complete as
the text it searches.

**THE SECOND TIME, two notes came back.** On folios 82 and 98 note (1) was
chained to note (2) by a `\nl`, the fault the journal records at folios
59–63, 74, 93, 101, 104 and 106. In the PDF note (1) was justified across the measure and note (2)
lost its indent; on the page, `html.py` read « (1) … (2) … » as one note,
so each call (2) pointed at nothing and each note (2) sat under the call
(1). Separated: 410 → 412 notes, 857 → 859 anchors, 1690 → 1692 blocks,
491,595 → 491,601 bytes, and `temi.py` searches 1643 blocks where it
searched 1641; no topic file changes.

**AND THE VOLUME HAD NOT COMPILED SINCE 23a3d74.** That commit moved
`ornamenti/` to `ornaments/` and renamed two plates, and the four
`\includegraphics` kept the old names; `gramatiko.pdf` was the build of
16 August. Repointed, the volume compiles again, and is pixel-identical
to that build, rendered at 100 dpi, on 234 of its 236 pages: the other
two are folios 82 and 98.

**THE THIRD TIME, two misreadings of the facsimile.** Folio 12 reads
« ma **a**, **e** recevas », transcribed « ma **a** e recevas »; folio 100
reads « ∛2 = radiko tria di du », transcribed « 3/2 », a fraction.
491,601 → 491,607 bytes: five for « , **e** », one because « ∛ » is three
bytes where « / » was one. Nothing else moves: no topic, no affix, no
anchor, and the PDF differs from the previous build on those two pages
only, each in the one line — in its pixels and in its text.

**THE FOURTH TIME, the exponents.** The Markdown kept the text of
`<sup>` and lost its raising: « 1,000,000² » read « 1,000,0002 », « 2³ »
« 23 ». The 14 numeric superscripts, all exponents, are now Unicode
superscript digits; the 179 letter ones (« 1ro », « 2e ») stay flat.
491,607 → 491,618 bytes. And seven of the fourteen are in a table the
Markdown does not carry at all: it keeps headings, paragraphs and notes,
and drops the 8 tables and 13 centred lines of the page — the pronouns of
folio 32 and the passive of folio 50 among them. Recorded in the journal;
corrected the thirtieth time.

**THE FIFTH TIME, the Spanish accents, set by decision.** Nine Spanish
words the transcription reads without their accents, as the volume very
probably prints them — « acuatico », « heroina », « habias », « partis »
and five more, folios 12, 158, 208 and 209 — are now set with them, by `\VUcorrige` (see the rule below). One byte each:
491,618 → 491,627 in `gramatiko.md`, 133,039 → 133,040 in `afixi/`
(« heroína », under `-in-`).

**THE SIXTH TIME, the typos ruled on one by one.** On 27 November 2026 the
commissioner went through every typo and irregularity the survey had
recorded, and six typos it had missed. 84 rulings to correct, set by 94
`\VUcorrige` [two of them misreadings, folio 156's « sendar » and
« Ioannes », seen whole on the book on 6 December 2026: the
thirty-fifth time]; 28 recorded « typos » that are not typos — « ciencal », « direte »,
« lon », « solvor », « esor », « specala », « Ofical »… are Ido, or the
book's own usage — their notes corrected; 41 kept as printed. And on the
way, **17 misreadings of the transcription**, corrected in it: « specal »
read « special » eight times, and weights read roman that the page prints
bold on folios 131, 134, 142, 160, 162 and 163 — the survey's bold/roman
calls in part 2 are not to be trusted without enlarging. Then thirteen
foreign words the 1925 print misforms — Spanish « tambien », « bune »,
« alreador », « come si »…, Italian « diffati », « pero », Portuguese
« ja », the title « Grammarie Complète » — each confirmed on the spreads
and ruled corrected. 491,627 → 491,891 bytes in `gramatiko.md`, 171,550 →
171,572 in `temi/`, 133,040 → 133,238 in `afixi/`; anchors, paragraphs,
notes and blocks unchanged. See the journal, « Typos and irregularities
ruled on » and « Foreign words misformed in the print ».

**THE SEVENTH TIME, typos the survey never recorded.** Found by scanning
the transcription — one-off words a letter from a common one, quotation
marks and brackets that close nothing — and each confirmed on the spreads:
« replusas », « voltivo », « komplimenti », « genetivo », « rimarkigez »,
« la sua, Ex, : » and six faulty quotations, all ruled corrected; and one
more misreading, a bracket the transcription had added at folio 63; and
folio 173's second list, « internaciona, dukapa, trifolia », « longhara »,
read roman and printed bold. 491,891 → 491,934 bytes in `gramatiko.md`,
171,572 → 171,591 in `temi/`.
About forty other unclosed quotations were listed in the journal, not
yet checked against the page — checked since: the eighth time.

**THE EIGHTH TIME, the unclosed quotations.** All 44 looked at on the
spreads: none misread; nine run on and close later, seven are the book's
way (one » closing two nested quotations, or a quotation reopened after
an ellipsis), and 28 close nowhere — one already ruled kept (folio 189),
27 ruled corrected by the commissioner, each at the place proposed,
by `\VUcorrige{}{ »}`. 491,934 → 492,069 bytes in `gramatiko.md`, five
bytes a mark; 171,591 → 171,611 in `temi/`, 133,238 → 133,268 in
`afixi/`; anchors, paragraphs, notes and blocks unchanged. See the
journal, « Unclosed quotations checked against the page ».

**THE NINTH TIME, the weights, checked against the spreads.** Folios 12 to
232, every weight in doubt enlarged and measured within its line: the
transcription had misread it on 71 leaves of both parts — bold runs that
took in a roman « o », « Ex. : » or the author's gloss; examples, cited
forms and endings read roman; four italics that are upright — all
corrected in it. Three typos of the print set by `\VUcorrige` (folios 55,
96, 195), and one ruling of 27 November withdrawn: folio 198's endings are
bold in the print, not irregular. 492,069 → 492,453 bytes in
`gramatiko.md`, 171,611 → 171,649 in `temi/`, 133,268 → 133,416 in
`afixi/`; **anchors 859 → 868**: nine time adverbs that are bold now have
one, and the four that a shortened headword would have moved are KEPT by
`KEPT_ADDRESSES` in `tools/html.py` — a weight corrected must not move an
address. The affix headwords are all bold — the commissioner's ruling, on
the book, against what two of them look like on the photographs: see the
journal, « The affix headwords are bold ».

**THE TENTH TIME, rulings looked at again, on the book.** Two anomalies
kept on 27 November are corrected like their kind — folio 189's unclosed
quotation, folio 171's « bisenca.. » — and the book settles four weights
against the survey or the photographs: folio 186's four « -i » and folio
75's « en », « ek » are bold (the second a correction of this pass
reversed); folio 144's « pedi » and folio 141's « -ier » are bold in 1925,
which makes the first a misreading rather than a typo and gives the
second's \VUcorrige its true first argument. 492,453 → 492,481 bytes in
`gramatiko.md`; nothing else moves. See the journal, « Rulings looked at
again, on the book ».

**THE ELEVENTH TIME, two letters.** Folio 24 prints « transkribo » with
one s twice — the book's only two, against seven « transskrib- », each
checked on the spreads — and the commissioner ruled both typos:
« transskribo », by `\VUcorrige`. 492,481 → 492,483 bytes in
`gramatiko.md`. (Folio 181's « filosôfio » → « filozôfio », ruled the same
day, moved no figure: a z for an s; nor did « Iosef », « tante male » and
the four « prizent- » after it.)

**THE TWELFTH TIME, one letter less.** Two new scans for the typos the
first had missed — stems one letter from a much commoner stem, whatever
their count; an adjective in -a before an adverb in -e — found three, each
confirmed on the spreads and ruled corrected: « konstrastus » (folio 200),
« Cigari », « cigari » (44, 167). 492,483 → 492,482 bytes in
`gramatiko.md`. See the journal, « Kontrastus; sigari ».

**THE THIRTEENTH TIME, two full stops**, both seen by the commissioner
and confirmed on the spreads: folio 74's note (1) ends on a comma, and
ends there (folio 75's notes open on a new (1)); folio 207's « ... ke me
ne eroris pri ca punto » closes its section with no stop before the
asterism. Ruled corrected, by `\VUcorrige`. 492,482 → 492,483 bytes in
`gramatiko.md`, the added stop; the other is a comma for a stop.
`temi/index.md`'s unnumbered bytes go 249,417 → 249,418, which makes the
figure under « THE BOOK NUMBERS LESS THAN HALF » true again: it had been
one byte high since the twelfth time. See the journal, « Two full stops ».

**THE FOURTEENTH TIME, 29 spaces**, and not one letter. A note that runs
over to the next page ends its page on `…word%` and resumes overleaf
after `\VUcontinue`; `html.py` stripped the `\VUcontinue` as layout, then
took the space it left behind for the one between the words, and stripped
that too. 29 notes were welded across the page from the first build of
the reading page — « frazotradukenda » (folio 73), « olpovas »,
« quaamas », « lor meamariajo » — and the Markdown with them. Found
when folio 65's note, continued from 64, got the `\VUcontinue` it lacked
and came out « sempreplu ». 492,483 → 492,517 bytes in `gramatiko.md`,
171,649 → 171,661 in `temi/`, 133,416 → 133,424 in `afixi/`; anchors,
paragraphs, notes and blocks unchanged. See the journal, « Page-end lines
that end their note ».

**THE FIFTEENTH TIME, twelve compounds made whole.** The commissioner
ruled nine `\cc` to be the words' own hyphens -- « mondo-linguo »,
« plural-marko » twice, « Ido-pluralo », « Ido-federuro », « frazo-membro »,
« reformo-plano », « kun-junto », « Ido-pronunco » -- and they became
`-\nl`, a misreading of the transcription corrected in it. Then the page
read every `-\nl` as a space, « Ido- pluralo », and had read three
compounds so from the first: « dal Ido- Akademio » (folio 7), « New- York »
and « Che- Fu » (folio 27). `compound_break()` in `tools/html.py`: a
hyphen that is not an emphasis by itself -- `\VUgras{des-}`, a cited
affix, keeps its space -- joins the next line. 492,517 → 492,514 bytes in
`gramatiko.md` (eight hyphens, one space, and « New-** **York »,
« Che-** **Fu » one bold run each), 171,661 → 171,664 in `temi/`; anchors,
paragraphs, notes and blocks unchanged. The PDF: not one pixel; 917 → 908
soft hyphens. See the journal, « Nine hyphens that are the words' own ».

**THE SIXTEENTH TIME, two letters.** Folio 150's note (1) prints
« Nulu inklinesas komprenar : **amar** = *esar amo*, ma komprenas lu kom
*abreviuro* di **am(at)esar.** », where the argument wants « amesar »;
the commissioner ruled it, and the photographed spread confirms the
print, a typo and not a misreading: `\VUcorrige{amar}{amesar}`.
492,514 → 492,516 bytes in `gramatiko.md`, 171,664 → 171,666 in `temi/`,
133,424 → 133,426 in `afixi/`; anchors, paragraphs, notes and blocks
unchanged; one line of one PDF page. See the journal, « Amesar ».

**THE SEVENTEENTH TIME, one accent.** Folio 15 names the letters
« **bé, ce, de, fe, ge, he, ke…** », the first alone with an accent, in
the sentence that gives the French « é » as the vowel's sound and writes
every other name with a plain e. The photographed spread confirms the
print, a typo and not a misreading; the commissioner ruled « be »:
`\VUcorrige{bé}{be}`. 492,516 → 492,515 bytes in `gramatiko.md`, « é »
being two bytes and « e » one; `temi/` and `afixi/` do not quote the passage;
anchors, paragraphs, notes and blocks unchanged; 8 pixels of one PDF page.
See the journal, « Be, ce, de, fe ».

**THE EIGHTEENTH TIME, a group named in brackets.** Folio 188 prints « La
genro ne existas en la grupo (Finno-ugriana), en la Turka. », confirmed
on the spread; the commissioner ruled the name quoted, « la grupo
« Finno-ugriana » », set by two `\VUcorrige`. 492,515 → 492,523 bytes in
`gramatiko.md`: each guillemet is two bytes and its narrow no-break space
three, where each bracket was one. `temi/index.md`'s unnumbered blocks go
249,437 → 249,439, and that figure counts CHARACTERS: `temi.py` sums the
length of the text, not of its UTF-8 -- which is why « bé » → « be »
moved it not at all. `temi/`'s topic files and `afixi/` unchanged;
anchors, paragraphs, notes and blocks unchanged; one line of one PDF page,
re-spaced. See the journal, « The Finno-Ugric group in quotation marks ».

**THE NINETEENTH TIME, one comma.** Folio 191's note (3) mocks « la
ridinda uzo di *vira* / *virina* vice *maskula, femina* », the line
ending at the margin on « vira » with no comma, where the pair it sets
against has one; confirmed on the spread, ruled « vira, virina »:
`\VUcorrige{}{,}`, italic like « maskula, ». 492,523 → 492,524 bytes in
`gramatiko.md`; `temi/index.md`'s unnumbered blocks 249,439 → 249,440
characters; `temi/`'s topics and `afixi/` unchanged; anchors,
paragraphs, notes and blocks unchanged; one line of one PDF page,
re-spaced. See the journal, « Vira, virina ».

**THE TWENTIETH TIME, a grave accent, on its third ruling.** Folio 191
quotes Zamenhof's Esperanto in his substitute spelling, « chi », « ghi »,
and prints « logika sed ankaù tre oportuna ». Ruled « ankaŭ » on 27
November, then kept as printed; now ruled « ankau », as that spelling
writes ŭ: `\VUcorrige{ankaù}{ankau}`, confirmed on the spread.
492,524 → 492,523 bytes in `gramatiko.md`, « ù » being two bytes and
« u » one; `temi/index.md` does not move, counting characters;
`temi/`'s topics and `afixi/` unchanged; anchors, paragraphs, notes and
blocks unchanged; 6 pixels of one PDF page. See the journal, « Ankau ».

**THE TWENTY-FIRST TIME, one comma in a list.** Folio 16 opens on a list
of accented words, « **skribôr; fenêstro, bovîno, malâda, trôno, mêa,
puêri opiniôno** », every word followed by its comma but « puêri ».
Ruled « puêri, opiniôno »: `\VUcorrige{}{,}` in the bold run. A crease of
the photographed page crosses the very place; enlarged eight times, no
comma's head shows under it -- to be confirmed on the scan. [It is
printed: the commissioner's close photograph of the page, 5 December
2026, shows its ink under the crease, as dark as the letters' -- a
misreading, corrected in the transcription, the `\VUcorrige` gone; no
figure below moves, the comma being set either way. See the journal,
« The comma after puêri is printed ».] 492,523 →
492,524 bytes in `gramatiko.md`, 171,666 → 171,667 in `temi/` (the list
is quoted under « infinitivo »); `temi/index.md` and `afixi/` unchanged;
anchors, paragraphs, notes and blocks unchanged; one line of one PDF
page, re-spaced. See the journal, « Puêri, opiniôno ».

**THE TWENTY-SECOND TIME, one weight.** Folio 15 names the consonants
« lia *sono* sequata da e (*é* F.) », the e read roman; the commissioner
saw it bold. Measured within the line on the spread, its ink is the bold
e's of « **a, e, i, o, u** » (40 px against 39) and not the roman e's (35
and 30): a misreading of weight, corrected in the transcription,
`\VUgras{e}`. 492,524 → 492,528 bytes in `gramatiko.md`, the four
asterisks; `temi/`, `temi/index.md` and `afixi/` unchanged; anchors,
paragraphs, notes and blocks unchanged; one line of one PDF page. See the
journal, « The e after "sequata da" is bold ».

**THE TWENTY-THIRD TIME, a weight and a space.** Folio 16's note (1):
« l'infinitivo **en-ar** », transcribed bold whole. Measured on the
spread, « en » is roman and « -ar » bold (the a's ink 35 px against
23-24 for a roman a): a misreading of weight, corrected in the
transcription. And the print sets no space before « -ar » (1-2 px
against 13 for a word space), which the commissioner ruled: « en -ar »,
`en\VUcorrige{}{ }\VUgras{-ar}`. 492,528 → 492,529 bytes in
`gramatiko.md`, the space; 171,667 → 171,668 in `temi/` (quoted under
« infinitivo »); `temi/index.md` and `afixi/` unchanged; anchors,
paragraphs, notes and blocks unchanged; one line of one PDF page. See the
journal, « L'infinitivo en -ar ».

**THE TWENTY-FOURTH TIME, a day of the week, and a word ADDED.** Folio 16
announces « la nomi di la sep dii semanala » and gives six: « **sûndio,
lûndio, mârdio, jôvdio, venêrdio, satûrdio** (3) », Wednesday missing,
where note (3), called from the list, names « merkurdio ». The
commissioner ruled « merkûrdio » added. The line did not take it (12.8
pt overfull with every space at its least): tracked -45, the
commissioner's choice over -22, whose word spaces fell to 1.6 pt -- and
the whole line is the `\VUcorrige`, so that giving `#1` brings back
1925's line untracked. [The -45 line was found too tight against the
rest of the book and withdrawn: the list now breaks in the word,
« **satûr-** / **dio** (3). », the first line justified like any other --
the first place where one line of 1925 is two in the volume, by ruling --
and folio 16's note rule and notes move down one leading, 9.99 pt, to
make room; both in `\VUcorrige`. No figure above moves: the Markdown
reads « satûrdio » whole. See the journal, « Satûr- / dio ».]
And note (3)'s « sundio, lundio. merkurdio »,
found while checking, a full stop measured on the spread (3 px high, 1
below the baseline, against 4 and 3 for the line's commas), ruled a
comma. 492,529 → 492,541 bytes in `gramatiko.md`, « merkûrdio, »;
`temi/`, `temi/index.md` and `afixi/` unchanged; anchors, paragraphs,
notes and blocks unchanged; two lines of one PDF page. See the journal,
« Merkûrdio ».

**THE TWENTY-FIFTH TIME, one weight.** Folio 22's § 11: « **infanto** ne
indikas maskulo plu multe kam **femino** », the second word read bold;
the commissioner saw it roman. Measured on the spread, enlarged four
times, mean stroke (ink area over skeleton length): « femino » 1.53 px,
the roman words of its line and the line above 1.47-1.63, « infanto »
1.79 -- a misreading of weight, corrected in the transcription.
492,541 → 492,537 bytes in `gramatiko.md`, the four asterisks; `temi/`,
`temi/index.md` and `afixi/` unchanged; anchors, paragraphs, notes and
blocks unchanged; one line of one PDF page, re-spaced. See the journal,
« Maskulo plu multe kam femino ».

**THE TWENTY-SIXTH TIME, one bracket.** Folio 28 glosses three
substantivised adjectives the same way, « **richo** = (strikte) *ento,
individuo richa* », « **blindo** = (strikte) … », and between them prints
« **povro** = (strikte *ento, individuo povra* », the bracket never
closed; confirmed on the spread, ruled « (strikte) »: `\VUcorrige{}{)}`.
The seventh time's scan looked for a closing mark with nothing open, never
for an opening one that closes nothing: this one passed it. 492,537 →
492,538 bytes in `gramatiko.md`; `temi/`, `temi/index.md` and `afixi/`
unchanged; anchors, paragraphs, notes and blocks unchanged; one line of
one PDF page, re-spaced. See the journal, « (Strikte) ento, individuo
povra ».

**THE TWENTY-SEVENTH TIME, 173 paragraph breaks**, and not one letter.
The page sets each paragraph of a note as its own `<p>`; `as_markdown()`
stripped « `</p><p>` » and left nothing, so 93 of the 412 notes came out
one run, the sentences welded -- « …di Esperanto.La logikisti »
(folios 21-22), « …adjektivo qualifikanta.Radiko esas » (folio 27) -- from the
first Markdown. No paragraph of the body holds a `<p>` of its own. Each
break is now a blank line, quoted as a bare « > »: two paragraphs of one
quotation, and still ONE block for `temi.py`, which splits on blank lines.
492,538 → 493,403 bytes in `gramatiko.md`, five a break (« \n>\n> »);
171,668 → 171,963 in `temi/` (59 breaks), `temi/index.md`'s unnumbered
blocks 249,440 → 249,810 characters (74), 133,426 → 133,586 in `afixi/`
(32); anchors, paragraphs, notes and blocks unchanged; the PDF and
`index.html` not touched. See the journal, « A note's paragraphs, kept
apart in the Markdown ».

**THE TWENTY-EIGHTH TIME, the unclosed brackets.** The scan the
twenty-sixth time ran for an opening « ( » that closes nothing found
twelve more, folios 53 to 207. All twelve looked at on the spreads: none
misread, every one a fault of the print, and every one ruled corrected
by the commissioner at the place proposed -- where the book has a parallel,
as the parallel closes: « (quale : *en montro*). » like its five
neighbours, « (il dicis : … e. c.); » like folio 106's. Folio 207's note
(2), which the survey had kept as « cut off in the original », ends
« p. 266.) ». And on the same spreads two typos never recorded, ruled:
« sendar hoke ed ibe » between two « hike ed ibe » (folio 126), « -asi,
-as, ats » (folio 207). 493,403 → 493,416 bytes in `gramatiko.md`;
171,963 → 171,970 in `temi/`, `temi/index.md`'s unnumbered blocks
249,810 → 249,815 characters; 133,586 → 133,587 in `afixi/` (under
« dis- »); anchors, paragraphs, notes and blocks unchanged; one line of
each of eleven PDF pages, two of the twelfth. See the journal,
« Unclosed brackets checked against the page ».

**THE TWENTY-NINTH TIME, four hyphens, and four addresses kept.** The
commissioner ruled that a prefix, as a head, ends in « -. »: folios 122
and 123 print « **anti.** », « **arki.** », « **auto.** », « **bi.** »,
where « **bo-.** » and the fourteen heads after it carry the hyphen --
confirmed on the spread, enlarged six times. Set by
`\VUgras{anti\VUcorrige{}{-}.}`. The heads name the files of `afixi/`,
and the four files would have moved to `anti-.md`…: `KEPT_FILES` in
`tools/afixi.py` keeps them at `anti.md`, `arki.md`, `auto.md`, `bi.md`,
the head reading « anti- » in the file and in the index. The page's
anchors do not move -- `slug()` trims the hyphen, `#prefixi-anti` as
before. 493,416 → 493,420 bytes in `gramatiko.md`, 133,587 → 133,595 in
`afixi/` (each head twice, the title and the text); `temi/index.md`'s
unnumbered blocks 249,815 → 249,819 characters; `temi/`'s topics
unchanged; anchors, paragraphs, notes and blocks unchanged; one line of
PDF page 124 and three of 125. See the journal, « The prefix headwords
end in -. ».

**THE THIRTIETH TIME, what the book sets apart, and § 28.** The Markdown
kept three kinds of block of the page, headings, paragraphs and notes,
and dropped the rest from the first: the tables -- the pronouns of folio
32, the passive of folio 50, the millions of folio 94 --, the centred
lines, and, not counted the fourth time, thirteen subheadings
(« (Apendico 1ma.) »…), two signatures, three asterisms and Beaufront's
own notice at folio 224 that he gives *tra* and *trans* there. All come
through now, in their place: the tables as Markdown tables, the
braces dropped as the PDF's tags drop them, folio 220's diagram of dots,
which has no letter, not at all; a subheading before its chapter's first
paragraph is its subtitle, under the title and not a block. 1692 →
1731 blocks, 39 inserted and not one changed; 493,420 → 495,503 bytes in
`gramatiko.md`; `temi.py` searches 1669 blocks where it searched 1643,
and `temi/kondicionalo.md` gains folio 50's « antea kondicionalo »:
171,970 → 172,012 bytes. **And § 28 exists**: folio 31 sets « 28. » in
the table's first cell, with no dash -- `temi/index.md` published « § 28
ne existas » for as long as it had no tables to read. `TABLE_PARAGRAPH`
in `tools/temi.py` reads it: 140 numbered paragraphs, 26 chapters
without a number. The cost: 25 citations of `temi/` by rank move by one
to three, in KONJUGO-SISTEMO DI IDO and LA PLURALO EN IDO, where an
asterism or a centred line now counts in the chapter -- the rank is the
block's place in `chapitri/`, and a rank that skipped them could not be
counted. `afixi/`, the page and the PDF unchanged. See the journal,
« The Markdown carries what the book sets apart ».

**THE THIRTY-FIRST TIME, one byte, a word.** `temi/index.md` gives the
size of what the book leaves unnumbered, and `temi.py` counts it in
CHARACTERS, the `len()` of each block, which is how the eighteenth time
saw « bé » → « be » leave it where it was. The page called the figure
« okteti », bytes, from its first run. Relabelled « signi », the
commissioner agreeing: 172,012 → 172,011 bytes in `temi/`, the word
one letter shorter; the figure, 247,486, does not move, nor does
anything else. See the journal, « Signi ».

**THE THIRTY-SECOND TIME, the book's numbers.** Checked against
themselves -- words against digits, every sum and product of NOMBRI,
every count announced and then given -- the book's arithmetic is right,
and two of its numbers are not, both on folio 98, both ruled: « duacent
a quaradek e sis » for 246, `\VUcorrige{a}{e}`, and « micentope (dek e
kinope) », where *mi-* halves the hundred,
`\VUcorrige{dek e kinope}{kinadekope}`. And folio 96's line « = 3,14159... »,
which opens on nothing, now opens on « π », ruled: `\VUcorrige{}{π}`
[`\VUcorrige{\hphantom{π}}{π}` since the thirty-fourth time],
drawn by `\VUpi` from mathdesign's Charter italic -- whose metric gives
π a width its Type 1 program does not, 709.3 units against 707, which
PDF/A-1 refuses: `fonts/vupi.pl` is that metric for π alone, its width
the program's, made `vupi.tfm` by `pltotf` at every build. On the way, four misreadings
corrected in the transcription: « Komprenebla » twice for the adverb
(folios 17, 95), folio 96's « I. » for « 1. », and folio 95's « dek- /
e-un », transcribed `\cc` and welded « deke-un » -- the word's own
hyphen, `-\nl`, which `compound_break()` now tells from a cited affix by
the next line. 495,503 → 495,505 bytes in `gramatiko.md`, the hyphen one
more, « kinadekope » two fewer than « dek e kinope », « π » and its space
three more; `temi/`, `temi/index.md` and `afixi/` unchanged; anchors,
paragraphs, notes and blocks unchanged; soft hyphens 909 → 908; seven
lines of four PDF pages.
See the journal, « The book's numbers ».

**THE THIRTY-THIRD TIME, the passive's own forms.** `temi/pasivo.md`
searched `\bpasiv` alone, and found every place the book names the
passive but not folio 50, where it sets it out: « **me esas amata** »,
« **me esis amata** » … « (to) **esez finita** », which never say
« pasiv- ». The commissioner ruled the forms of the book's model verbs
added: `\bpasiv|\bam[ai]ta\b|\bfin[ai]ta\b` -- no « | » inside a term,
the file printing its terms split on it. 41 → 63 blocks, all 22 quoting
a passive form; 172,011 → 179,045 bytes in `temi/`; nothing else moves.
See the journal, « The passive's own forms ».

**THE THIRTY-FOURTH TIME, one paragraph where there were two.** Folio
96: « …Ol konvenas precipue por la decimala nombri longa o senfina,
exemple : / π = 3,14159... : *tri, komo…* », one sentence, which the
transcription ended at « exemple : » and opened again at « = ». The
commissioner saw it; the photographed spread confirms it -- « exemple : »
reaches the right margin like every full line (ink to column 665), its
word spaces stretched to 12-14 px against 9-11 in the full line above,
and the « = » after it stands 19 px in, where the page's paragraph
indents are 22-23. A misreading, corrected in the transcription:
« exemple : » ends on `\nl`, both lines justified; giving `#1`,
`\hphantom{π}` leaves 1925's white before « = ». 1231 → 1230
paragraphs, 1731 → 1730 blocks (`temi.py` searches 1668), 495,505 →
495,504 bytes in `gramatiko.md`, a space where two newlines were; no
address moves, the page giving paragraphs none; `temi/` and `afixi/`
unchanged; two lines of one PDF page. See the journal, « Exemple : π,
one paragraph ».

**THE THIRTY-FIFTH TIME, a second list of typos, item by item.** On 6
December 2026 the commissioner brought fifty-one items another AI had
drawn from the PDF, and ruled on each against the photographed spreads,
the book, and where it could the sources the book quotes -- Meillet 1908
for « p. 293-299 », *Progreso* VII, 484 for a quotation mark that closed
nothing. 30 ruled corrected, and two foreign words found on the way, set
by 38 `\VUcorrige` -- « Voronej », « sufixi », « helpolinguo », « ta
litero » twice, « prepozicioni » twice, « although, though », « amasteis,
habéis », « ausser wenn », « exceptuando si »…; 5 kept -- « nomizat »,
« plenaghulo », Jespersen's « ultree », « savigas da me », the back
cover's prices; 6 settled before. **And twelve readings were OURS**, the
print right: five plain misreadings (« komprenebla », « sufikas »,
« sufias », « konvena- / nanta », « ayez ») and seven where the
photograph hid the letter -- the blur at the gutter (« saligebla »),
stains (« d'uzo », « elu »), a smear (« E, »), a lost hairline
(« scrait », and folio 156's « scndar » and « Icannes », ruled typos on
27 November, whose two `\VUcorrige` are gone). A letter that lacks a
stroke on the photograph is not a typo until the book has been seen.
495,504 → 495,517 bytes in `gramatiko.md`, 179,045 → 179,055 in `temi/`,
`temi/index.md`'s unnumbered blocks 247,486 → 247,493 characters, 133,595
→ 133,596 in `afixi/`; anchors, paragraphs, notes and blocks unchanged;
soft hyphens 908 unchanged; witnesses 269 → 315; one or two lines of each
of 37 PDF pages. See the journal, « The second typo list ».

**THE THIRTY-SIXTH TIME, a chapter named without its note call.** The
page's table of contents read « Averto (1) », folio 5's title taken with
the call it makes, and folio 118's « REGULI DI DERIVADO *. » kept its
star in the contents and in the PDF's bookmarks: the commissioner ruled
that a table of contents names the chapter, not its note. `title_label()`
in `tools/html.py` leaves out `\VUtitreAppel` and a star standing alone
at a title's end; `chapter_name()` in `tools/machine_readable.py` names
the chapters of `chapitri/index.md` so, and `tools/temi.py` names them as
that index does -- its two tables, its list of unnumbered chapters, three
citations of REGULI DI DERIVADO. The headings keep their calls, which are
the book's, and no address moves: `averto-1.md`, `#averto-1`. On the way,
the right-aligned lines and the asterisms got their folio in the margin,
like every other block. 179,055 → 179,037 bytes in `temi/`, 18 fewer;
`gramatiko.md`, `afixi/` and `temi/index.md`'s unnumbered count
unchanged; anchors, paragraphs, notes and blocks unchanged; witnesses 315
→ 322; the PDF renders identical page for page, one bookmark changed. See
the journal, « The contents without the note call; the folios of the
right-aligned lines ».

**THE THIRTY-SEVENTH TIME, three examples bold and a citation italic.**
Check 9's 71 notes at 20 % or more, looked at on the photographed
spreads, enlarged: five lines on four pages were the transcription's;
the rest were the scan's (page feet, stains), the lines' place on the
page (a page's first line reads +5.6 % in the median over the 7388 lines
judged, a note group's last +9.9 %), the TABELO's bold heads, known and
not settled, or weights that agree. Folio 143's « **cindrea, orea …
zebrea felo;** » (+35.6 %, the lines around it +2 to +6 %), folio 165's
list in -uro, « **konstrukturo** » to « **skriburo,** » (+25.6, +19.5,
+25.7 %), and folio 166's example, « Ex. : **Multa insuli … madrepori.** »
(+21.8 %), are bold in 1925 and were read roman -- the second against the
survey's own note, « settled this time », as leaf 166's -izar examples
were on 27 November: misreadings, corrected in the transcription, by the
commissioner's ruling. And folio 163's « *Progr.* » is printed bold
italic, the only bold italic of the text but the title page's; ruled a
wrong fount and set italic,
`\VUcorrige{\VUgras{\textit{Progr.}}}{\textit{Progr.}}`. 495,517 →
495,541 bytes in `gramatiko.md` (six bold runs, four asterisks each),
133,596 → 133,620 in `afixi/` (under « -e- » and « -ur- »),
`temi/index.md`'s unnumbered blocks 247,493 → 247,517 characters;
`temi/`'s topics unchanged; anchors, paragraphs, notes and blocks
unchanged; witnesses 415 → 419; one line of PDF page 145, three of 167,
three of 168, page 165 pixel-identical. See the journal, « Check 9's
notes at 20 % or more ».

**THE THIRTY-EIGHTH TIME, an example bold, and two suffixes.** Check
9's 87 notes from 12 to 20 % on mostly roman lines standing alone,
looked at on the photographed spreads, enlarged: 86 agree with the
transcription -- tall bands, the last three lines of a page (+3.8 % in
the median over the 7388 lines judged, a place not measured before),
uneven ink -- and one is the transcription's. Folio 160's « **esas nun
tote nechanjiva o chanjebla.** » (+17.6 %) ends an example whose first
line, « **ta formo esas variiva o variebla; mea sentimenti** »
(+24.4 %), the thirty-seventh time had passed among weights agreeing:
bold in 1925, with « **ebl** » and « **iv** », cited at the ends of
the lines above it as folio 159 sets them. Misreadings, corrected in
the transcription, by the commissioner's ruling; the other eight
lines passed with it, enlarged again, agree. 495,541 → 495,557 bytes
in `gramatiko.md` (four bold runs), 179,037 → 179,053 in `temi/`
(under « pasivo »), 133,620 → 133,636 in `afixi/` (under « -ind- »),
`temi/index.md`'s unnumbered blocks 247,517 → 247,533 characters;
anchors, paragraphs, notes and blocks unchanged; witnesses 419 → 421;
four lines of PDF page 162. See the journal, « Check 9's single-line
notes, 12 to 20 % ».

**THE THIRTY-NINTH TIME, one word bold.** Folio 224 opens on
Beaufront's notice, « *Hike ni pozas la du prepozicioni* **tra** e
**trans** *omisita* pos / til p. 82. », « til » read roman; the
commissioner saw it bold. It is the preposition cited, like the two
before it, and folio 82's note (2), which points back here, sets it so:
« omisita pos **til.** ». Measured on the photographed spread, enlarged
four times, its t carries 4.80 px of ink per px of height, against
2.98-3.16 for the two roman t's that could be cut and 4.30-4.95 for
four bold ones; its stem, 3.34 px, stands above all twelve roman words
of the page (2.80-3.01). A misreading of weight, corrected in the transcription,
`\VUgras{til}`. 495,557 → 495,561 bytes in `gramatiko.md`, the four
asterisks; `temi/`, `afixi/` and `temi/index.md`'s unnumbered count
unchanged, the notice standing inside § 95 in `chapitri/`; anchors,
paragraphs, notes and blocks unchanged; witnesses 423 → 424; one line
of PDF page 226. See the journal, « Til p. 82 ».

`tools/witnesses.py` is the guard against a lost container and a bad
merge: one characteristic string per fix already made. When a rename
moves an identifier a witness names, the witness is repointed — it is
not deleted.

The PDF's text layer is written twice: by pdflatex, and then by
`tools/word_spaces.py`, which puts a real space character into every gap
between words. A change to that tool is checked by rendering every page
against the previous build: not one pixel may move. And by a search in
Apple Books, which no reader here stands in for: it ignored a space font
that every other reader read. Then `tools/tags.py` tags it from the
transcription as `html.py` reads it, `tools/pdfa.py` makes it PDF/A-1a,
`tools/compact.py` writes it last through qpdf (pikepdf) and touches no
stream -- no object streams, which PDF/A-1 does not have, and `make -f build.mk validate` (veraPDF, Java,
fetched by Maven) must say PASS. The validator checks that the structure exists, not that it is
true: `tags.py` stops the build on any line of the PDF that finds no place
in the transcription.

Several of these want the scan, which is **not in the repository**
(167 MB, `scan/pages/f0001.jpg` … `f0240.jpg`), and `pdflatex`,
`pdftotext` and `pdfinfo`. Where those are missing, say so rather than
reporting a check as passed. [What the checks measure on the scan IS in
the repository, since 6 December 2026: `scan/cache/`, one file per leaf,
read and never measured again -- when the detection in `tools/page.py`
changes, delete it, run the checks where the pages are, and commit what
they write. See the journal, « The scan's cache in the repository ».]

## Four rules that are not negotiable

**THE SOURCE DOES NOT MOVE.** `content/*.tex` reproduces the facsimile
as it stands, the printer's typos of 1925 included. One line of the
facsimile is one line of the PDF. What is corrected is corrected in the
tools or in the preamble, never in the transcription.
A correction the commissioner orders to the LETTER is marked where it
stands, `\VUcorrige{as printed}{as set}`: the 1925 reading stays in the
transcription as the first argument, and the preamble sets the second —
make the macro give `#1` and the volume is the 1925 print again. Its uses
so far: the Spanish accents, and the commissioner's rulings of 27 November
2026 on the typos and irregularities the survey recorded. It is not a
licence to correct a typo on one's own judgement: a typo stays until the
commissioner rules on it, and a NEW one found is recorded in its leaf's
note and put to the commissioner. A MISREADING of the transcription is
another matter — it is corrected in the transcription, where it was made.

**A MEASUREMENT IS NOT AN ESTIMATE.** The whites that frame a title are
measured on the baselines, before composition; they are never deduced
from the pitch. And a doubtful weight is never decided on the strip:
enlarge it. On this volume, **nine first readings of weight out of nine**
turned out to be wrong before enlargement — the ink spreads, and a roman
at actual size looks bold.

**`temi/` QUOTES THE BOOK AND WRITES NO GRAMMAR.** Every block in it is
lifted verbatim from `chapitri/`; the one editorial act is the list of
search terms in `TOPICS` at the head of `tools/temi.py`, and each file
prints the terms that built it so the choice can be judged. A rule of
grammar composed here rather than quoted would be indistinguishable, to
a reader, from Beaufront's own — which is the failure the whole of
`temi/` exists to prevent.

**THE BOOK NUMBERS LESS THAN HALF OF ITSELF.** 140 paragraphs carry a
number; 736 blocks and 247,533 characters carry none (the figure moves with
every correction of the text: `temi/index.md` gives them as last counted —
this line said 249,254 long after it stopped being true), and 26 of the 49
chapters have no number anywhere. Anything keyed to the numbers alone
drops more than half the corpus — `temi.py` did, in its first cut, and
lost the passage where Beaufront argues against the accusative. Cite by
number where there is one, by chapter and block rank where there is not.
And one number does not behave: **§ 55 is used twice**. This line said
« **§ 28 does not exist** » until the thirtieth time, and it was false:
§ 28 opens the table of folio 31, which the Markdown did not carry.

**§ 32 WAS THE THIRD, AND IT IS NOW FIXED — the count above was 138,
and the line for html.py above still read « 856 anchors, 1230 paragraphs »
for a while after: § 32 becoming its own paragraph moved both by one, and
the figure was corrected only when the checks were next run. A number
written by hand in a second place is a number that will be wrong there.**
The transcription had it right all along, at the head of its own line in
`content/10-part1.tex`; what lost it was `\parplein`, which marks the
last line of a page as full and from that infers the paragraph runs on.
It does, almost always. At § 32 it does not: the paragraph ends on a
full line and a numbered one begins overleaf. `close_para()` now refuses
to rejoin a block that OPENS WITH A PARAGRAPH NUMBER, that being
Beaufront's own mark for the start of one. It splits exactly one block
in the whole book, and gives § 32 an anchor on the reading page besides.

**A PRODUCED FILE IS NOT A PLACE WHERE ONE WRITES.** `index.html`,
`gramatiko.md`, `chapitri/*.md` and `temi/*.md` are regenerated — `temi/`
is EMPTIED at every run, so a file left there under an old name goes;
an edit made in them
by hand disappears at the next build. What must change is changed in
`content/` or in `tools/` — the page's own markup and style live in the
`TEMPLATE` string at the head of `tools/html.py`, not in a separate
file.

This one has been paid for. `index.html` carried **four** hand-edits the
generator knew nothing about — the machine-readable head block, the
header's `padding-inline`, the search field's iOS attributes and the
back-button link. Every `make` silently destroyed them.

**A NAME TOKEN IS NOT ALWAYS A NAME.** A keyword argument of numpy's, a
key in a dictionary we read back, a marker in a template: those are data
wearing a name's clothes, and a rename must skip them. The published
anchors and `chapitri/` are the same thing at the scale of the site — an
anchor is an address. See the note on language at the end of
`README.md`.

## Writing

Commit messages and code comments **in English**, in the house style: the
finding at the head and in capitals, measurements rather than
suppositions, the approaches tried and then abandoned recorded, and an
earlier assertion that has become false corrected **where it is
written**.

The `\VU…` macros keep their names, for the same reason the source does
not move: they are the vocabulary in which the facsimile was recorded.

`docs/journal.md` is in French. It is the record of how the work was
done, written as it was done; it is not translated, and a new entry is
written in English at the end. `docs/transcription-brief.md`, which is
the instruction still handed to whoever surveys a leaf, is in English.
