# Compiling the volume: « make -f build.mk ».
# « make -f build.mk checks » reruns the twelve verifications (§ 8).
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
	python3 tools/word_spaces.py gramatiko.pdf
	python3 tools/tags.py gramatiko.pdf
	python3 tools/pdfa.py gramatiko.pdf
	python3 tools/compact.py gramatiko.pdf

# The metric of folio 96's « π », the commissioner's ruling: mathdesign's
# Charter math italic for that one character, its width the Type 1
# program's, or the volume is not PDF/A-1 (fonts/vupi.pl, and the
# preamble at \VUpi). pdflatex finds it in the directory it runs in.
vupi.tfm: fonts/vupi.pl
	pltotf fonts/vupi.pl vupi.tfm

checks: gramatiko.pdf
	python3 tools/checks.py

# PDF/A-1a, checked by veraPDF (Java, fetched by Maven into .verapdf/).
validate: gramatiko.pdf
	sh tools/verapdf.sh gramatiko.pdf

.PHONY: checks validate
