#!/usr/bin/env python3
"""THE SMALL OBJECTS PACKED INTO OBJECT STREAMS -- FROM PDF/A-2 ON, AND THE VOLUME IS PDF/A-1a.

PDF/A-1 is PDF 1.4, which has no object streams: since 29 November 2026
(tools/pdfa.py, PART) the objects stay loose and this is the last write,
by qpdf, and nothing more -- 2,569,462 -> 2,566,314 bytes, where packing
saved 452 KB. OBJECT_STREAMS follows PART: part 2 packs them again.
What follows was written when they were packed.

Run by build.mk last, after tools/pdfa.py. pdflatex packs its small objects
-- the pages, the fonts' descriptors, the annotations, every dictionary and
array that is not a stream -- into compressed object streams. pypdf, which
rewrites the file three times after it (for the spaces, the tags, the
PDF/A metadata), writes none: 3,857 loose objects, the structure tree's
elements most of all, in plain text. qpdf, through pikepdf, packs them
again. See the journal, « What the 2.87 MB were » and « Object streams ».

WHAT IT DOES NOT TOUCH. No stream is decoded or compressed again: the
pages' content, the fonts, the plates and the XMP metadata stay byte for
byte as they were -- the XMP uncompressed, as tools/pdfa.py writes it,
readable by a program that does not inflate. qpdf compresses only the
streams nothing has compressed, and spares the metadata of itself: here,
its own object streams and nothing else.
Two first cuts, given up:
- compress_streams=False, to spare the XMP: qpdf then wrote its OBJECT
  STREAMS uncompressed too, and the 3,857 objects saved 88 KB, the cross-
  reference table and some white space, where they save 452 KB.
- pikepdf left to « fix » the XMP on saving: it wrote the packet again,
  the same statements in another order and without its padding.
  fix_metadata_version=False.
The /ID keeps its first half, pdfTeX's, the file's permanent identifier as
the format means it; the second, which says « this version », is computed
from the content.

Usage: python3 tools/compact.py gramatiko.pdf     (rewrites it in place)
"""
import os
import sys

import pikepdf

from pdfa import PART

# PDF/A-1 IS PDF 1.4, WHICH HAS NO OBJECT STREAMS (veraPDF, rule 6.1.4-3: « Xref streams shall
# not be used »): with the volume PDF/A-1a, the objects stay loose -- 452 KB heavier. Part 2
# and later admit them.
OBJECT_STREAMS = PART != '1'


def compact(path):
    before = os.path.getsize(path)
    tmp = path + '.tmp'
    with pikepdf.open(path) as pdf:
        loose = len(pdf.objects)
        pdf.save(tmp,
                 object_stream_mode=(pikepdf.ObjectStreamMode.generate if OBJECT_STREAMS
                                     else pikepdf.ObjectStreamMode.disable),
                 compress_streams=True,
                 stream_decode_level=pikepdf.StreamDecodeLevel.none,
                 recompress_flate=False,
                 deterministic_id=True,
                 fix_metadata_version=False)
    os.replace(tmp, path)
    print('compact: %s, %d objects %s, %d -> %d bytes'
          % (path, loose, 'into object streams' if OBJECT_STREAMS else 'left loose (PDF/A-%s)' % PART,
             before, os.path.getsize(path)))


if __name__ == '__main__':
    compact(sys.argv[1] if len(sys.argv) > 1 else 'gramatiko.pdf')
