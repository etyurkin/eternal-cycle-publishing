#!/usr/bin/env python3
"""Generate Open State PDF/EPUB readers from Markdown, stdlib only.

The publish workflow installs no Pandoc/XeLaTeX, so the gallery build
creates these readers itself: EPUB is a zip of XHTML, PDF embeds a
system TrueType font (Cyrillic included) as a CIDFontType2.
"""
import html, re, struct, zipfile, zlib
from io import BytesIO
from pathlib import Path

def md_blocks(text):
    """Yield (kind, text): h1/h2/h3/p/li/quote. Inline markup stripped."""
    blocks, para = [], []
    def flush():
        if para:
            blocks.append(('p', ' '.join(para))); para.clear()
    for raw in text.splitlines():
        line = raw.rstrip()
        s = line.strip()
        if not s:
            flush(); continue
        if re.fullmatch(r'(-{3,}|\*{3,}|_{3,})', s):
            flush(); continue
        m = re.match(r'^(#{1,6})\s+(.*)$', s)
        if m:
            flush(); blocks.append(('h%d' % min(len(m.group(1)), 3), clean(m.group(2)))); continue
        if s.startswith('!['):
            continue
        if s.startswith('|'):
            flush(); blocks.append(('p', clean(s.strip('|').replace('|', ' · ')))); continue
        if re.fullmatch(r'\|?[\s:|-]+\|?', s) and '-' in s:
            continue
        m = re.match(r'^[-*+]\s+(.*)$', s) or re.match(r'^\d+[.)]\s+(.*)$', s)
        if m:
            flush(); blocks.append(('li', clean(m.group(1)))); continue
        if s.startswith('>'):
            flush(); blocks.append(('quote', clean(s.lstrip('> ')))); continue
        para.append(clean(s))
    flush()
    return [(k, t) for k, t in blocks if t.strip()]

def clean(s):
    s = re.sub(r'!\[([^\]]*)\]\([^)]*\)', r'\1', s)
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
    s = re.sub(r'(\*\*|__)(.+?)\1', r'\2', s)
    s = re.sub(r'(\*|_)(.+?)\1', r'\2', s)
    s = s.replace('`', '').replace('\\', '')
    return re.sub(r'\s+', ' ', s).strip()

# ---------- EPUB ----------
def epub_bytes(title, lang, blocks):
    chapters, cur, head = [], [], title
    for kind, text in blocks:
        if kind == 'h2' and cur:
            chapters.append((head, cur)); cur, head = [], text
        cur.append((kind, text))
    if cur:
        chapters.append((head, cur))
    if not chapters:
        chapters = [(title, blocks)]
    items, docs = [], []
    for i, (head, bl) in enumerate(chapters, 1):
        name = 'ch%03d.xhtml' % i
        body = []
        for kind, text in bl:
            tag = kind if kind in ('h1', 'h2', 'h3') else 'p'
            prefix = '• ' if kind == 'li' else ''
            body.append('<%s>%s%s</%s>' % (tag, prefix, html.escape(text), tag))
        doc = ('<?xml version="1.0" encoding="utf-8"?>\n'
               '<html xmlns="http://www.w3.org/1999/xhtml" lang="%s"><head>'
               '<title>%s</title><meta charset="utf-8"/></head><body>%s</body></html>'
               % (lang, html.escape(head), ''.join(body)))
        docs.append((name, doc)); items.append((name, head))
    manifest = ''.join('<item id="%s" href="%s" media-type="application/xhtml+xml"/>'
                       % (n[:-6], n) for n, _ in items)
    spine = ''.join('<itemref idref="%s"/>' % n[:-6] for n, _ in items)
    nav_items = ''.join('<li><a href="%s">%s</a></li>' % (n, html.escape(h)) for n, h in items)
    opf = ('<?xml version="1.0" encoding="utf-8"?>\n'
           '<package xmlns="http://www.idpf.org/2007/opf" unique-identifier="bookid" version="3.0">'
           '<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
           '<dc:identifier id="bookid">urn:eternal-cycle:open-state-%s</dc:identifier>'
           '<dc:title>%s</dc:title><dc:language>%s</dc:language>'
           '<dc:creator>Evgeniy Tyurkin</dc:creator>'
           '<meta property="dcterms:modified">2027-01-02T00:00:00Z</meta></metadata>'
           '<manifest>%s<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/></manifest>'
           '<spine>%s</spine></package>' % (lang, html.escape(title), lang, manifest, spine))
    nav = ('<?xml version="1.0" encoding="utf-8"?>\n'
           '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="%s">'
           '<head><title>%s</title><meta charset="utf-8"/></head><body>'
           '<nav epub:type="toc"><ol>%s</ol></nav></body></html>' % (lang, html.escape(title), nav_items))
    container = ('<?xml version="1.0"?>\n<container version="1.0" '
                 'xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles>'
                 '<rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>'
                 '</rootfiles></container>')
    buf = BytesIO()
    with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr(zipfile.ZipInfo('mimetype'), 'application/epub+zip',
                   compress_type=zipfile.ZIP_STORED)
        z.writestr('META-INF/container.xml', container)
        z.writestr('OEBPS/content.opf', opf)
        z.writestr('OEBPS/nav.xhtml', nav)
        for name, doc in docs:
            z.writestr('OEBPS/' + name, doc)
    return buf.getvalue()

# ---------- PDF ----------
class TTF:
    def __init__(self, data):
        self.data = data
        num = struct.unpack('>H', data[4:6])[0]
        self.tables = {}
        for i in range(num):
            off = 12 + i * 16
            tag = data[off:off+4].decode('latin1')
            _, toff, tlen = struct.unpack('>III', data[off+4:off+16])
            self.tables[tag] = (toff, tlen)
        head = self._t('head'); hhea = self._t('hhea'); maxp = self._t('maxp')
        self.upem = struct.unpack('>H', head[18:20])[0]
        self.bbox = struct.unpack('>hhhh', head[36:44])
        self.num_glyphs = struct.unpack('>H', maxp[4:6])[0]
        self.asc = struct.unpack('>h', hhea[4:6])[0]
        self.desc = struct.unpack('>h', hhea[6:8])[0]
        nlong = struct.unpack('>H', hhea[34:36])[0]
        hmtx = self._t('hmtx')
        self.widths = []
        for g in range(self.num_glyphs):
            idx = min(g, nlong - 1)
            self.widths.append(struct.unpack('>H', hmtx[idx*4:idx*4+2])[0])
        self.cmap = self._cmap()
    def _t(self, tag):
        off, ln = self.tables[tag]
        return self.data[off:off+ln]
    def _cmap(self):
        cmap = self._t('cmap')
        n = struct.unpack('>H', cmap[2:4])[0]
        subs = []
        for i in range(n):
            plat, enc, off = struct.unpack('>HHI', cmap[4+i*8:12+i*8])
            fmt = struct.unpack('>H', cmap[off:off+2])[0]
            subs.append((fmt, plat, enc, off))
        subs.sort(key=lambda s: (0 if s[0] == 12 else 1 if s[0] == 4 else 2,
                                 0 if s[1] == 3 else 1))
        mapping = {}
        for fmt, plat, enc, off in subs:
            if fmt == 12:
                ngroups = struct.unpack('>I', cmap[off+12:off+16])[0]
                for g in range(ngroups):
                    start, end, base = struct.unpack('>III', cmap[off+16+g*12:off+28+g*12])
                    for code in range(start, min(end, start + 0xFFFF) + 1):
                        if code <= 0xFFFF:
                            mapping.setdefault(code, base + code - start)
                return mapping
            if fmt == 4:
                seg2 = struct.unpack('>H', cmap[off+6:off+8])[0]
                seg = seg2 // 2
                ends = struct.unpack('>%dH' % seg, cmap[off+14:off+14+seg2])
                starts_off = off + 16 + seg2
                starts = struct.unpack('>%dH' % seg, cmap[starts_off:starts_off+seg2])
                deltas_off = starts_off + seg2
                deltas = struct.unpack('>%dh' % seg, cmap[deltas_off:deltas_off+seg2])
                range_off = deltas_off + seg2
                ranges = struct.unpack('>%dH' % seg, cmap[range_off:range_off+seg2])
                for i in range(seg):
                    for code in range(starts[i], ends[i] + 1):
                        if code == 0xFFFF:
                            continue
                        if ranges[i] == 0:
                            glyph = (code + deltas[i]) % 65536
                        else:
                            pos = range_off + i * 2 + ranges[i] + (code - starts[i]) * 2
                            glyph = struct.unpack('>H', cmap[pos:pos+2])[0]
                            if glyph:
                                glyph = (glyph + deltas[i]) % 65536
                        if glyph:
                            mapping.setdefault(code, glyph)
                return mapping
        return mapping
    def glyph(self, ch):
        return self.cmap.get(ord(ch), 0)
    def width(self, text, size):
        return sum(self.widths[self.glyph(c)] for c in text) * size / self.upem

_FONT = None
def find_font():
    global _FONT
    if _FONT is not None:
        return _FONT
    preferred = [
        '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',
        '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
        '/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf',
        '/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf',
        '/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf',
    ]
    candidates = [Path(p) for p in preferred if Path(p).is_file()]
    if not candidates:
        candidates = sorted(Path('/usr/share/fonts').rglob('*.ttf'))[:200]
    for path in candidates:
        try:
            font = TTF(path.read_bytes())
        except Exception:
            continue
        if all(font.glyph(c) for c in 'AaАаЯяÉé'):
            _FONT = font
            return font
    raise ValueError('No Cyrillic TrueType font found for Open State PDF')

def wrap(font, text, size, max_w):
    lines, cur = [], ''
    for word in text.split():
        trial = (cur + ' ' + word).strip()
        if cur and font.width(trial, size) > max_w:
            lines.append(cur); cur = word
        else:
            cur = trial
        while font.width(cur, size) > max_w and len(cur) > 1:
            cut = len(cur)
            while cut > 1 and font.width(cur[:cut], size) > max_w:
                cut -= 1
            lines.append(cur[:cut]); cur = cur[cut:]
    if cur:
        lines.append(cur)
    return lines

def pdf_bytes(title, lang, blocks):
    font = find_font()
    W, H, M = 255.0, 453.0, 28.0  # 90x160 mm phone page
    max_w = W - 2 * M
    styles = {'h1': (19, 24, 14), 'h2': (14.5, 19, 12), 'h3': (12.5, 16, 9),
              'p': (11, 15.5, 7), 'li': (11, 15.5, 4), 'quote': (11, 15.5, 7)}
    pages, ops, y = [], [], H - M
    used = set()
    def new_page():
        nonlocal ops, y
        pages.append(ops); ops = []; y = H - M
    def emit(text, size, x):
        glyphs = [font.glyph(c) for c in text]
        used.update(glyphs)
        hexs = ''.join('%04x' % g for g in glyphs)
        ops.append('BT /F1 %.1f Tf %.1f %.1f Td <%s> Tj ET' % (size, x, y, hexs))
    for kind, text in blocks:
        size, leading, after = styles[kind]
        indent = 12 if kind in ('li', 'quote') else 0
        prefix = '• ' if kind == 'li' else ''
        lines = wrap(font, prefix + text, size, max_w - indent)
        need = leading * len(lines) + after
        if kind in ('h1', 'h2') and y < H - M - 40 and need > y - M:
            new_page()
        for line in lines:
            if y - leading < M:
                new_page()
            y -= leading
            emit(line, size, M + indent)
        y -= after
    if ops or not pages:
        pages.append(ops)
    # Assemble objects: 1 catalog, 2 pages, 3 font, 4 descendant, 5 descriptor,
    # 6 font file, 7 tounicode, then page/content pairs.
    objects = {}
    rev = {}
    for code, glyph in font.cmap.items():
        if glyph in used and glyph not in rev:
            rev[glyph] = code
    cmap_lines = ['/CIDInit /ProcSet findresource begin', '12 dict begin',
                  'begincmap', '/CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) '
                  '/Supplement 0 >> def', '/CMapName /Adobe-Identity-UCS def',
                  '/CMapType 2 def', '1 begincodespacerange', '<0000> <FFFF>',
                  'endcodespacerange']
    entries = sorted(rev.items())
    for i in range(0, len(entries), 100):
        chunk = entries[i:i+100]
        cmap_lines.append('%d beginbfchar' % len(chunk))
        for glyph, code in chunk:
            cmap_lines.append('<%04x> <%04x>' % (glyph, code))
        cmap_lines.append('endbfchar')
    cmap_lines += ['endcmap', 'CMapName currentdict /CMap defineresource pop', 'end', 'end']
    widths = ' '.join('%d [%d]' % (g, round(font.widths[g] * 1000 / font.upem))
                       for g in sorted(used))
    scale = 1000 / font.upem
    objects[3] = ('<< /Type /Font /Subtype /Type0 /BaseFont /OpenStateSerif '
                  '/Encoding /Identity-H /DescendantFonts [4 0 R] /ToUnicode 7 0 R >>').encode()
    objects[4] = ('<< /Type /Font /Subtype /CIDFontType2 /BaseFont /OpenStateSerif '
                  '/CIDSystemInfo << /Registry (Adobe) /Ordering (Identity) /Supplement 0 >> '
                  '/FontDescriptor 5 0 R /DW 1000 /W [%s] >>' % widths).encode()
    objects[5] = ('<< /Type /FontDescriptor /FontName /OpenStateSerif /Flags 4 '
                  '/FontBBox [%d %d %d %d] /Ascent %d /Descent %d /CapHeight 700 '
                  '/StemV 80 /FontFile2 6 0 R >>' % (
                      font.bbox[0]*scale, font.bbox[1]*scale, font.bbox[2]*scale,
                      font.bbox[3]*scale, font.asc*scale, font.desc*scale)).encode()
    objects[6] = ('stream', '<< /Length %d /Length1 %d /Filter /FlateDecode >>'
                  % (len(zlib.compress(font.data)), len(font.data)),
                  zlib.compress(font.data))
    cmap_data = '\n'.join(cmap_lines).encode()
    objects[7] = ('stream', '<< /Length %d /Filter /FlateDecode >>' % len(zlib.compress(cmap_data)),
                  zlib.compress(cmap_data))
    page_ids = []
    next_id = 8
    for page_ops in pages:
        content = '\n'.join(page_ops).encode()
        objects[next_id + 1] = ('stream', '<< /Length %d /Filter /FlateDecode >>'
                                % len(zlib.compress(content)), zlib.compress(content))
        objects[next_id] = ('<< /Type /Page /Parent 2 0 R /MediaBox [0 0 %.0f %.0f] '
                            '/Resources << /Font << /F1 3 0 R >> >> /Contents %d 0 R >>'
                            % (W, H, next_id + 1)).encode()
        page_ids.append(next_id); next_id += 2
    objects[2] = ('<< /Type /Pages /Kids [%s] /Count %d >>'
                  % (' '.join('%d 0 R' % i for i in page_ids), len(page_ids))).encode()
    title_hex = title.encode('utf-16-be').hex()
    objects[1] = ('<< /Type /Catalog /Pages 2 0 R /Lang (%s) >>' % lang).encode()
    info_id = next_id
    objects[info_id] = ('<< /Title <%s> /Author (Evgeniy Tyurkin) >>'
                        % ('feff' + title_hex)).encode()
    out = BytesIO(); out.write(b'%PDF-1.5\n%\xe2\xe3\xcf\xd3\n')
    offsets = {}
    for oid in sorted(objects):
        offsets[oid] = out.tell()
        obj = objects[oid]
        if isinstance(obj, tuple):
            out.write(('%d 0 obj\n%s\nstream\n' % (oid, obj[1])).encode())
            out.write(obj[2]); out.write(b'\nendstream\nendobj\n')
        else:
            out.write(('%d 0 obj\n' % oid).encode()); out.write(obj); out.write(b'\nendobj\n')
    xref = out.tell(); count = info_id + 1
    out.write(('xref\n0 %d\n0000000000 65535 f \n' % count).encode())
    for oid in range(1, count):
        out.write(('%010d 00000 n \n' % offsets[oid]).encode())
    out.write(('trailer\n<< /Size %d /Root 1 0 R /Info %d 0 R >>\nstartxref\n%d\n%%%%EOF\n'
               % (count, info_id, xref)).encode())
    return out.getvalue()

def readers(title, lang, md_text):
    blocks = md_blocks(md_text)
    return pdf_bytes(title, lang, blocks), epub_bytes(title, lang, blocks)
