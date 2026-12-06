# Compiling the volume: « make -f build.mk ».
# Everything produced -- the volume, then the page and its machine-readable
# forms: « make -f build.mk all ». And before a push, everything CLAUDE.md
# asks, held to the figures it writes down: « make -f build.mk verify »
# (tools/verify.py). « make -f build.mk checks » reruns the twelve
# verifications alone (§ 8), « validate » veraPDF alone.
# PYTHON is the interpreter of the tools; CHECKS_PYTHON that of
# tools/checks.py, which needs OpenCV (cv2) even for checks 1 to 7 and may
# be another: « make -f build.mk verify CHECKS_PYTHON=/usr/bin/python3.12 ».
PYTHON ?= python3
CHECKS_PYTHON ?= $(PYTHON)

# The PDF carries the name it is published under, and not that of its
# source: « -jobname » is enough, so there is neither a copy to keep up
# to date nor two files of 1.7 MB in the repository. The name matters:
# the reading page and its 1441 folio references all point at
# gramatiko.pdf.
# pdfTeX writes no space character between words; a reader finds them by
# the gaps, and loses them on a line set tight (Apple Books merged folio
# 16's « Ma, pro ke la nomi... »). tools/word_spaces.py writes a real,
# invisible space into every gap of the finished PDF: nothing on the page
# moves. See the journal, « A real space between words ».
# tools/pdfa.py, last, makes the volume PDF/A-1a (2u when it was first
# written, before the tags; 2a until 29 November 2026): the XMP metadata,
# written from the document information as it finally is, and an sRGB
# output intent. See the journal, « PDF/A-2u », « PDF/A-2a » and
# « PDF/A-1a ».
# tools/tags.py, before it, tags the volume -- headings, paragraphs, notes,
# tables, the Tabelo and its links, the portrait; decoration as artifacts;
# a hyphen of division a soft hyphen -- from the transcription as
# tools/html.py reads it: level A. See the journal, « PDF/A-2a » and
# « Tables, the Tabelo's links, the hyphens of division ».
# tools/compact.py, last, writes the file through qpdf and touches no
# stream. It packed the small objects into object streams; PDF/A-1, which
# is PDF 1.4, has none, and with the volume PDF/A-1a it leaves them loose.
# See the journal, « Object streams » and « PDF/A-1a ».
# The plates and ornaments are prerequisites too: the portrait restored a
# second time left the volume « up to date » with the first, the PDF
# being older than no file make knew of.
gramatiko.pdf: main.tex preamble.tex content/*.tex vupi.tfm tools/word_spaces.py tools/tags.py tools/html.py tools/pdfa.py tools/compact.py $(wildcard ornaments/*.pdf ornaments/*.png)
	pdflatex -interaction=nonstopmode -jobname=gramatiko main.tex
	$(PYTHON) tools/word_spaces.py gramatiko.pdf
	$(PYTHON) tools/tags.py gramatiko.pdf
	$(PYTHON) tools/pdfa.py gramatiko.pdf
	$(PYTHON) tools/compact.py gramatiko.pdf

# The metric of folio 96's « π », the commissioner's ruling: mathdesign's
# Charter math italic for that one character, its width the Type 1
# program's, or the volume is not PDF/A-1 (fonts/vupi.pl, and the
# preamble at \VUpi). pdflatex finds it in the directory it runs in.
vupi.tfm: fonts/vupi.pl
	pltotf fonts/vupi.pl vupi.tfm

# The page and its machine-readable forms come from the transcription and
# from nothing else, and in this order: index.html from content/*.tex,
# gramatiko.md and chapitri/ from index.html, temi/ and afixi/ from
# chapitri/. Each tool takes about a second and reads more than make could
# be told of (temi/ is emptied at every run): always rerun, never judged
# « up to date ».
all: gramatiko.pdf outputs

outputs:
	$(PYTHON) tools/html.py
	$(PYTHON) tools/machine_readable.py
	$(PYTHON) tools/temi.py
	$(PYTHON) tools/afixi.py

verify: gramatiko.pdf
	PYTHON=$(PYTHON) CHECKS_PYTHON=$(CHECKS_PYTHON) $(PYTHON) tools/verify.py

checks: gramatiko.pdf
	$(CHECKS_PYTHON) tools/checks.py

# PDF/A-1a, checked by veraPDF (Java, fetched by Maven into .verapdf/).
validate: gramatiko.pdf
	sh tools/verapdf.sh gramatiko.pdf

.PHONY: all outputs verify checks validate
