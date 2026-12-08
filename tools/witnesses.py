#!/usr/bin/env python3
"""LIST OF WITNESSES: one characteristic string per fix.

Five lost containers have shown that "git log" proves nothing: last time
the history was coherent and the FILES were not. What detects the failure
is to look, for each fix, for a string that can be there only if it is in
place.

    python3 tools/witnesses.py     # exits 1 if a witness is missing
"""
import os, re, subprocess, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = [
 # (label, file, expected string, minimum count)
 ('folio 82: Ultre alone in bold', 'content/10-part1.tex',
  '\\VUgras{Ultre} esas', 1),
 # Folios 82 and 98: TWO NOTES CHAINED BY \nl, the fault the journal has
 # already recorded at folios 59-63, 74, 93, 101, 104 and 106. Chained,
 # note (1) was justified across the measure and note (2) lost its indent
 # in the PDF -- and on the page it lost its anchor: html.py read
 # "(1) ... (2) ..." as ONE note, so the call (2) pointed at nothing.
 # The blank line between the two is the fix, and the witness.
 ('folio 82: note (2) a paragraph of its own', 'content/10-part1.tex',
  'ne plu bona.\n\n(2) Segun', 1),
 ('folio 98: note (2) a paragraph of its own', 'content/10-part1.tex',
  '2-ma remarko.\n\n(2) Evitez', 1),
 # Folio 12: « ma a, e recevas », both vowels in bold -- first read
 # « ma a e recevas », and e in roman read as the conjunction.
 ('folio 12: a, e both in bold', 'content/10-part1.tex',
  'ma \\VUgras{a}, \\VUgras{e} recevas', 1),
 # Folio 100: « ∛2 = radiko tria di du », first read « 3/2 », a fraction.
 # Five pieces: the root in the transcription; the null height that
 # keeps the rest of the page where it was (unboxed, every line below
 # came down 2.3 pt); the radicand drawn first, carrying the ActualText,
 # without which the PDF's text put the sign on the line above; the sign
 # the page and the Markdown print; and check 2 reading it the same way.
 ('folio 100: the cube root set as a root', 'content/10-part1.tex',
  '\\VUgras{\\VUracine[3]{2}}', 1),
 ('folio 100: root with null height', 'preamble.tex',
  '\\raisebox{0pt}[0pt][0pt]{%\n    \\rlap{', 1),
 ('folio 100: radicand carries the text', 'preamble.tex',
  '\\BeginAccSupp\\expandafter{\\VU@actual}\\copy\\tw@', 1),
 ('page: root read as its sign', 'tools/html.py', 'ROOT_SIGNS', 2),
 ('check 2: root read as the PDF gives it', 'tools/checks.py',
  'ROOT_SIGNS', 2),
 # Folios 94-100: AN EXPONENT IS NOT A DIGIT. The Markdown dropped the
 # raising of <sup>, so 1,000,000² read « 1,000,0002 » and 2³ « 23 ».
 # The table that raises them, and the published file where one shows.
 ('Markdown: exponents raised', 'tools/machine_readable.py',
  'SUPERSCRIPT_DIGITS', 2),
 ('Markdown: 1,000,000² is not 1,000,0002', 'gramatiko.md',
  '**bilion** (1,000,000²)', 1),
 # Folio 157: « igar de facar. », de in roman -- transcribed « do facar. »
 # all bold, and recorded as a typo of the original « checked at x 10 ».
 ('folio 157: de facar, de in roman', 'content/20-part2.tex',
  '\\VUgras{igar}\\nl\nde \\VUgras{facar.})', 1),
 # Folio 94: « 1,000^5 » of the Quadriliono row stands under the three
 # above it, at 50.55 mm -- first surveyed at 49.78, 0.77 mm to their
 # left, and the PDF set it there.
 ('folio 94: 1,000^5 in its column', 'content/10-part1.tex',
  '\\VUcase{50.55mm}{1,000\\textsuperscript{5}}', 1),
 # 27 November 2026: THE TYPOS AND IRREGULARITIES THE SURVEY RECORDED,
 # RULED ON ONE BY ONE by the commissioner. A ruling to correct is a
 # \VUcorrige, the 1925 reading its first argument; a misreading found on
 # the way is corrected in the transcription itself. Counts are minima:
 # the leaf notes quote some of these strings too.
 ('rulings: \\VUcorrige, part 1', 'content/10-part1.tex', '\\VUcorrige{', 5),
 ('rulings: \\VUcorrige, part 2', 'content/20-part2.tex', '\\VUcorrige{', 94),
 ('rulings: the leaf notes record them', 'content/20-part2.tex',
  'RULED 27 November 2026 by the commissioner', 70),
 ('folio 135: krucagar, a typo the survey missed', 'content/20-part2.tex',
  '\\VUcorrige{crucagar}{krucagar}', 1),
  ('folio 68: the corrected line kept within the measure',
  'content/10-part1.tex', '\\VUserre{0.6}{rikonocebla', 1),
 # The misreadings: « specal » read « special » eight times; weights read
 # roman that the page prints bold; three letters.
 ('misreading: specal, part 1', 'content/10-part1.tex', 'ke ta specal pluralo', 1),
 ('misreading: specal, part 2', 'content/20-part2.tex', 'Nula specal dezinenco', 1),
 ('misreading: folio 160 lists bold', 'content/20-part2.tex',
  '\\VUgras{Kristanismo} (1), \\VUgras{katoli}', 1),
 ('misreading: folio 162 -iz- examples bold', 'content/20-part2.tex',
  '\\VUgras{armizar, lumizar, limitizar, regulizar}', 1),
 ('misreading: folio 142 examples bold', 'content/20-part2.tex',
  '\\VUgras{fungo, ligno. Materio rezinoza', 1),
 ('misreading: folio 180 stress on a capital', 'content/20-part2.tex',
  '\\VUgras{A}\\textit{merika}', 1),
 ('misreading: folio 163 Ne konfundez', 'content/20-part2.tex',
  'Ne konfundez \\textit{saligar}', 1),
 ('misreading: folio 143 IV, 521', 'content/20-part2.tex', '\nIV, 521).', 1),
 # FOREIGN WORDS MISFORMED IN THE PRINT, ruled on by the commissioner:
 # Spanish, Italian, Portuguese and one French title, each confirmed on
 # the photographed spreads, each a \VUcorrige.
 ('foreign: Spanish alrededor', 'content/10-part1.tex',
  '\\VUcorrige{alreador}{alrededor}', 1),
 ('foreign: Spanish como si', 'content/10-part1.tex',
  '\\VUcorrige{come}{como} si', 1),
 ('foreign: Italian però', 'content/10-part1.tex', '\\VUcorrige{pero}{però}', 1),
 ('foreign: Portuguese já', 'content/10-part1.tex', '\\VUcorrige{ja}{já}', 1),
 ('foreign: French Grammaire', 'content/10-part1.tex',
  '\\VUcorrige{Grammarie}{Grammaire}', 1),
 # TYPOS THE SURVEY DID NOT RECORD, found by scanning the transcription
 # (one-off words a letter from a common one; quotation marks and brackets
 # that close nothing), each confirmed on the spreads and ruled on.
 ('unrecorded: folio 55 repulsas', 'content/10-part1.tex',
  '\\VUcorrige{replusas}{repulsas}', 1),
 ('unrecorded: folio 75 komplementi', 'content/10-part1.tex',
  '\\VUcorrige{komplimenti}{komplementi}', 1),
 ('unrecorded: folio 120 genitivo', 'content/20-part2.tex',
  '\\VUcorrige{genetivo}{genitivo}', 1),
 ('unrecorded: folio 35 quotation opened', 'content/10-part1.tex',
  'darfas dicar : \\VUcorrige{}{« }Tala esas la metodo', 1),
 ('misreading: folio 63 no bracket after la tablo', 'content/10-part1.tex',
  'tablo » : hike', 1),
 ('misreading: folio 173 second list bold', 'content/20-part2.tex',
  'Same : \\VUgras{internaciona, dukapa, trifolia} (3)', 1),
 ('rulings: \\VUcorrige, part 1 with the foreign words', 'content/10-part1.tex',
  '\\VUcorrige{', 17),
 # Folios 36 to 215: THE UNCLOSED QUOTATIONS, checked against the page.
 # 44 paragraphs where a quotation opened and did not close; 27 faults of
 # the print, closed where the commissioner ruled (docs/journal.md,
 # « Unclosed quotations checked against the page »). Counts are minima,
 # the transcription's own lines alone: 14 closing marks set in part 1,
 # 29 in part 2.
 ('quotations: closing marks set, part 1', 'content/10-part1.tex',
  '\\VUcorrige{}{ »}', 14),
 ('quotations: closing marks set, part 2', 'content/20-part2.tex',
  '\\VUcorrige{}{ »}', 29),
 ('quotations: folio 53, the end of the note', 'content/10-part1.tex',
  'kurta interrupto.}\\VUcorrige{}{ »}', 1),
 ('quotations: folio 81, inside the bold run', 'content/10-part1.tex',
  '\\VUgras{dento po dento\\VUcorrige{}{ »}. ---', 1),
 ('quotations: folio 165, the whole note quoted', 'content/20-part2.tex',
  'apartenas al Akademio.\\VUcorrige{}{ »}', 1),
 ('quotations: folio 200, « objekto » closed', 'content/20-part2.tex',
  'simple « \\VUgras{objekto}\\VUcorrige{}{ »} od « ento » (3).', 1),
 # Folios 16 to 229: THE WEIGHTS, checked against the photographed spreads
 # enlarged (docs/journal.md, « Weights checked against the spreads »). Bold
 # runs that took in roman words, roman read for bold, three italics that
 # are upright; three typos of the print set by \VUcorrige; and four
 # published anchors those corrections would have moved, kept by html.py.
 ('weights: folio 29, the stressed a in italic', 'content/10-part1.tex',
  'sur \\VUgras{a} en infant\\textit{a}l, amik\\textit{a}l, kor\\cc', 1),
 ('weights: folio 55, the wrong-fount n', 'content/10-part1.tex',
  '\\VUcorrige{\\textit{n}\\VUgras{ecesa esas}}{\\VUgras{necesa esas}}', 1),
 ('weights: folio 61, the time adverbs bold', 'content/10-part1.tex',
  '\\VUgras{irgekande} = ye irga tempo', 1),
 ('weights: folio 74, the reading-order passage roman', 'content/10-part1.tex',
  'Kontraste, se me lektus ta vorto (quale en la Hebrea) de\\nl', 1),
 ('weights: folio 80, the whole example bold', 'content/10-part1.tex',
  '\\VUgras{eventis koram me.}', 1),
 ('weights: folio 96, « 353 » bold in the print', 'content/10-part1.tex',
  '\\VUcorrige{\\VUgras{353}}{353}', 1),
 ('weights: folio 107, upright bold, not italic', 'content/10-part1.tex',
  '\\VUgras{me ja esis skribinta} o \\VUgras{skribabis}', 1),
 ('weights: folio 125, the pairs of opposites bold', 'content/20-part2.tex',
  '\\VUgras{supere, infre; alte, base; plu, min; ante, pos; avan, dop,} e. c.', 1),
 ('weights: folio 144, the -eg- examples bold', 'content/20-part2.tex',
  '\\VUgras{tante sufris, ke me kriegis pro doloro.}', 1),
 ('weights: folio 195, « grandeso » roman in the print', 'content/20-part2.tex',
  '\\VUcorrige{grandeso}{\\VUgras{grandeso}}', 1),
 ('weights: folio 198, the endings bold, no \\VUcorrige', 'content/20-part2.tex',
  'nur pronomal dezinenco, quale \\VUgras{-a} esis', 1),
 ('weights: folio 202, the cited endings bold', 'content/20-part2.tex',
  'permutar la \\VUgras{-o} ad \\VUgras{-u}', 1),
 ('weights: folio 215, « suis » bold', 'content/20-part2.tex',
  '\\textit{je me} \\VUgras{suis} \\textit{lavé}', 1),
 ('weights: the four kept addresses', 'tools/html.py',
  "'sintaxo-anke-nula-n-en': 'Anke nula -n en :'", 1),
 ('weights: « Exempli : » is not a headword', 'tools/html.py',
  "EXAMPLE_WORDS = {'Exempli', 'Exemple', 'Ex'}", 1),
 ('weights: folio 230, the technical prefixes upright in the contents',
  'content/20-part2.tex',
  '\\VUindex{\\VUgras{Prefixi teknikala (equi-, ko-, mono-)}}{130}', 1),
 # 8 December 2026: CHECK 9'S NOTES AT 20 % OR MORE, looked at on the
 # spreads (docs/journal.md, « Check 9's notes at 20 % or more »). Three
 # examples transcribed roman are bold in 1925 -- one of them called roman
 # by the survey, « settled » -- and a citation transcribed italic is bold
 # italic, a wrong fount ruled set italic.
 ('weights: folio 143, the -ea examples bold', 'content/20-part2.tex',
  '\\VUgras{cindrea, orea, arjentea, kuprea, plombea; tigrea, zebrea felo;}\\nl', 1),
 ('weights: folio 165, the -uro list bold, « e. c. » roman', 'content/20-part2.tex',
  '\\VUgras{aperturo, fenduro, bavuro, inventuro, skriburo,} e. c., la kozo', 1),
 ('weights: folio 166, the -uro example bold', 'content/20-part2.tex',
  'Ex. : \\VUgras{Multa}\\nl\n\\VUgras{insuli esas emersuri', 1),
 ('weights: folio 163, « Progr. » bold italic, set italic', 'content/20-part2.tex',
  '\\VUcorrige{\\VUgras{\\textit{Progr.}}}{\\textit{Progr.}}, VI, 595.', 1),
 # 8 December 2026: CHECK 9'S SINGLE-LINE NOTES, 12 TO 20 % (docs/journal.md,
 # « Check 9's single-line notes, 12 to 20 % »). Folio 160's example, and
 # the two suffixes cited before it, are bold in 1925; the line of 24.4 %
 # had been passed among « weights agreeing ».
 ('weights: folio 160, « ebl » and « iv » bold', 'content/20-part2.tex',
  'ol recevas \\VUgras{ebl}\\nl\no \\VUgras{iv} segun', 1),
 ('weights: folio 160, the example bold', 'content/20-part2.tex',
  '\\VUgras{ta formo esas variiva o variebla; mea sentimenti}\\nl\n'
  '\\VUgras{esas nun tote nechanjiva o chanjebla.}', 1),
 # 8 December 2026: CHECK 9'S NEGATIVE NOTES, 12 TO 20 % (docs/journal.md,
 # « Check 9's negative notes, 12 to 20 % »). Folio 144's two lists of
 # -ed- examples end on a roman « e. c. », which had been read inside the
 # bold.
 ('weights: folio 144, « tero, » e. c. roman', 'content/20-part2.tex',
  '\\VUgras{pano, glasedo de vino, manuedo de sablo, tero,} e. c.\n', 1),
 ('weights: folio 144, « potedo, » e. c., e. c. roman', 'content/20-part2.tex',
  '\\VUgras{brakiedo, kruchedo, potedo,} e. c., e. c.\n', 1),
 # 8 December 2026: TIL P. 82 (docs/journal.md, « Til p. 82 »). Folio
 # 224's « til », the preposition after which « tra » and « trans » were
 # omitted, is bold in 1925, as folio 82's note (2) sets it; read roman.
 ('weights: folio 224, « til » bold', 'content/20-part2.tex',
  'omisita} pos\\nl\n\\VUgras{til} p. 82.\n', 1),
 # 8 December 2026: SOIT QUE... SOIT QUE... (docs/journal.md, « Soit
 # que... soit que... »). Folio 89's French pair with the conjunction,
 # printed « soit... que... soit que », ruled a typo.
 ('typo: folio 89, « soit que... soit que... »', 'content/10-part1.tex',
  '\\VUcorrige{soit... que... soit que}{soit que... soit que...}', 1),
 # RULINGS LOOKED AT AGAIN, ON THE BOOK (28 November 2026): two kept
 # anomalies corrected like their kind, and four weights the book settles
 # against the survey or the photographs.
 ('second look: folio 189, the quotation closed where its source ends',
  'content/20-part2.tex',
  'maskulo e femino\\VUcorrige{}{ »}, adminime per', 1),
 ('typo: folio 181, « filozôfio » with a z', 'content/20-part2.tex',
  '\\VUcorrige{filosôfio}{filozôfio}', 1),
 ('typo: folio 24, « transskribo » twice', 'content/10-part1.tex',
  '\\VUcorrige{transkribo}{transskribo}', 2),
 ('typo: folio 24, « Iosef »', 'content/10-part1.tex',
  '\\VUcorrige{Iozef}{Iosef}', 1),
 ('typo: folio 18, « tante male »', 'content/10-part1.tex',
  '\\VUcorrige{tanta}{tante}', 1),
 ('typo: folio 41, « prizentas »', 'content/10-part1.tex',
  '\\VUcorrige{prezentas}{prizentas}', 1),
 ('typo: « prizentas », part 2 (folios 127, 209)', 'content/20-part2.tex',
  '\\VUcorrige{prezentas}{prizentas}', 2),
 ('typo: folio 51, « prizentus »', 'content/10-part1.tex',
  '\\VUcorrige{prezentus}{prizentus}', 1),
 ('typo: folio 200, « kontrastus »', 'content/20-part2.tex',
  '\\VUcorrige{konstrastus}{kontrastus}', 1),
 ('typo: folio 44, « Sigari »', 'content/10-part1.tex',
  '\\VUcorrige{Cigari}{Sigari}', 1),
 ('typo: folio 167, « sigari »', 'content/20-part2.tex',
  '\\VUcorrige{cigari}{sigari}', 1),
 ('typo: folio 150, « amesar »', 'content/20-part2.tex',
  '\\VUcorrige{amar}{amesar}', 1),
 ('typo: folio 15, the letter b named « be »', 'content/10-part1.tex',
  '\\VUgras{\\VUcorrige{bé}{be}, ce, de, fe,', 1),
 # THE PAGES SET TIGHT ARE LETTER-SPACED (29 November 2026): leaves 4, 237
 # and 238, \VUpageSerre, their words 7.5 % narrower than 1925's and their
 # spaces gaping; +40 by a tracking context of their own, and check 2
 # comparing them without their spaces, like the notes.
 ('tight pages: the tracking value', 'preamble.tex',
  '\\newcommand{\\VUtrackingSerre}{40}', 1),
 ('tight pages: their tracking context', 'preamble.tex',
  '\\microtypecontext{tracking=serre}\\lsstyle', 1),
 ('tight pages: check 2 compares them without spaces', 'tools/checks.py',
  "or l.get('serre') for l in lg]", 2),
 # LEAF 4: THE WHITE UNDER « OPINIONI PRI IDO » (29 November 2026), measured
 # on the photograph's baselines: the title 2.20 bp and the section 10.48 bp
 # too high, against an upper section true to 0.14 bp.
 ('leaf 4: the title of « Opinioni » on its baseline', 'content/00-front-matter.tex',
  '\\VUcentreA{119.35mm}{9.92pt}{73}{\\VUgras{Opinioni pri Ido.}}', 1),
 ('leaf 4: the white under the title', 'content/00-front-matter.tex',
  '\\VUblanc{28.84pt}« \\textit{La gramatiko', 1),
 # PAGE-END LINES RUN TO THE MARGIN (28 November 2026): a note or a
 # paragraph continued on the next page ends its page on a FULL line in the
 # facsimile; 33 of them were set ragged, missing \parplein -- 17 notes, 16
 # paragraphs. Counts are minima: part 1 44 -> 58, part 2 91 -> 110.
 # Then 12 more found by looking at every page-end line that ends its note
 # or paragraph (28 November 2026): part 1 58 -> 69, part 2 110 -> 111.
 ('page ends: folio 73, the note runs to the margin', 'content/10-part1.tex',
  'E la tota frazo\\parplein%', 1),
 ('page ends: \\parplein, part 1', 'content/10-part1.tex', '\\parplein', 69),
 ('page ends: \\parplein, part 2', 'content/20-part2.tex', '\\parplein', 111),
 ('page ends: folio 74, the ruled stop runs to the margin', 'content/10-part1.tex',
  '\\VUcorrige{,}{.}\\parplein%', 1),
 ('page ends: folio 37, its \\VUcontinue behind a comment', 'content/10-part1.tex',
  'o : \\VUgras{quo}\\parplein%', 1),
 ('folio 65: the note continued from 64 opens at the margin', 'content/10-part1.tex',
  '\\VUcontinue plu sekura pozar', 1),
 ('page: a note continued overleaf rejoins with a space', 'tools/html.py',
  '_next = h.lstrip()', 1),
 ('PDF: a real space between words, written after pdflatex', 'build.mk',
  '$(PYTHON) tools/word_spaces.py gramatiko.pdf', 1),
 ('PDF: the letter level is the lower quartile, run by run', 'tools/word_spaces.py',
  'return quartile(alnum)', 1),
 ("PDF: the space font is pdfTeX's own, as Apple Books reads it", 'tools/word_spaces.py',
  "endswith('PdfTeX-Space')", 1),
 ('PDF: the book says its title and author (Apple Books lists by them)', 'preamble.tex',
  '/Title (Kompleta Gramatiko detaloza di la linguo internaciona Ido)', 1),
 ('the book\'s title as the KONSTATO writes it: the page\'s heading', 'tools/html.py',
  '<h1>Kompleta Gramatiko detaloza di la linguo internaciona Ido</h1>', 1),
 ('the book\'s title as the KONSTATO writes it: the Markdown\'s citation', 'tools/machine_readable.py',
  "f'Ek *Kompleta Gramatiko detaloza di la linguo internaciona Ido*, '", 1),
 ('page: the PDF is saved under the book\'s title (Apple Books titles by file name)', 'tools/html.py',
  'download="__PDF_NAME__"', 1),
 ('PDF/A: the XMP and the output intent, written after pdflatex', 'build.mk',
  '$(PYTHON) tools/pdfa.py gramatiko.pdf', 1),
 ('PDF/A: the links carry /F 4, the brace pieces their Unicode', 'preamble.tex',
  '\\pdfglyphtounicode{bracehtipupright}{23DE}', 1),
 ("PDF/A: the space glyph's width is the program's", 'tools/word_spaces.py',
  "type1_width(ff.get_data(), int(ff['/Length1']), b'space')", 1),
 ('PDF/A: the tags, from the transcription, after the spaces', 'build.mk',
  '$(PYTHON) tools/tags.py gramatiko.pdf', 1),
 ("html.py: each note's text page by page, which the tags need", 'tools/html.py',
  'self.note_frags.append((f, target, _next))', 1),
 ('PDF/A: the level says what the file is', 'tools/pdfa.py',
  "conformance = 'A' if '/StructTreeRoot' in root else 'U'", 1),
 ('PDF/A: the structure tree, by bare MCIDs where it can', 'tools/tags.py',
  'kids.append(NumberObject(mcid))', 1),
 ("html.py: a table's grid, shared by the page and the tags", 'tools/html.py',
  'def table_grid(clean):', 1),
 ('PDF/A: a table is rows and cells, the grid of the page', 'tools/tags.py',
  "td = Elem('TH' if r == 0 and head else 'TD', attrs=attrs or None)", 1),
 ("html.py: the Tabelo's entries, which the page does not set", 'tools/html.py',
  'self.index_entries.append((self.leaf, len(self.blocks), name, o,', 1),
 ("PDF/A: the Tabelo's links in the structure, by /StructParent", 'tools/tags.py',
  "annot[NameObject('/StructParent')] = NumberObject(key)", 1),
 ('PDF/A: a hyphen of division reads as a soft hyphen', 'tools/tags.py',
  "SHY = '\\u00ad'", 1),
 ('PDF: the last write, by qpdf (object streams from PDF/A-2 on)', 'build.mk',
  '$(PYTHON) tools/compact.py gramatiko.pdf', 1),
 ('PDF: the last write rewrites no stream, the XMP included', 'tools/compact.py',
  'fix_metadata_version=False', 1),
 # PDF/A-1a (29 November 2026): PDF 1.4, no object streams, no transparency.
 ('PDF/A-1a: the part declared, which compact.py and verapdf.sh follow', 'tools/pdfa.py',
  "PART = '1'", 1),
 ('PDF/A-1a: pdfTeX writes PDF 1.4', 'preamble.tex', '\\pdfminorversion=4', 1),
 ('PDF/A-1a: no object streams in part 1', 'tools/compact.py',
  "OBJECT_STREAMS = PART != '1'", 1),
 ('PDF/A-1a: veraPDF checks the part declared', 'tools/verapdf.sh',
  '--flavour "${PART}a"', 1),
 ('PDF/A-1a: the portrait opaque, grey on white', 'tools/portrait.py',
  'cv2.imwrite(OUT, np.round(out).astype(np.uint8))', 1),
 ("page: the portrait's ink from either form, an alpha or a grey", 'tools/html.py',
  "ink = ImageOps.invert(Image.alpha_composite(paper, im).convert('L'))", 1),
 ('checks: check 2 reads the soft hyphen as the hyphen drawn', 'tools/checks.py',
  "out = out.replace('\\u00ad', '-')", 1),
 ("ruling: nine \\cc the words' own hyphens, part 1", 'content/10-part1.tex',
  'kande ol komencas frazo-\\nl', 1),
 ("ruling: nine \\cc the words' own hyphens, part 2", 'content/20-part2.tex',
  'la substituco dil Ido-\\nl', 1),
 ('page: a compound broken at its hyphen is one word, an affix is not', 'tools/html.py',
  "def compound_break(h, rest=''):", 1),
 ('page: a bold compound alone on its line runs on in the same emphasis', 'tools/html.py',
  "return rest.lstrip().startswith(same.get(m.group(2), ()))", 1),
 ('preamble: the word space of a title line, widened by measure', 'preamble.tex',
  '\\newcommand{\\VUespaceMots}[2]', 1),
 ('title page: the title, a narrow face, open-spaced', 'content/00-front-matter.tex',
  '{27.65pt}{0}{\\VUetroit{0.70}{\\textls[36]{\\VUespaceMots{3.11mm}{LINGUO INTERNACIONA IDO}}}}', 1),
 ('half-title: the title lines measured again', 'content/00-front-matter.tex',
  '{10.63pt}{0}{\\VUetroit{0.84}{\\textls[89]{\\VUespaceMots{1.89mm}{KOMPLETA', 1),
 ("titles: the chapter titles' face, narrowed by measure", 'preamble.tex',
  '\\newcommand{\\VUtitreEtroit}{0.871}', 1),
 ('titles: part 1, each narrowed and spaced to 1925', 'content/10-part1.tex',
  '{0}{\\VUetroit{\\VUtitreEtroit}{\\textls[', 23),
 ('titles: part 2, each narrowed and spaced to 1925', 'content/20-part2.tex',
  '{0}{\\VUetroit{\\VUtitreEtroit}{\\textls[', 24),
 ("KONSTATO: the signatures' small capitals narrowed and spaced", 'content/00-front-matter.tex',
  '{F. \\VUetroit{0.745}{\\textls[108]{\\textsc{Schneeberger.}}}}', 1),
 ('checks: check 2 compares each page with its own lines', 'tools/checks.py',
  'got = [_norm(x) for x in (composed[i] if i < len(composed) else [])]', 1),
 ('checks: the hidden mark is not a line of the facsimile', 'tools/checks.py',
  'MARK = hidden_mark()', 1),
 ('checks: a line at an absolute ordinate, looked for where it is set', 'tools/checks.py',
  "ABSOLUTE = {'VUcentreA', 'VUcentreDA', 'VUcaseA'}", 1),
 ('checks: spaces decided after the rejoining, by the line now facing', 'tools/checks.py',
  'BEFORE the shift. At folio 31', 1),
 ('typo: folio 74, note (1) ends on a full stop', 'content/10-part1.tex',
  '\\textit{infanteso}\\VUcorrige{,}{.}', 1),
 ("typo: folio 16, note (4) ends on a full stop", 'content/10-part1.tex',
  '(4) Videz p. 12, ye la 2-ma alineo\\VUcorrige{,}{.}%', 1),
 ('ruling: folio 188, the Finno-Ugric group in quotation marks', 'content/20-part2.tex',
  'grupo \\VUcorrige{(}{« }Finno-ugriana\\VUcorrige{)}{ »}', 1),
 ('typo: folio 191, « vira, virina »', 'content/20-part2.tex',
  'la ridinda uzo di \\textit{vira\\VUcorrige{}{,}}\\nl', 1),
 ("ruling: folio 191, Zamenhof's « ankau », the third ruling", 'content/20-part2.tex',
  'sed \\VUcorrige{ankaù}{ankau} tre', 1),
 ('misreading: folio 16, « puêri, opiniôno », the comma printed', 'content/10-part1.tex',
  'mêa, puêri, opi}\\cc', 1),
 ('ruling: back cover, « da J. Guignon »', 'content/20-part2.tex',
  'Ido-Français}, \\VUcorrige{par}{da} J. \\textsc{Guignon}', 1),
 ('ruling: back cover, « da L. de Beaufront e L. Couturat »', 'content/20-part2.tex',
  '\\textsc{de Beaufront} \\VUcorrige{et}{e}\\nl', 1),
 ('misreading: folio 8, « Sro » in lowercase, outside the small capitals', 'content/00-front-matter.tex',
  'hike Sro \\textsc{Camille Chandelliez}', 1),
 ('typo: folio 12, « ligesar kunfuze », as the source reads', 'content/10-part1.tex',
  '\\VUcorrige{konfuze}{kunfuze}, ma pronuncesar separite', 1),
 ('misreading: folio 15, the e after « sequata da » is bold', 'content/10-part1.tex',
  'sequata da \\VUgras{e} (\\textit{é} F.)', 1),
 ('misreading and ruling: folio 16, « l infinitivo en -ar », -ar alone bold', 'content/10-part1.tex',
  "l'infinitivo en\\VUcorrige{}{ }\\VUgras{-ar}\\nl", 1),
 ('typo: folio 16, « tênua; îlua, êlua, sêxue », the semicolon kept', 'content/10-part1.tex',
  '\\VUgras{tênua; îlua, êlua, \\VUcorrige{sêxuo}{sêxue},', 1),
 ('ruling: folio 16, the seventh day, « merkûrdio », the list on two lines', 'content/10-part1.tex',
  '{\\VUgras{sûndio, lûndio, mârdio, merkûrdio, jôvdio, venêrdio, satûr}\\cc', 1),
 ('ruling: folio 16, the note rule one leading lower for the extra line', 'content/10-part1.tex',
  '\\VUnotes{\\VUcorrige{107.97mm}{111.48mm}}{%', 1),
 ('typo: folio 16, note (3), « lundio, merkurdio »', 'content/10-part1.tex',
  '\\textit{sundio, lundio\\VUcorrige{.}{,} merkurdio', 1),
 ('ruling: folio 93, the Italian « orsù » moved from S. to I.', 'content/10-part1.tex',
  '\\textit{ebbene! andiamo!\\VUcorrige{}{ orsù!}} --- S. \\textit{\\VUcorrige{orsu! }{}pues!}', 1),
 ('misreading: folio 22, § 11, « femino » roman, « infanto » bold', 'content/10-part1.tex',
  '\\VUgras{infanto} ne indikas maskulo plu multe kam\\nl\nfemino; e tale', 1),
 ('typo: folio 28, « (strikte) ento, individuo povra »', 'content/10-part1.tex',
  '(strikte\\VUcorrige{}{)} \\textit{ento, individuo povra}', 1),
 ('Markdown: the paragraphs of a note kept apart, not welded', 'tools/machine_readable.py',
  "h = re.sub(r'</p>\\s*<p\\b[^>]*>', '\\n\\n', h)", 1),
 # THE MARKDOWN CARRIES WHAT THE BOOK SETS APART: its tables, centred
 # lines, subheadings, signatures, asterisms and the notice of folio 224,
 # which it dropped from the first; and § 28, which opens the table of
 # folio 31, is found by temi.py at last.
 ('Markdown: nine kinds of block, not three', 'tools/machine_readable.py',
  "KINDS = ('tit', 'p', 'noto', 'cen', 'sub2', 'fer', 'orn', 'avizo', 'rangi')", 1),
 ('Markdown: the personal pronouns of folio 32', 'gramatiko.md',
  '| 1-ma persono\u202f: | **me** (1) | **ni** |', 1),
 ('Markdown: the subtitle of an appendix, under its title', 'chapitri/l-acentizo-en-ido.md',
  "# L'ACENTIZO EN IDO\n\n*(Apendico 1ma.)*\n\nEk *Kompleta", 1),
 ('temi: § 28 opens the table of folio 31', 'tools/temi.py',
  'm = PARAGRAPH.match(b) or TABLE_PARAGRAPH.match(b)', 1),
 # The index counts the unnumbered text in CHARACTERS, and said bytes.
 ('temi: the unnumbered text counted in « signi », not « okteti »', 'tools/temi.py',
  "'numerizas omno** : %s bloki, %s signi, ne portas numero", 1),
 # Folio 227, the TABELO: « od od », a word printed twice, ruled « o od »
 # (docs/journal.md, « A word printed twice »).
 ('typo: folio 227, the TABELO\'s « o od »', 'content/20-part2.tex',
  '{\\VUcorrige{od}{o} od}{89}', 1),
 # Leaf 229, the TABELO: « Pronunco dil konsonanti e digrami ... 13 »,
 # the chapter opening on folio 12, ruled « 12 » (docs/journal.md, « The
 # TABELO's page numbers, against the book »).
 ('typo: the TABELO sends « Pronunco dil konsonanti e digrami » to folio 12', 'content/20-part2.tex',
  '{\\VUgras{Pronunco dil konsonanti e digrami}}{\\VUcorrige{13}{12}}', 1),
 # Folio 46, note (4): « la 7-ma apendico » for the verbal s, argued in
 # the sixth, ruled « 6-ma » (docs/journal.md, « The book's references
 # to itself »).
 ('typo: folio 46 sends the verbal s to the sixth appendix', 'content/10-part1.tex',
  'videz la \\VUcorrige{7}{6}-ma apendico', 1),
 # Folio 120: the bracket ruled on 27 November closed after the call,
 # « gardenala (3)). »; moved before it, as the print sets a bracket and
 # a call 39 times out of 39 (docs/journal.md, « The bracket before the
 # call »).
 ('brackets: folio 120, « pordo gardenala) (3). »', 'content/20-part2.tex',
  '\\VUgras{pordo gardenala}\\VUcorrige{}{)} (3).', 1),
 # Folios 17, 95, 96: MISREADINGS found checking the book's numbers
 # (docs/journal.md, « The book's numbers »), each on its spread.
 ('misreading: folio 17, « Kompreneble en », the adverb', 'content/10-part1.tex',
  'e. c. --- Kompreneble en\\nl', 1),
 ('misreading: folio 95, note (1), « Kompreneble la acento »', 'content/10-part1.tex',
  '(1) Kompreneble la acento tonika', 1),
 ("misreading: folio 95, « dek-e-un », the hyphen the word's own", 'content/10-part1.tex',
  '\\VUgras{dek-}\\nl\n\\VUgras{e-un, dek-e-du', 1),
 ('misreading: folio 96, note (1), the first motive « 1. »', 'content/10-part1.tex',
  '1. Ica aranjo konservas', 1),
 # Folio 98: two numbers of the print ruled corrected (docs/journal.md,
 # « The book's numbers »).
 ('typo: folio 98, 246 read « duacent e quaradek e sis »', 'content/10-part1.tex',
  'per duacent \\VUcorrige{a}{e} quaradek e sis}', 1),
 ('typo: folio 98, « micentope (kinadekope) », fifty', 'content/10-part1.tex',
  '(\\VUcorrige{dek e kinope}{kinadekope})', 1),
 # temi/pasivo.md: the passive's own forms, ruled in as search terms
 # (docs/journal.md, « The passive's own forms »).
 ('temi: pasivo searches the forms of amar and finar too', 'tools/temi.py',
  "r'\\bpasiv|\\bam[ai]ta\\b|\\bfin[ai]ta\\b'", 1),
 # Folio 96: « = 3,14159... » opened its line on nothing; ruled « π ».
 ('ruling: folio 96, « π = 3,14159... »', 'content/10-part1.tex',
  '\\VUcorrige{\\hphantom{π}}{π} = 3,14159...', 1),
 # Folio 96: « exemple : » is a justified line of its paragraph, not
 # the paragraph's last (docs/journal.md, « Exemple : π, one paragraph »).
 ('misreading: folio 96, « exemple : » runs on into « π = »', 'content/10-part1.tex',
  'o senfina, exemple :\\nl\n\\VUcorrige{\\hphantom{π}}{π}', 1),
 ("preamble: « π » drawn from mathdesign's Charter italic", 'preamble.tex',
  '\\DeclareUnicodeCharacter{03C0}{\\VUpi}', 1),
 ("PDF/A-1: π's metric, its width the Type 1 program's", 'fonts/vupi.pl',
  '(CHARWD R 0.707)', 1),
 ("PDF/A-1: π's metric, made at every build", 'build.mk',
  'pltotf fonts/vupi.pl vupi.tfm', 1),
 # THE SECOND TYPO LIST, put to the commissioner item by item
 # (docs/journal.md, « The second typo list »).
 ('ruling: folio 27, « Voronej »', 'content/10-part1.tex',
  '\\VUcorrige{Voronef}{Voronej}', 1),
 ('ruling: folio 31, « La sufixi -er ed -est »', 'content/10-part1.tex',
  '\\VUcorrige{sufixe}{sufixi}', 1),
 ('misreading: folio 30, « Ma kompreneble »', 'content/10-part1.tex',
  'Ma kompreneble, en fami\\cc', 1),
 ('misreading: folio 32, « suficas komplete »', 'content/10-part1.tex',
  'suficas komplete.', 1),
 ('misreading: folio 86, « suficas por sugestar »', 'content/10-part1.tex',
  'suficas por sugestar lu.', 1),
 ('misreading: folio 113, « konve- / nanta »', 'content/10-part1.tex',
  'uzar konve\\cc\nnanta', 1),
 ('misreading: folio 157, « agez por ke ni enirez »', 'content/20-part2.tex',
  '\\textit{agez por ke ni enirez.}', 1),
 ('ruling: folio 43, « nedeterminita »', 'content/10-part1.tex',
  '\\VUcorrige{nederminita}{nedeterminita}', 1),
 ('ruling: folio 56, « la helpolinguo »', 'content/10-part1.tex',
  '\\VUcorrige{helpolingo}{helpolinguo}', 1),
 ('ruling: folio 103, « Pilatus a Iesu-Kristo »', 'content/10-part1.tex',
  '\\VUcorrige{à}{a} Iesu-Kristo', 1),
 ('ruling: folio 106, « Me judikas lu kom benigna »', 'content/10-part1.tex',
  '\\VUcorrige{judicas}{judikas}', 1),
 ('ruling: folio 121, « partikulo nevariebla »', 'content/20-part2.tex',
  '\\VUcorrige{nevarieba}{nevariebla}', 1),
 ('ruling: folio 209, « pri- / zentas os », the fifth prizent-', 'content/20-part2.tex',
  '\\VUcorrige{pre}{pri}\\cc\nzentas', 1),
 ('ruling: folio 216, « adverbo relatanta la verbo »', 'content/20-part2.tex',
  '\\VUcorrige{relanta}{relatanta}', 1),
 ('ruling: folio 219, « ol dicas, ke la sequanta frazo »', 'content/20-part2.tex',
  '\\VUcorrige{dikas}{dicas}', 1),
 ('ruling: folio 225, TABELO « Demonstrativ adjektivi-pronomi »', 'content/20-part2.tex',
  '\\VUcorrige{Demonstativ}{Demonstrativ}', 1),
 ('ruling: folio 14, « uzanta ta litero, qua sonas k »', 'content/10-part1.tex',
  'ta \\VUcorrige{letro}{litero}, qua sonas', 1),
 ('ruling: folio 206, « prenis ta litero por la pluralo »', 'content/20-part2.tex',
  'ta \\VUcorrige{letro}{litero} por la pluralo', 1),
 ('ruling: folio 54, « pro quo vi interdisputas »', 'content/10-part1.tex',
  'pro \\VUcorrige{que}{quo} vi interdisputas', 1),
 ("misreading: folio 54, note (1), « On ne obliviez l'uzo »", 'content/10-part1.tex',
  "(1) « On ne obliviez l'uzo tre komoda", 1),
 ('misreading: folio 56, note (1), « li recevas olu »', 'content/10-part1.tex',
  'olu (v. § 52).%', 1),
 ('ruling: folio 58, « granda quanteso o grado »', 'content/10-part1.tex',
  '\\VUcorrige{a}{o} grado : \\VUgras{vu laboris', 1),
 ('ruling: folio 74, « mult altra prepozicioni, kazo-limiti »', 'content/10-part1.tex',
  'altra \\VUcorrige{propozicioni}{prepozicioni}, kazo-limiti', 1),
 ('ruling: folio 86, « preferez la prepozicioni primitiva »', 'content/10-part1.tex',
  'preferez la \\VUcorrige{propozicioni}{prepozicioni} primitiva', 1),
 ('ruling: folio 81, « kontigueso o kontakto »', 'content/10-part1.tex',
  'kontigueso o \\VUcorrige{kontrakto}{kontakto}', 1),
 ('misreading: folio 163, « Karno esas sali- / zebla »', 'content/20-part2.tex',
  '\\textit{zebla} ma ne \\textit{saligebla}', 1),
 ('ruling: folio 187, « la koncio dil skopo vizata »', 'content/20-part2.tex',
  'skopo \\VUcorrige{vizita}{vizata}.', 1),
 ('ruling: folio 221, « kande on parolas ad ulu »', 'content/20-part2.tex',
  'parolas \\VUcorrige{od}{ad} ulu', 1),
 ('ruling: folio 73, note (2), « The government of the people »', 'content/10-part1.tex',
  'The \\VUcorrige{governement}{government} of the people', 1),
 ('ruling: folio 90, « Ke = D. dass »', 'content/10-part1.tex',
  'D. \\textit{\\VUcorrige{das}{dass}}; E. \\textit{that}', 1),
 ('ruling: folio 91, « Quankam = ... E. although, though »', 'content/10-part1.tex',
  'E. \\textit{\\VUcorrige{as though, as if}{although, though}}', 1),
 ("misreading: folio 110, « qu'elle serait ici demain »", 'content/10-part1.tex',
  "qu'\\textit{elle serait ici demain}", 1),
 ('ruling: folio 209, « amasteis, habéis »', 'content/20-part2.tex',
  '\\VUcorrige{amesteis}{amasteis}, \\VUcorrige{habais}{habéis}', 1),
 ('ruling: folio 205, note (1), Meillet « p. 293-299 »', 'content/20-part2.tex',
  'p. 293-\\VUcorrige{599}{299}.', 1),
 ('ruling: folio 37, note (1), « iste, ista, istud Latina e simetra kun ilu, elu, olu) »', 'content/10-part1.tex',
  'da \\textit{iste, ista\\VUcorrige{}{,} istud} Latina\\VUcorrige{)}{} e simetra kun \\textit{i}lu, \\textit{e}lu, \\textit{o}lu).', 1),
 ('ruling: folio 66, « per iro inversa del avanco, desavance : »', 'content/10-part1.tex',
  'desavance\\VUcorrige{)}{} : \\VUgras{Marchar retroe', 1),
 ("ruling: folio 8, the AVERTO's quotation closed, « ed uzar olu. »", 'content/00-front-matter.tex',
  'olu ed uzar olu.\\VUcorrige{}{ »}', 1),
 ('ruling: folio 67, note (1), the » after « ne nur... ma (anke). » taken out', 'content/10-part1.tex',
  '\\textit{ma (anke).}\\VUcorrige{ »}{} La du parti', 1),
 ('misreading: folio 73, note (2), « nam E. dicas by »', 'content/10-part1.tex',
  'nam E. dicas \\textit{by}', 1),
 ("ruling: folio 107, « (quale en l'indikativo), ma »", 'content/10-part1.tex',
  "(quale en l'indikativo),\\VUcorrige{}{ }ma kom", 1),
 ('ruling: folio 139, « ma nur -a. Ex. : »', 'content/20-part2.tex',
  'ma nur \\textit{\\VUcorrige{a-}{-a}}\\VUcorrige{}{.} Ex. :', 1),
 ('ruling: folio 199, « la finalo -u »', 'content/20-part2.tex',
  'finalo\\VUcorrige{-}{} \\VUgras{\\VUcorrige{}{-}u} nule indikas', 1),
 ('ruling: folio 90, « D. ausser wenn »', 'content/10-part1.tex',
  'D. \\textit{\\VUcorrige{ausserwenn}{ausser wenn}}; E.', 1),
 ('ruling: folio 90, « S. exceptuando si »', 'content/10-part1.tex',
  'S. \\textit{\\VUcorrige{exceptuado}{exceptuando} si.}', 1),
 ('misreading: folio 156, « vidar, sendar »', 'content/20-part2.tex',
  'sitiva (\\textit{vidar, sendar}). Lore', 1),
 ('misreading: folio 156, « vidigis mea domo da Ioannes »', 'content/20-part2.tex',
  '\\VUgras{mo da Ioannes} = \\textit{me igis vidata}', 1),
 # Folios 53 to 207: THE UNCLOSED BRACKETS, checked against the page
 # (docs/journal.md, « Unclosed brackets checked against the page »):
 # twelve faults of the print closed where the commissioner ruled, and
 # two typos found on the same spreads. One witness a corrected line:
 # a count of \VUcorrige{}{)} would count the leaf notes that quote it.
 ('brackets: folio 53, « …di la tero). »', 'content/10-part1.tex',
  '\\VUgras{pri la movo (jiro) di la tero\\VUcorrige{.}{}}\\VUcorrige{}{).}', 1),
 ('brackets: folio 65, « (o mem ipse) apud »', 'content/10-part1.tex',
  '(o mem \\textit{ipse}\\VUcorrige{}{)} apud', 1),
 ('brackets: folio 86, « (quale : en montro). »', 'content/10-part1.tex',
  '\\textit{en montro}\\VUcorrige{}{)}.', 1),
 ('brackets: folio 87, « …da plura autori.) »', 'content/10-part1.tex',
  'da plura autori.}\\VUcorrige{}{)}', 1),
 ('brackets: folio 89, « od evidenta.) — »', 'content/10-part1.tex',
  'od evidenta.\\VUcorrige{}{)} ---', 1),
 ('brackets: folio 94, « per un milion) (3). »', 'content/10-part1.tex',
  'per un milion\\VUcorrige{}{)} (3).', 1),
 ('brackets: folio 101, « …kovranta reto). »', 'content/10-part1.tex',
  '\\VUgras{la mondo kovranta reto\\VUcorrige{.}{}}\\VUcorrige{}{).}', 1),
 ('brackets: folio 107, « (il dicis : … e. c.); »', 'content/10-part1.tex',
  '\\VUgras{skribabis}, e. c.\\VUcorrige{}{)};', 1),
 ('brackets: folio 126, « (France distribuer) (1) », « hike »', 'content/20-part2.tex',
  '(France \\textit{distribuer}\\VUcorrige{}{)} (1) \\VUgras{dissendar} = sendar \\VUcorrige{hoke}{hike} ed ibe;', 1),
 ('brackets: folio 197, « komodeso...) »', 'content/20-part2.tex',
  'di praktikal komodeso...\\VUcorrige{}{)}', 1),
 ('brackets: folio 205, « e. c.) (Progreso »', 'content/20-part2.tex',
  '(L.), e. c.\\VUcorrige{}{)} (\\textit{Progreso}', 1),
 ('brackets: folio 207, note (2), « p. 266.) »', 'content/20-part2.tex',
  '69-70, p. 266\\VUcorrige{,}{.)}%', 1),
 ('brackets: folio 207, note (2), « -ats »', 'content/20-part2.tex',
  '\\textit{-asi, -as, \\VUcorrige{}{-}ats, -ais, -mas}', 1),
 # Folios 122-123: THE PREFIX HEADWORDS END IN « -. ». « anti. », « arki. »,
 # « auto. », « bi. » are printed without the hyphen that « bo-. » and the
 # fourteen after it carry; ruled 5 December 2026, set by \VUcorrige. One
 # witness a head, and one for the file names they keep: afixi/anti.md is
 # an address, and the head « anti- » must not move it.
 ('prefix head: folio 122, « anti-. »', 'content/20-part2.tex',
  '\\VUgras{anti\\VUcorrige{}{-}.} --- Ta prefixo esis', 1),
 ('prefix head: folio 123, « arki-. »', 'content/20-part2.tex',
  '\\VUgras{arki\\VUcorrige{}{-}.} --- Ta prefixo, pasable', 1),
 ('prefix head: folio 123, « auto-. »', 'content/20-part2.tex',
  '\\VUgras{auto\\VUcorrige{}{-}.} --- Quale', 1),
 ('prefix head: folio 123, « bi-. »', 'content/20-part2.tex',
  '\\VUgras{bi\\VUcorrige{}{-}.} --- Ta ciencal', 1),
 ('prefix head: the four files keep their addresses', 'tools/afixi.py',
  "'anti-': 'anti',", 1),
 ('typo: folio 207, « pri ca punto. »', 'content/20-part2.tex',
  'pri ca punto\\VUcorrige{}{.}', 1),
 ('second look: folio 171, one stop', 'content/20-part2.tex',
  'bisenca\\VUcorrige{..}{.}', 1),
 ('second look: folio 186, the « -i » bold', 'content/20-part2.tex',
  'En ica lasta linguo, \\VUgras{-i} havas', 1),
 ('second look: folio 75, « en » and « ek » bold in the book', 'content/10-part1.tex',
  'on uzas \\VUgras{en} o \\VUgras{ek}. Ex. :', 1),
 ('second look: folio 141, « -ier » bold in 1925, set italic', 'content/20-part2.tex',
  '\\VUcorrige{\\VUgras{-ier}}{\\textit{-ier}}', 1),
 # Folios 12, 158, 208, 209: THE SPANISH ACCENTS, set by decision. The
 # transcription reads « acuatico », « heroina », « habias »...; that
 # letter stays in the transcription, first argument of \VUcorrige, and the
 # preamble sets the second. Nine words; the macro; the page and check 2
 # reading the same letter as the PDF.
 ('Spanish accents: folio 12', 'content/10-part1.tex',
  '\\VUcorrige{acuatico}{acuático}', 1),
 ('Spanish accents: folios 158, 208, 209', 'content/20-part2.tex',
  '\\VUcorrige{', 8),
 ('Spanish accents: the preamble sets them', 'preamble.tex',
  '\\newcommand{\\VUcorrige}[2]{#2}', 1),
 ('page: correction read as set', 'tools/html.py',
  "'VUcorrige': (2, 1)", 1),
 ('check 2: correction read as set', 'tools/checks.py',
  "'VUcorrige': 1", 1),
 ('clickable references in the Tabelo', 'preamble.tex', '\\VUlienOuvre', 3),
 ('gap before a wide number', 'preamble.tex',
  '\\newcommand{\\VUindexEcart}', 1),
 ('PDF named gramatiko', 'build.mk', 'jobname=gramatiko', 1),
 # The make targets (6 December 2026): the four build steps above were
 # witnessed as « python3 tools/… » until the tools' interpreter became
 # $(PYTHON), repointed then. « all » builds everything produced; « verify »
 # runs what CLAUDE.md asks before a push and holds it to CLAUDE.md's
 # figures; checks.py runs under its own interpreter, which needs cv2.
 ('make: all, the volume then the page and its forms', 'build.mk',
  'all: gramatiko.pdf outputs', 1),
 ('make: verify runs tools/verify.py', 'build.mk',
  'CHECKS_PYTHON=$(CHECKS_PYTHON) $(PYTHON) tools/verify.py', 1),
 ('make: checks under their own interpreter', 'build.mk',
  '\t$(CHECKS_PYTHON) tools/checks.py', 1),
 ('verify: the figures read from CLAUDE.md, not copied', 'tools/verify.py',
  "re.findall(r'^ +python3 tools/(\\w+)\\.py +# (.*)$', claude, re.M)", 1),
 ('verify: without the scan, NOT CHECKED, said so', 'tools/verify.py',
  "not_checked('1 to 7; 8 to 12 raise without the scan", 1),
 ('verify: veraPDF not run is a failure', 'tools/verify.py',
  "ko('NOT CHECKED, which is not a pass: '", 1),
 # Checks 8 to 12 against the scan (6 December 2026): the commissioner's
 # Mac ran them on the whole scan, and its scan/cache ran 9 to 12 here.
 # One fault of the volume -- folio 130's notes 4.7 mm high, set by an
 # ordinate tools/rule.py had moved the wrong way -- and four of the
 # detectors: a band taking the descender of the line above (check 12,
 # folios 35, 48), two slips cancelling (check 11, folio 195), the
 # KONSTATO's lines laid below the text they are written before and the
 # leaf's title taken for a folio, and a line set flush right (check 10,
 # leaf 8, folio 8). verify reads checks 10 and 11's figures from CLAUDE.md.
 ('folio 130: the notes at their measured place', 'content/20-part2.tex',
  '\\begin{VUpage}[134]{130}\n\\VUsautFiletPage{2.86mm}% scan 66.9 px, rule centre to first note baseline\n\\VUnotes{114.31mm}{%', 1),
 ('check 12: a line\'s left edge on its own rows', 'tools/checks.py',
  "_core_x0(leaf, b) - margin >= MIN_INDENT", 1),
 ('check 11: a slipped pairing is not measured', 'tools/checks.py',
  'k = _slipped(fl, cl)', 1),
 ('check 10: absolute lines at their ordinate', 'tools/checks.py',
  'lg = _page_order(pg, lg_text, bands)', 1),
 ('check 10: no folio removed from a leaf without one', 'tools/checks.py',
  "if not raw or not pg['folio']:", 1),
 ('check 10: a line flush right at its recess', 'tools/checks.py',
  "_AU_FER = re.compile(r'\\\\VUauFer\\{([\\d.]+)mm\\}')", 1),
 # Repointed on 6 December 2026: the regex reads « passes » besides
 # « fails on **N** pages », and is split over two lines.
 ('verify: checks 10 and 11 held to CLAUDE.md\'s lines', 'tools/verify.py',
  "(?:passes|fails on '", 1),
 # Check 9 paired some pages one line off, and named each pair after the
 # line under it (journal, « Check 9 pairs its lines as they stand »).
 ('check 9: the fit started from the data', 'tools/pair_up.py',
  'START_SHIFTS = (0, -1, 1, -2, 2, -3, 3, -4, 4)', 1),
 ('check 9: a pair costs its difference of width', 'tools/pair_up.py',
  'e += WIDTH_COST * abs(wf[i] - wc[j])', 1),
 # Repointed on 7 December 2026: the composed widths are wc, the TABELO's
 # rows measured left of their page numbers, and the bands kept, a line
 # added by ruling left out (journal, « Check 9 past a ruled line, and the
 # TABELO's dots »).
 ('check 9: the widths given to the matcher', 'tools/checks.py',
  "[l['x1'] - l['x0'] for l in fl], [wc[j] for j in kept])", 1),
 ('check 9: each pair named after its composed band', 'tools/checks.py',
  'line_of = {j: (k, lg_band[k]) for k, j in enumerate(text_bands)}', 1),
 ('check 9: a line long enough on both pages', 'tools/checks.py',
  '(larg_c > 0.45 * max(wc))', 1),
 # Check 9 pairs folio 16 past its added line, « dio (3). », and judges
 # the TABELO's rows left of their numbers, its dot rows set apart.
 ('check 9: the lines a ruling adds', 'tools/checks.py',
  "'added': '\\x08' in current,", 2),
 ('check 9: the bands under an added line raised', 'tools/checks.py',
  "[(raw[j]['y0'] - shift[j], raw[j]['y1'] - shift[j]) for j in kept]", 1),
 ('check 9: the TABELO left of its numbers', 'tools/checks.py',
  'cut = int(max(l[\'x1\'] for l in raw) - _index_column_px())', 1),
 # Check 11's five pages (journal, « Check 11's five pages, 6 December
 # 2026 »): four set on their measured leading, whites and ordinates, the
 # fifth a weld of the composed page's detection.
 ('check 11: a welded composed band is not measured', 'tools/checks.py',
  'if text_bands != len(lg_all):\n                why = (\'%d composed lines for %d transcribed — two lines \'', 1),
 ('folio 131: its own leading, 10.41 pt', 'content/20-part2.tex',
  '\\VUinterlignePage{10.41pt}\n\n\\VUcontinue\n\\VUgras{bi-,} l\'Akademio (1)', 1),
 ('folio 176: FINO. from where it stands', 'content/20-part2.tex',
  '\\VUcentreA{81.91mm}{10.63pt}{-23}{FINO.}', 1),
 ('folio 183: the rule under its paragraph', 'content/20-part2.tex',
  '\\VUsaut{0.39mm}\n\\VUfilet{7.9mm}\n\\VUsaut{4.50mm}', 1),
 ('folio 22: no white between two notes', 'content/10-part1.tex',
  'samtempe fora e proxima.\n\n(1) Darfas uzesar metafore', 1),
 # Check 11 on the pages whose counts differ (journal, « Check 11 on the
 # pages whose counts differ, 7 December 2026 »): paired on the steps with
 # lines left alone, and the faults they showed set on their measures.
 ('check 11: the pages whose counts differ, paired on the steps', 'tools/checks.py',
  'def _pair_lines(pg, fl, cl, least=0.85):', 1),
 ('check 11: a line added by ruling is not a drift', 'tools/checks.py',
  "_ADDED_LINES = {'16': 'dio (3).'}", 1),
 ('align_notes: the pages whose counts differ', 'tools/align_notes.py',
  'pairs = C._pair_lines(pg, fl, cl)', 1),
 ('align_notes: the search stays on its page', 'tools/align_notes.py',
  "r'(?:(?!\\\\end\\{VUpage\\}).)*?'", 1),
 ('the leading does not open for an exponent', 'preamble.tex',
  '\\newcommand{\\VUinterligneFixe}{\\lineskiplimit=-\\maxdimen\\relax}', 1),
 ('folios 94, 95, 100: exponents within the leading', 'content/10-part1.tex',
  '\\VUinterligneFixe% the exponents do not open the leading (preamble)', 3),
 ('a note leading proper to one page', 'preamble.tex',
  '\\newcommand{\\VUinterligneNotePage}[1]{\\renewcommand{\\VUinterligneNote}{#1}}', 1),
 ('the two leadings are layout, not text', 'tools/checks.py',
  "'VUinterligneNotePage': 1,", 1),
 ('the page reads them as layout', 'tools/html.py',
  "'VUinterligneNotePage': 1, 'VUinterligneFixe': 0,", 1),
 ('folio 65: its notes at 8.35 pt', 'content/10-part1.tex',
  '\\VUinterligneNotePage{8.35pt}\n\\VUsautFiletPage{2.18mm}% scan 61.8 px, rule centre to first note baseline\n\\VUnotes{59.35mm}{%', 1),
 # The notes' leading and the white under their rule, on the baselines
 # (journal, « The notes' leading, on the baselines, 7 December 2026 »):
 # 7.88 pt where 8.01 was never measured on a baseline; the white under
 # the rule set page by page from tools/note_white.py's run on the Mac;
 # eight carded note blocks at their own pitch; four whites in the notes.
 ('the notes\' leading, 7.88 pt', 'preamble.tex',
  '\\newcommand{\\VUinterligneNote}{7.88pt}', 1),
 ('the white under the rule, the page\'s own', 'preamble.tex',
  '\\newcommand{\\VUsautFiletPage}[1]{\\renewcommand{\\VUsautFilet}{#1}}', 1),
 ('the white under the rule is layout', 'tools/checks.py',
  "'VUsautFiletPage': 1,", 1),
 ('the page reads it as layout', 'tools/html.py',
  "'VUinterligneFixe': 0, 'VUsautFiletPage': 1,", 1),
 ('the rule\'s white set on part 1\'s pages', 'content/10-part1.tex',
  '\\VUsautFiletPage{', 68),
 ('the rule\'s white set on part 2\'s pages', 'content/20-part2.tex',
  '\\VUsautFiletPage{', 62),
 ('the rule\'s white set on the front matter', 'content/00-front-matter.tex',
  '\\VUsautFiletPage{', 3),
 ('folios 63, 64, 65, 90: their notes\' own pitch', 'content/10-part1.tex',
  '\\VUinterligneNotePage{', 4),
 ('folios 135, 138, 158, 170, 175: their notes\' own pitch', 'content/20-part2.tex',
  '\\VUinterligneNotePage{', 5),
 ('folio 13: no white in note (1)', 'content/10-part1.tex',
  "%% no white in the facsimile: on the scan the note's pitch is 33.7 px", 1),
 ('folio 23: no white before note (2)', 'content/10-part1.tex',
  '%% no white in the facsimile: on the scan note (2) stands 32.7 px under', 1),
 ('folio 21: the white of the note\'s second paragraph', 'content/10-part1.tex',
  '\\VUblancAlinea\nFine, ka li povus justifikar', 1),
 ('folio 187: the white before the sub-note', 'content/20-part2.tex',
  '\\VUblanc{5.76pt}\n(*) En Espo', 1),
 ('folio 119: its own leading, 10.45 pt', 'content/20-part2.tex',
  '\\VUinterlignePage{10.45pt}\n\n\\VUcontinue\nne darfas formacar', 1),
 ('folio 176: the note on the scan\'s baseline', 'content/20-part2.tex',
  '\\VUsautFiletPage{2.42mm}% scan 62.2 px, rule centre to first note baseline\n\\VUnotes{38.15mm}{%', 1),
 ('folio 122: its own leading, 10.37 pt', 'content/20-part2.tex',
  '\\begin{VUpage}[126]{122}\n\\VUinterlignePage{10.37pt}', 1),
 ('folio 122: the whites around PREFIXI.', 'content/20-part2.tex',
  '\\VUsaut{6.46mm}\n\\VUtitre{10.63pt}{0}{\\VUetroit{\\VUtitreEtroit}{\\textls[34]{PREFIXI.}}}\n\\VUsaut{4.80mm}', 1),
 ('folio 18: the white before section 6', 'content/10-part1.tex',
  '\\VUblanc{6.17pt}% on the photographed spread\'s baselines, 7 December 2026 (check 11)\n6. --- On darfas', 1),
 ('folio 20: the white before section 8', 'content/10-part1.tex',
  '\\VUblanc{5.51pt}% on the photographed spread\'s baselines, 7 December 2026 (check 11)\n8. --- L\'', 1),
 ('folio 23: the white before section 15', 'content/10-part1.tex',
  '\\VUblanc{5.59pt}% on the photographed spread\'s baselines, 7 December 2026 (check 11)\n15. --- Kom honor-titulo', 1),
 ('folio 23: the white before section 16', 'content/10-part1.tex',
  '\\VUblanc{5.35pt}% on the photographed spread\'s baselines, 7 December 2026 (check 11)\n16. --- \\VUgras{Siorino}', 1),
 ('leaf 15: no white inside its note', 'content/10-part1.tex',
  "%% no white in the note: the scan's tops, 1576 to 1903 px", 2),
 ('folio 143: the whites of its paragraphs', 'content/20-part2.tex',
  '\\VUblanc{0.89pt}% on the photographed spread', 1),
 ('folio 181: two whites', 'content/20-part2.tex',
  '\\VUblanc{3.76pt}% on the photographed spread', 1),
 ('folio 194: two whites', 'content/20-part2.tex',
  '\\VUblanc{2.41pt}% on the photographed spread', 2),
 ('folio 204: its rule-less notes set', 'content/20-part2.tex',
  '\\VUnotes[0pt]{148.11mm}{%', 1),
 ('check 10: a band welded by exponents counted for its lines', 'tools/checks.py',
  'def _unweld(bands, start_pos, n_lines):', 1),
 ('cache: the ink filter takes a one-line band for reference', 'tools/cache.py',
  'full = max(single or [l[\'encre\'] for l in raw])', 1),
 ('verify: check 11 expected to pass', 'tools/verify.py',
  "ok('check 11 passes')", 1),
 # The scan's analysis in the repository (journal, « The scan's cache in the
 # repository »): unignored, and present -- folio 130's leaf for one.
 ('scan/cache: not ignored', '.gitignore', '!scan/cache/', 1),
 ('scan/cache: a leaf measured on the scan', 'scan/cache/f0134.json',
  '"leaf": 134, "skew": -0.1, "H": 2064, "W": 1400', 1),
 # One or two note lines, which align_notes leaves alone (journal, « One or
 # two note lines », 7 December 2026): set on the scan and the spread.
 ('folio 12: its note lowered, clear of « Angla give »', 'content/10-part1.tex',
  '\\VUnotes{157.90mm}{%', 1),
 ('folio 12: one white before « g = g », not two', 'content/10-part1.tex',
  '%% One white here, not two, as before « f = f »', 1),
 ('folio 121: its two note lines lowered', 'content/20-part2.tex',
  '\\VUnotes{154.22mm}{%', 1),
 ('folio 127: its note lowered', 'content/20-part2.tex',
  '\\VUnotes{157.48mm}{%', 1),
 ('folio 165: its note lowered', 'content/20-part2.tex',
  '\\VUsautFiletPage{2.43mm}% scan 62.5 px, its pale rule (spread 60.0 + 1.4 = 61.4), rule centre to first note baseline\n\\VUnotes{157.23mm}{%', 1),
 ('folio 172: its note lowered', 'content/20-part2.tex',
  '\\VUnotes{155.95mm}{%', 1),
 ('folio 218: its note raised', 'content/20-part2.tex',
  '\\VUnotes{158.86mm}{%', 1),
 # Ten of the 16 pages note_white.py gives no scan figure, set on the
 # photographed spread (journal, « The rule's white on the spreads »).
 ('the rule\'s white read on the spread, ten pages', 'content/20-part2.tex',
  ' + 1.4 = ', 10),
 ('folio 195: its notes lowered 8 px, against the body on the scan', 'content/20-part2.tex',
  '\\VUnotes{107.58mm}{%', 1),
 ('rule.py --why: which test rejects the rule', 'tools/rule.py',
  "if sys.argv[1:2] == ['--why']:", 1),
 # Eleven of the 16 rules, paler than norm < 185 (journal, « The pale
 # rule »): searched at rule.PALE only where the strict search finds none.
 ('rule.py: the pale rule, where the strict search finds none', 'tools/rule.py',
  'pale = _pale_rule(norm, dark, x0, span[1])', 1),
 # The scan's white on the pages whose pale rule it now finds: seven set
 # from the spread before, and folio 185 (journal, « The pale rule on the
 # scan »).
 ('the rule\'s white read on the scan, its pale rule, eight pages',
  'content/20-part2.tex', 'px, its pale rule', 8),
 ('folio 185: its own white, the scan 5.2 px over the composed',
  'content/20-part2.tex',
  '\\VUsautFiletPage{2.04mm}% scan 57.7 px, its pale rule, rule centre to first note baseline\n\\VUnotes{93.89mm}{%', 1),
 ('rule.py: the pale stroke that reaches furthest, past a speck', 'tools/rule.py',
  'i = int(np.argmax(np.where(k, b, -1)))', 1),
 ('note_white.py: the rule centred at the darkness it was found at',
  'tools/note_white.py', 'dark = norm < f[2]', 1),
 # Folio 136's first line opens on a « = » whose thin bars page.glyph_mask
 # does not keep [or page.text_region after it: which, not measured yet --
 # tools/opening_ink.py] [the mask: 38 x 3 and 37 x 3 px at its threshold,
 # more than twelve times as wide as high -- journal, « The mask drops the
 # « = » for its length »] (journal, « Check 10 reads the ink the mask leaves out »):
 # where the facsimile's first line stands further in than composed, check
 # 10 reads the gap again on the scan's image.
 ('check 10: the gap before a first line read again on the scan', 'tools/checks.py',
  '_seen = (_opening_ink(_f, _fl[_dec], _cx, tol_px)', 1),
 ('check 10: a mark in that gap is 8 px wide at least', 'tools/checks.py',
  '_OPENING_MIN_WIDTH = 8', 1),
 # Check 10 passes on the scan since the same evening, and verify holds it
 # there: CLAUDE.md's « **check 10** passes » is read as well as « flags
 # folio ** N ** » (journal, « Check 10 reads the ink the mask leaves out »).
 ('verify: check 10 may pass', 'tools/verify.py',
  "r'\\*\\*check 10\\*\\* (?:passes|flags folio", 1),
 ('check 11: the notes smoothed apart from the body', 'tools/checks.py',
  'for a, b in _runs(notes, len(res)):', 1),
 ('check 11: which bands are notes', 'tools/checks.py',
  'def _note_flags(pg, raw, pairs):', 1),
 ('_page_order given (y0, y1) bands', 'tools/checks.py',
  "order = _page_order(pg, lg, [(l['y0'], l['y1']) for l in cl[c0:]])", 1),
 ('align_notes: _page_order given (y0, y1) bands', 'tools/align_notes.py',
  "C._page_order(pg, lg, [(l['y0'], l['y1']) for l in cl[c0:]])", 1),
 ('note_white: no « 52 on every page »', 'tools/note_white.py',
  "the pages that carry", 1),
 ('html.py: the template\'s JavaScript \\d escaped', 'tools/html.py',
  "/^\\\\d+$/", 1),
 ('title of folio 3 compressed', 'content/00-front-matter.tex',
  '\\VUetroit{0.72}{\\textls[46]', 1),
 ('KONSTATO compressed', 'content/00-front-matter.tex',
  '\\VUetroit{0.793}', 1),
 ('Averto compressed', 'content/00-front-matter.tex',
  '\\VUetroit{0.822}', 1),
 ('cover title compressed', 'content/00-front-matter.tex',
  '\\VUetroit{0.668}', 1),
 ('PUNTIZADO widened', 'content/20-part2.tex',
  '{\\VUetroit{\\VUtitreEtroit}{\\textls[-10]{PUNTIZADO', 1),
 ('white space of folio 21', 'content/10-part1.tex', '\\VUsaut{6.47mm}', 1),
 ('white space of folio 122', 'content/20-part2.tex', '\\VUsaut{6.46mm}', 1),
 ('white space of folio 169', 'content/20-part2.tex', '\\VUsaut{6.90mm}', 1),
 ('white space of folio 195', 'content/20-part2.tex', '\\VUsaut{11.17mm}', 1),
 ('hidden mark', 'preamble.tex', '\\VUmarqueCachee', 2),
 ('plate at an absolute ordinate', 'preamble.tex', '\\VUplancheA', 2),
 ('portrait set upright (width)', 'preamble.tex',
  '\\VUplancheLargeur}{61.30mm}', 1),
 ('portrait set upright (ordinate)', 'content/00-front-matter.tex',
  '\\VUplancheA{55.88mm}', 1),
 ('vignette set upright', 'content/00-front-matter.tex',
  '\\VUimageA{104.72mm}{22.38mm}', 1),
 # THE PLATES ARE INCLUDED UNDER THEIR ENGLISH NAMES. 23a3d74 moved
 # ornamenti/ to ornaments/ and renamed portreto and vinieto, and the four
 # \includegraphics went on asking for the old files: from then on the
 # volume did not compile, and gramatiko.pdf was the build of 16 August.
 # The SIZES below check the plates themselves; these, that the volume
 # still asks for them where they are.
 ('plates asked for in ornaments/', 'preamble.tex',
  '{ornaments/', 3),
 # Repointed 29 November 2026: the cover asks for \VUvignette, the preamble
 # names the plate -- the redrawing, the cut-out one \renewcommand away.
 ('vignette asked for through \\VUvignette', 'content/00-front-matter.tex',
  '{22.38mm}{\\VUvignette}', 1),
 ('vignette: the redrawing named in the preamble', 'preamble.tex',
  '\\newcommand{\\VUvignette}{ornaments/vignette-3-roboto}', 1),
 ('vignette: the redrawing, lettering in Roboto', 'ornaments/vignette-3-roboto.pdf', None, 0),
 ('vignette: the redrawing, lettering traced', 'ornaments/vignette-3-trace.pdf', None, 0),
 ('vignette: the lettering set on 1925\'s measurements', 'tools/emblem.py',
  'def set_legend', 1),
 # THE FLEURON OF FOLIO 232, TRACED (29 November 2026): the cut-out one
 # \renewcommand away.
 ('fleuron: the tracing named in the preamble', 'preamble.tex',
  '\\newcommand{\\VUfleuronImage}{ornaments/fleuron-232-trace}', 1),
 ('fleuron: laid through \\VUfleuronImage', 'preamble.tex',
  'includegraphics[width=#1]{\\VUfleuronImage}', 1),
 ('fleuron: the tracing itself', 'ornaments/fleuron-232-trace.pdf', None, 0),
 # THE PORTRAIT, DESCREENED AND RESTORED (29 November 2026), with the detail of
 # another print the commissioner supplied; the cut-out one \renewcommand away.
 ('portrait: the restoration named in the preamble', 'preamble.tex',
  '\\newcommand{\\VUportraitImage}{ornaments/portrait-3-restored}', 1),
 ('portrait: both plate macros lay it', 'preamble.tex',
  'includegraphics[width=#1]{\\VUportraitImage}', 2),
 ('portrait: the reading page lays it too, at 32 levels', 'tools/html.py',
  "PORTRAIT = os.path.join(ROOT, 'ornaments', 'portrait-3-restored.png')", 1),
 ('portrait: the other print, the source of the detail', 'ornaments/portrait-memoriam.jpg', None, 0),
 ('portrait: the tool that restores it', 'tools/portrait.py', 'def register', 1),
 ('vignette: the tool that redraws it', 'tools/emblem.py',
  'def symmetric_star', 1),
 ('bookmarks: APENDICI group', 'content/90-marks.tex',
  'count -10 {APENDICI}', 1),
 ('bookmarks: Tabelo page 227', 'content/90-marks.tex',
  'goto page 227 {/Fit} count 0 {TABELO', 1),
 # The tables of contents capitalised as the TABELO (docs/journal.md,
 # « The tables of contents, capitalised as the TABELO »).
 ('bookmarks: a chapter as the TABELO writes it', 'content/90-marks.tex',
  '{Pronunco dil konsonanti e digrami}', 1),
 ('contents: the page names a chapter as the TABELO writes it', 'tools/html.py',
  'def tabelo_case(title):', 1),
 ('contents: held to the TABELO and to the bookmarks at every build', 'tools/html.py',
  'def check_contents(rel, parties):', 1),
 ('contents: a title without its note call, « Averto »', 'tools/html.py',
  'def title_label(tex):', 1),
 ('page: the chain button named by the title alone, no folio, no call',
  'tools/html.py', 'tabelo_case(b.label or plain_text(body))', 1),
 ('page: the folio of a right-aligned line and of an asterism in the margin',
  'tools/html.py', '.fig>.fol:first-child,.fer>.fol:first-child,', 2),
 ('contents: « REGULI DI DERIVADO * » named without its star call',
  'tools/html.py', "return re.sub(r'\\s+\\*+(?=\\.?$)', '', label)", 1),
 ('bookmarks: « Reguli di derivado » without its star call',
  'content/90-marks.tex', '{/Fit} count 0 {Reguli di derivado}', 1),
 ('Markdown: the tables name a chapter without its note call',
  'tools/machine_readable.py', 'def chapter_name(b: dict) -> str:', 1),
 ('temi/: a chapter cited by its name in chapitri/index.md, no call',
  'tools/temi.py', 'names = {h: t for t, h in chapters()}', 1),
 ('page: Introdukto', 'tools/html.py', 'Introdukto', 1),
 ('page: header height measured', 'tools/html.py', 'observerBand', 4),
 ('page: chefa vorti', 'tools/html.py', 'Chefa vorti', 1),
 ('page: en la tota libro', 'tools/html.py', 'tota libro', 1),
 ('page: old anchors caught', 'tools/html.py',
  'function findAnchor', 1),
 ('page: rejoined notes counted', 'tools/html.py', 'n_rejoined', 2),
 ('page: asterism at its white space', 'tools/html.py', 'self.aster', 3),
 ('page: ends of the braces', 'tools/html.py', 'M8.6 1C5.8', 1),
 ('page: notice on the two prepozicioni', 'tools/html.py',
  'ridonas li a la loko', 1),
 # Folio 31: the CLOSING brace. For want of being read, it attached only
 # "maxim" to "de o ek", and the name fell back half a line too high.
 # Three witnesses: the reading of the closing brace, its merging into the
 # group it covers, and the half-height offset in columns.
 ('folio 31: closing brace read', 'tools/html.py',
  'def closers', 1),
 ('folio 31: closing brace merged into the group', 'tools/html.py',
  "ferme_brace", 3),
 # The cell laid half-way between two rows: the set that collects them,
 # and the class the column rendering emits for them. The witness used to
 # count a local variable; a class the page carries is the sturdier anchor.
 ('folio 31: cell at half height in columns', 'tools/html.py',
  "mid.add(", 1),
 ('folio 31: half-height class emitted', 'tools/html.py',
  "'mez'", 1),
 ('folio 31: unbreakable member', 'tools/html.py',
  '.gr-m{white-space:nowrap}', 1),
 ('folio 31: left edge of a group', 'tools/html.py',
  'def edge', 1),
 # Folio 220: the two diagrams are centred on the measure. The mark is
 # set from the scan (equal left and right margins), not by eye; three
 # witnesses, one per piece.
 ('folio 220: centring mark', 'preamble.tex',
  '\\newcommand{\\VUtabloCentrita}', 1),
 ('folio 220: both diagrams marked', 'content/20-part2.tex',
  '\\VUtabloCentrita', 2),
 ('folio 220: centring rendered', 'tools/html.py',
  '.centrita{display:flex', 1),
 # THE BARE ASTERISK is a note mark (leaves 74 and 122), and the call is
 # looked for in the very form the facsimile uses -- "(*)" on leaves 166,
 # 191, 208, the bare asterisk on the other two. Confusing them would
 # break the former.
 ('note with a bare asterisk read', 'tools/html.py',
  "re.match(r'(\\*)', bare)", 1),
 ('call looked for in its own form', 'tools/html.py',
  "note['apel']", 1),
 # Folio 130: the call set BEFORE the head must not hide the headword.
 # The TABELO itself names the chapter's three: equi-, ko-, mono-.
 ('call before the head: headword read', 'tools/html.py',
  'CALL_BEFORE_HEAD', 3),
 # Folio 31: the group carrying a closing brace does not stretch, or the
 # brace is thrown against the right edge of the panel.
 ('closing brace against its members', 'tools/html.py',
  '.gr.gf>.gr-l{flex:0 1 auto}', 1),
 # The headword is judged on what it IS, not on its weight: an example
 # sentence does not open a section, an entry in italic does. Five
 # witnesses, one per piece of the rule.
 ('page: example excluded by its verb', 'tools/html.py',
  'IDO_VERB', 2),
 ('page: non-verbal words spared', 'tools/html.py',
  "NOT_VERBS = {'plus'", 1),
 ('page: head in italic or small capitals', 'tools/html.py',
  'SET_OFF_HEAD', 2),
 ('page: cut at the mark of definition', 'tools/html.py',
  'DEF_CUT', 2),
 ('page: shortened anchor caught', 'tools/html.py',
  "if(id.indexOf(x+'-')===0", 1),
 # TWO CLASSES OF ENTRY, AND ONE CASE FOR EACH. The cited word takes the
 # case of the word -- the facsimile capitalises the entry that OPENS a
 # paragraph and leaves in lower case those that follow ("Interne" folio
 # 62, "extere, supre, infre..." folio 63) -- the five proper names
 # excepted; the section heading keeps its capital. The weight separates
 # them: bold cites, italic and small capitals name. Four witnesses: the
 # rule, the weight returned by `headword()`, the list of proper names,
 # and that of the six headings set in bold.
 ('page: headword in the case of the word', 'tools/html.py',
  'headword_case', 3),
 ('page: weight of the head returned', 'tools/html.py',
  'return t, end, alone', 1),
 ('page: proper names capitalised', 'tools/html.py',
  "PROPER_NAMES = {'Europa'", 1),
 ('page: section headings in bold', 'tools/html.py',
  'BOLD_HEADINGS', 2),
 ('publication: .nojekyll', '.nojekyll', None, 0),
]
SIZES = [('ornaments/portrait-3.png', 724, 1066),
           ('ornaments/portrait-3-restored.png', 1086, 1599),
           ('ornaments/vignette-3.png', 256, 251),
           ('ornaments/fleuron-232.png', 209, 25)]


def main():
    badly = []
    for free, f, ch, n in T:
        p = os.path.join(R, f)
        if not os.path.exists(p):
            badly.append('%-38s FILE MISSING (%s)' % (free, f)); continue
        if ch is None:
            continue
        v = open(p, encoding='utf-8', errors='replace').read().count(ch)
        if v < n:
            badly.append('%-38s %d found, %d expected' % (free, v, n))
    try:
        import cv2
        for f, w, h in SIZES:
            im = cv2.imread(os.path.join(R, f), cv2.IMREAD_UNCHANGED)
            if im is None:
                badly.append('%-38s MISSING' % f); continue
            if (im.shape[1], im.shape[0]) != (w, h):
                badly.append('%-38s %d x %d, expected %d x %d — plate NOT '
                           'SET UPRIGHT?' % (f, im.shape[1], im.shape[0], w, h))
    except ImportError:
        pass
    pdf = os.path.join(R, 'gramatiko.pdf')
    if os.path.exists(pdf):
        r = subprocess.run(['pdfinfo', pdf], capture_output=True, text=True)
        m = re.search(r'Pages:\s+(\d+)', r.stdout)
        if m and m.group(1) != '236':
            badly.append('%-38s %s pages, 236 expected' % ('the volume',
                                                          m.group(1)))
    else:
        badly.append('%-38s MISSING' % 'gramatiko.pdf')
    print('%d witnesses checked' % (len(T) + len(SIZES) + 1))
    if badly:
        print('\n%d IN DEFAULT:' % len(badly))
        for x in badly:
            print('  ' + x)
        return 1
    print('no fix lost.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
