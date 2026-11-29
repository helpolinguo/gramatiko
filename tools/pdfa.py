#!/usr/bin/env python3
"""THE VOLUME IS PDF/A-1a -- PDF/A-2a until 29 November 2026, 2u before the tags.

Run by build.mk last, after pdflatex and tools/word_spaces.py, on the
finished PDF. Measured on the build before (veraPDF 1.28.2, flavour 2u):
six rules failed. Two are mended in the preamble (section 17: the links'
/F, the Unicode of seven CMEX10 glyphs), one in word_spaces.py (the width
of the space glyph), and three here:

  - THE XMP METADATA (rule 6.6.2.1). The catalog had none. The packet is
    written from the document information dictionary AS IT FINALLY IS --
    title, author, subject, keywords, creator, producer and the two dates,
    which PDF/A wants equal in both -- so that the values are written once,
    in the preamble's \\pdfinfo, and copied here, never retyped. It states
    the conformance, part PART, level A when tagged, and the language. Uncompressed, as
    PDF/A wants the metadata stream.
  - THE OUTPUT INTENT (rules 6.2.4.3, DeviceGray and DeviceRGB): the text is
    set in DeviceGray, the three plates were DeviceRGB images, and a device
    colour space is admitted only under an output intent. Since the emblem
    and the fleuron were redrawn and the portrait laid opaque, everything is
    DeviceGray, which PDF/A-1 admits under an output intent too. The profile is
    TeX Live's sRGB.icc (colorprofiles; ICC 2.2, monitor, RGB), found by
    kpsewhich like the space font.

PDF/A-1A SINCE 29 NOVEMBER 2026, the commissioner: « I see no valid reason
not to switch ». « PDF/A-1 is out of reach: the three plates carry a soft
mask » was written here, and was true while they did. Measured against
PDF/A-1a, veraPDF failed four rules of 135, each once: the portrait's soft
mask (6.4-2) and its page's transparency group (6.4-3); the cross-reference
stream (6.1.4-3), tools/compact.py's object streams being PDF 1.5; and
pdfaid:part, 2 (6.7.11-2). The portrait is now grey on white, opaque
(tools/portrait.py); pdfTeX writes PDF 1.4 (preamble, section 17); PART is
1, and tools/compact.py and tools/verapdf.sh follow it. What PDF/A-2 gave
this volume was 452 KB of object streams; the switch costs 320,948 bytes,
the portrait's image being 127,588 lighter as one grey channel (674,795)
than as black ink with a soft mask (802,383). Three entries newer than PDF 1.4 remain, which PDF 1.4 tells a
reader to ignore and veraPDF accepts: /ActualText in a marked-content
property list (PDF 1.5: the 908 soft hyphens and folio 100's « ∛2 »),
/Tabs on the pages with links and /Scope on a table's header cells. A
reader of PDF 1.4 alone would read a soft hyphen as the hyphen it draws.

Usage: python3 tools/pdfa.py gramatiko.pdf     (rewrites it in place)
"""
import os
import re
import subprocess
import sys

import pypdf
from pypdf.generic import (ArrayObject, DecodedStreamObject, DictionaryObject,
                           NameObject, NumberObject, TextStringObject)

PART = '1'                  # PDF/A-1 (29 November 2026); tools/compact.py and verapdf.sh follow it
ICC = 'sRGB.icc'
ICC_NAME = 'sRGB IEC61966-2.1'


def xml(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def iso(date):
    """D:YYYYMMDDHHmmSS followed by Z or +HH'mm' -> ISO 8601, as XMP has it."""
    m = re.match(r"D:(\d{4})(\d{2})(\d{2})(\d{2})(\d{2})(\d{2})(Z|[+-]\d{2}'?\d{2}'?)?", date)
    if not m:
        raise SystemExit('pdfa: a date the information dictionary gives as %r' % date)
    y, mo, d, h, mi, s, tz = m.groups()
    if tz in (None, 'Z'):
        tz = 'Z'
    else:
        digits = tz.replace("'", '')
        tz = '%s:%s' % (digits[:3], digits[3:5])
    return '%s-%s-%sT%s:%s:%s%s' % (y, mo, d, h, mi, s, tz)


def packet(info, lang, conformance):
    def get(k):
        v = info.get(k)
        return str(v) if v is not None else None
    title, author = get('/Title'), get('/Author')
    subject, keywords = get('/Subject'), get('/Keywords')
    creator, producer = get('/Creator'), get('/Producer')
    created, modified = get('/CreationDate'), get('/ModDate')
    out = ['<?xpacket begin="﻿" id="W5M0MpCehiHzreSzNTczkc9d"?>',
           '<x:xmpmeta xmlns:x="adobe:ns:meta/">',
           ' <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">',
           '  <rdf:Description rdf:about=""',
           '    xmlns:pdfaid="http://www.aiim.org/pdfa/ns/id/"',
           '    xmlns:dc="http://purl.org/dc/elements/1.1/"',
           '    xmlns:pdf="http://ns.adobe.com/pdf/1.3/"',
           '    xmlns:xmp="http://ns.adobe.com/xap/1.0/">',
           '   <pdfaid:part>%s</pdfaid:part>' % PART,
           '   <pdfaid:conformance>%s</pdfaid:conformance>' % conformance,
           '   <dc:format>application/pdf</dc:format>']
    if title:
        out.append('   <dc:title><rdf:Alt><rdf:li xml:lang="x-default">%s</rdf:li>'
                   '</rdf:Alt></dc:title>' % xml(title))
    if author:
        out.append('   <dc:creator><rdf:Seq><rdf:li>%s</rdf:li></rdf:Seq></dc:creator>'
                   % xml(author))
    if subject:
        out.append('   <dc:description><rdf:Alt><rdf:li xml:lang="x-default">%s</rdf:li>'
                   '</rdf:Alt></dc:description>' % xml(subject))
    if lang:
        out.append('   <dc:language><rdf:Bag><rdf:li>%s</rdf:li></rdf:Bag></dc:language>'
                   % xml(lang))
    if keywords:
        out.append('   <pdf:Keywords>%s</pdf:Keywords>' % xml(keywords))
    if producer:
        out.append('   <pdf:Producer>%s</pdf:Producer>' % xml(producer))
    # pdf:Trapped is NOT written, though pdfTeX's /Trapped is in the
    # information dictionary: PDF/A-2 does not count it among the predefined
    # properties (veraPDF, rule 6.6.2.3.1), and asks no equivalent of it.
    if creator:
        out.append('   <xmp:CreatorTool>%s</xmp:CreatorTool>' % xml(creator))
    if created:
        out.append('   <xmp:CreateDate>%s</xmp:CreateDate>' % iso(created))
    if modified:
        out.append('   <xmp:ModifyDate>%s</xmp:ModifyDate>' % iso(modified))
        out.append('   <xmp:MetadataDate>%s</xmp:MetadataDate>' % iso(modified))
    out += ['  </rdf:Description>', ' </rdf:RDF>', '</x:xmpmeta>',
            # room for an editor to rewrite the packet in place
            *([' ' * 99] * 20),
            '<?xpacket end="w"?>']
    return '\n'.join(out).encode('utf-8')


def main(path):
    reader = pypdf.PdfReader(path)
    root = reader.trailer['/Root']
    if '/Metadata' in root and b'pdfaid:part' in root['/Metadata'].get_object().get_data():
        print('pdfa: %s already carries its PDF/A identification' % path)
        return
    writer = pypdf.PdfWriter(clone_from=reader, keep_initial_header=True)
    info = reader.trailer['/Info'].get_object()
    lang = str(root['/Lang']) if '/Lang' in root else None
    meta = DecodedStreamObject()
    # LEVEL A when the file is tagged (tools/tags.py ran before), U if not:
    # the level says what the file is, it is not chosen apart from it.
    conformance = 'A' if '/StructTreeRoot' in root else 'U'
    meta.set_data(packet(info, lang, conformance))
    meta[NameObject('/Type')] = NameObject('/Metadata')
    meta[NameObject('/Subtype')] = NameObject('/XML')
    writer._root_object[NameObject('/Metadata')] = writer._add_object(meta)

    icc_path = subprocess.run(['kpsewhich', ICC], capture_output=True, text=True,
                              check=True).stdout.strip()
    icc = DecodedStreamObject()
    with open(icc_path, 'rb') as fh:
        icc.set_data(fh.read())
    icc[NameObject('/N')] = NumberObject(3)
    intent = DictionaryObject({
        NameObject('/Type'): NameObject('/OutputIntent'),
        NameObject('/S'): NameObject('/GTS_PDFA1'),
        NameObject('/OutputConditionIdentifier'): TextStringObject(ICC_NAME),
        NameObject('/Info'): TextStringObject(ICC_NAME),
        NameObject('/RegistryName'): TextStringObject('http://www.color.org'),
        NameObject('/DestOutputProfile'): writer._add_object(icc.flate_encode()),
    })
    writer._root_object[NameObject('/OutputIntents')] = ArrayObject(
        [writer._add_object(intent)])
    tmp = path + '.tmp'
    with open(tmp, 'wb') as fh:
        writer.write(fh)
    os.replace(tmp, path)
    print('pdfa: %s, PDF/A-%s%s metadata and an %s output intent, %d bytes'
          % (path, PART, conformance.lower(), ICC_NAME, os.path.getsize(path)))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'gramatiko.pdf')
