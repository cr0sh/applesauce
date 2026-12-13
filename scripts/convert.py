#!/usr/bin/env python3
"""Mechanically convert an Apple Metal PDF written with numbered headings and a
dotted table of contents (e.g. the Metal Shading Language Specification or the
Metal Performance Primitives Programming Guide) into a hierarchy of Markdown
files.

Usage: convert.py PDF OUT [--title T] [--source S] [--code-fonts Mono,Courier]

Layout:  OUT/README.md                      (index)
         OUT/NN-chapter-slug/README.md      (chapter intro + section links)
         OUT/NN-chapter-slug/X.Y-slug.md    (one file per level-2 section,
                                             deeper headings inside)
         OUT/images/...                     (raster figures, cropped renders)

Dropped as PDF-only navigation: cover, table of contents, lists of
tables/figures, running headers/footers and page numbers.
"""
import re, sys, os, logging, unicodedata, argparse
from collections import defaultdict
import pdfplumber

logging.disable(logging.WARNING)
ap = argparse.ArgumentParser()
ap.add_argument('pdf'); ap.add_argument('out')
ap.add_argument('--title', default='Metal Shading Language Specification')
ap.add_argument('--source', default=None, help='source description for the index page')
ap.add_argument('--code-fonts', default='Mono,Courier',
                help='comma-separated font-name substrings that mark code')
ARGS = ap.parse_args()
PDF, OUT = ARGS.pdf, ARGS.out
CODE_FONTS = [f for f in ARGS.code_fonts.split(',') if f]
pdf = pdfplumber.open(PDF)
NPAGES = len(pdf.pages)

# ---------------------------------------------------------------- TOC
toc = []           # (number, title, page_index)
pending = ''
in_toc = False
for i in range(1, min(12, len(pdf.pages))):
    page_text = pdf.pages[i].extract_text() or ''
    if len(re.findall(r'\.{5,}\s*\d+\s*$', page_text, re.M)) < 3:
        if in_toc: break
        continue
    in_toc = True
    for line in page_text.split('\n'):
        line = line.strip()
        if not line or line == 'Contents' or re.match(r'^Page \d+ of', line) or 'Copyright' in line:
            continue
        line = pending + (' ' if pending else '') + line
        # dot leader; a very long title leaves room for just " . " before the page number
        m = re.match(r'^(\d+(?:\.\d+)*)\s+(.*?)(?:\s*\.{3,}|\s\.)\s*(\d+)$', line)
        if m:
            toc.append((m.group(1), m.group(2).strip(), int(m.group(3)) - 1)); pending = ''
        elif re.match(r'^(Table|Figure) ', line):
            pending = '' if re.search(r'\d+$', line) else line
        elif re.match(r'^\d+(\.\d+)*\s', line):
            pending = line           # wrapped TOC entry
        else:
            pending = (pending + ' ' + line).strip() if pending else ''
FIRST = min(p for _, _, p in toc)

def norm(s):
    s = unicodedata.normalize('NFKC', s).replace('’', "'").replace('“', '"').replace('”', '"')
    return re.sub(r'[^0-9a-z]+', '', s.lower())

# ---------------------------------------------------------------- helpers
def is_mono(fn): return any(f in fn for f in CODE_FONTS)
def is_bold(fn): return 'Bold' in fn

def esc(s):
    s = re.sub(r'[\ue000-\uf8ff]', '', s)   # private-use glyphs (e.g. Apple logo)
    s = s.replace('\\', '\\\\')
    s = re.sub(r'([*_<>\[\]`|])', r'\\\1', s)
    return s

def code_span(s):
    s = s.strip()
    tick = '``' if '`' in s else '`'
    pad = ' ' if s.startswith('`') or s.endswith('`') else ''
    return f'{tick}{pad}{s}{pad}{tick}'

def group_lines(words, tol=2.5):
    words = sorted(words, key=lambda w: (round(w['top']), w['x0']))
    lines = []
    for w in words:
        if lines and abs(lines[-1]['top'] - w['top']) < tol:
            lines[-1]['words'].append(w)
        else:
            lines.append({'top': w['top'], 'words': [w]})
    for l in lines:
        l['words'].sort(key=lambda w: w['x0'])
        ws = l['words']
        l['x0'] = ws[0]['x0']; l['x1'] = max(w['x1'] for w in ws)
        l['bottom'] = max(w['bottom'] for w in ws)
        l['size'] = max(w['size'] for w in ws)
        l['mono'] = all(is_mono(w['fontname']) for w in ws)
        l['bold'] = all(is_bold(w['fontname']) for w in ws)
        l['raw'] = join_plain(ws)
    return lines

def join_plain(ws):
    out = ''
    for i, w in enumerate(ws):
        if i and w['x0'] - ws[i-1]['x1'] > 1.2:
            out += ' '
        out += w['text']
    return out

def render_inline(ws):
    """Words -> markdown: code-font runs become code spans, linked words links."""
    runs = []   # [mono, text, uri]
    for i, w in enumerate(ws):
        sp = i and w['x0'] - ws[i-1]['x1'] > 1.2
        m = is_mono(w['fontname']); u = w.get('uri')
        if runs and runs[-1][0] == m and runs[-1][2] == u:
            runs[-1][1] += (' ' if sp else '') + w['text']
        else:
            if sp and runs: runs[-1][1] += ' '
            runs.append([m, w['text'], u])
    segs = []   # [uri, markdown]
    for m, t, u in runs:
        lead = ' ' if t.startswith(' ') else ''
        trail = ' ' if t.endswith(' ') else ''
        body = code_span(t) if m and t.strip() else esc(t.strip())
        md = lead + body + trail
        if segs and segs[-1][0] == u: segs[-1][1] += md
        else: segs.append([u, md])
    out = ''
    for u, md in segs:
        if u and md.strip():
            lead = ' ' if md.startswith(' ') else ''
            trail = ' ' if md.endswith(' ') else ''
            out += f'{lead}[{md.strip()}]({u}){trail}'
        else:
            out += md
    return out

def code_text(lines):
    """Monospace lines -> preformatted text, indentation from x positions."""
    xs = min(l['x0'] for l in lines)
    cw = []
    for l in lines:
        for w in l['words']:
            if len(w['text']) > 1: cw.append((w['x1'] - w['x0']) / len(w['text']))
    cw = sorted(cw)[len(cw)//2] if cw else 6.6
    out, prev = [], None
    for l in lines:
        if prev is not None:
            gap = l['top'] - prev['bottom']
            h = prev['bottom'] - prev['top']
            for _ in range(min(3, int(gap / (h * 1.2)) if h else 0)):
                out.append('')
        s, col = '', 0
        for w in l['words']:
            target = int(round((w['x0'] - xs) / cw))
            if s and target <= len(s): target = len(s) + 1 if w['x0'] - prev_x1 > 1.2 else len(s)
            s += ' ' * (target - len(s)) + w['text']
            prev_x1 = w['x1']
        out.append(s.rstrip())
        prev = l
    return '\n'.join(out)

# ---------------------------------------------------------------- tables
TS = {'vertical_strategy': 'lines', 'horizontal_strategy': 'lines',
      'snap_tolerance': 5, 'join_tolerance': 5, 'intersection_tolerance': 5}

def cell_md(page, bbox, words):
    x0, top, x1, bottom = bbox
    ws = [w for w in words if w['x0'] >= x0 - 1 and w['x1'] <= x1 + 1
          and w['top'] >= top - 1 and w['bottom'] <= bottom + 1]
    ims = [im for im in page.images if im['x0'] >= x0 - 1 and im['x1'] <= x1 + 1
           and im['top'] >= top - 1 and im['bottom'] <= bottom + 1]
    if not ws: return '✅' * len(ims)
    lines = group_lines(ws)
    if all(l['mono'] for l in lines) and len(lines) > 1:
        return '<br>'.join(code_span(l['raw']).replace('|', '\\|') for l in lines)
    parts = []
    for l in lines:
        t = render_inline(l['words'])
        parts.append(t)
    # join wrapped prose lines with spaces, keep list-ish lines separate
    out = ''
    for i, t in enumerate(parts):
        if i == 0: out = t
        elif lines[i]['mono'] or lines[i-1]['mono'] or t.startswith('•'):
            out += '<br>' + t
        else:
            out += ' ' + t
    return out.replace('|', '\\|')

def table_rows(page, t, words):
    rows = []
    for r in t.rows:
        rows.append([cell_md(page, c, words) if c else None for c in r.cells])
    # drop columns that are entirely None/empty
    keep = [j for j in range(len(rows[0])) if any(r[j] for r in rows)]
    rows = [[(r[j] or '') for j in keep] for r in rows]
    rows = [r for r in rows if any(c for c in r)]
    return rows

def table_md(rows):
    n = max(len(r) for r in rows)
    rows = [r + [''] * (n - len(r)) for r in rows]
    out = ['| ' + ' | '.join(rows[0]) + ' |', '|' + '---|' * n]
    out += ['| ' + ' | '.join(r) + ' |' for r in rows[1:]]
    return '\n'.join(out)

# ---------------------------------------------------------------- page -> blocks
os.makedirs(os.path.join(OUT, 'images'), exist_ok=True)
blocks = []   # dicts: kind in heading/para/code/table/image/caption/bullet

toc_idx = 0
FOUND = set()
def match_heading(text):
    """Return toc entry if text is the next expected heading (allow skipping)."""
    global toc_idx
    nt = norm(text)
    for k in range(toc_idx, min(toc_idx + 4, len(toc))):
        num, title, _ = toc[k]
        if nt == norm(num + title):
            toc_idx = k + 1
            FOUND.add(k)
            return toc[k]
    return None

def fix_links(text):
    # [a](u) [b](u) -> [a b](u): one link broken by a line wrap
    prev = None
    while prev != text:
        prev = text
        text = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)( ?)\[([^\]]+)\]\(\2\)', r'[\1\3\4](\2)', text)
    # move trailing punctuation out of link text
    return re.sub(r'\[([^\]]*?)([.,;:])\]\(([^)\s]+)\)', r'[\1](\3)\2', text)

def attach_links(page, words):
    for h in page.hyperlinks:
        if not h.get('uri'): continue
        for w in words:
            cx, cy = (w['x0'] + w['x1']) / 2, (w['top'] + w['bottom']) / 2
            if h['x0'] - 1 <= cx <= h['x1'] + 1 and h['top'] - 1 <= cy <= h['bottom'] + 1:
                w['uri'] = h['uri'].replace('(', '%28').replace(')', '%29').replace(' ', '%20')

def is_furniture(l, ph):
    return l['top'] < 50 or l['top'] > ph - 45 or re.match(r'^Page \d+ of \d+$', l['raw']) \
        or ('Copyright ©' in l['raw'] and 'Reserved' in l['raw'] and l['top'] > ph - 80)

# trailing legal notice page(s) -> NOTICE.md
LEGAL = {i for i in range(NPAGES - 3, NPAGES)
         if 'No part of this publication may be' in (pdf.pages[i].extract_text() or '')}

img_counter = defaultdict(int)
for pi in range(FIRST, NPAGES):
    if pi in LEGAL and not any(b.get('legal') for b in blocks):
        blocks.append({'kind': 'legal'})
    page = pdf.pages[pi]
    ph = page.height
    words = page.extract_words(extra_attrs=['fontname', 'size'], keep_blank_chars=False,
                               use_text_flow=False, x_tolerance=1.2)
    attach_links(page, words)
    vrules = [r for r in page.rects if r['width'] < 1.5 and r['height'] > 2] + \
             [l for l in page.lines if abs(l['x0'] - l['x1']) < 1]
    hrules = [r for r in page.rects if r['height'] < 1.5 and r['width'] > 2] + \
             [l for l in page.lines if abs(l['top'] - l['bottom']) < 1]
    tables = [] if len(vrules) < 2 or len(hrules) < 2 else page.find_tables({'vertical_strategy': 'explicit', 'horizontal_strategy': 'explicit',
                               'explicit_vertical_lines': vrules, 'explicit_horizontal_lines': hrules,
                               'snap_tolerance': 4, 'join_tolerance': 4, 'intersection_tolerance': 4})
    tables = [t for t in tables if len(t.rows) >= 2 or len(t.rows[0].cells) >= 2]
    vfigs = []
    for t in list(tables):
        cells = [c for r in t.rows for c in r.cells if c]
        filled = [c for c in cells if any(w['x0'] >= c[0]-1 and w['x1'] <= c[2]+1 and w['top'] >= c[1]-1
                                          and w['bottom'] <= c[3]+1 for w in words)]
        if len(cells) >= 12 and len(filled) <= len(cells) * 0.1:
            tables.remove(t)
            b = list(t.bbox)
            for w in words:   # small labels around the drawing belong to it
                if w['size'] < 10 and w['top'] < b[3] + 25 and w['bottom'] > b[1] - 25:
                    b = [min(b[0], w['x0']), min(b[1], w['top']), max(b[2], w['x1']), max(b[3], w['bottom'])]
            for rc in page.rects:
                if rc['top'] >= b[1] - 25 and rc['bottom'] <= b[3] + 25 and rc['width'] < 300:
                    b = [min(b[0], rc['x0']), min(b[1], rc['top']), max(b[2], rc['x1']), max(b[3], rc['bottom'])]
            vfigs.append(b)
    tbboxes = [t.bbox for t in tables]
    def in_box(w, bxs):
        return any(w['x0'] >= b[0] - 2 and w['x1'] <= b[2] + 2 and w['top'] >= b[1] - 2
                   and w['bottom'] <= b[3] + 2 for b in bxs)
    # raster images: group overlapping/adjacent images into figure regions
    regions = []
    for im in page.images:
        b = [im['x0'], im['top'], im['x1'], im['bottom']]
        if b[2] - b[0] < 20 or b[3] - b[1] < 20: continue
        if any(b[0] >= t[0]-2 and b[2] <= t[2]+2 and b[1] >= t[1]-2 and b[3] <= t[3]+2 for t in tbboxes): continue
        for r in regions:
            if b[0] < r[2] + 20 and b[2] > r[0] - 20 and b[1] < r[3] + 20 and b[3] > r[1] - 20:
                r[:] = [min(r[0], b[0]), min(r[1], b[1]), max(r[2], b[2]), max(r[3], b[3])]
                break
        else:
            regions.append(b)
    regions += vfigs
    items = []
    for t in tables:
        items.append((t.bbox[1], 'table', t))
    for r in regions:
        items.append((r[1], 'image', r))
    body = [w for w in words if not in_box(w, tbboxes)]
    lines = [l for l in group_lines(body) if not is_furniture(l, ph)]
    # text inside figure regions (labels) is dropped; the figure is rendered
    lines = [l for l in lines if not any(l['x0'] >= r[0] - 2 and l['x1'] <= r[2] + 2 and
                                          l['top'] >= r[1] - 2 and l['bottom'] <= r[3] + 2 for r in regions)]
    for l in lines:
        items.append((l['top'], 'line', l))
    items.sort(key=lambda x: x[0])
    first_on_page = True
    for _, kind, obj in items:
        if kind == 'table':
            rows = table_rows(page, obj, words)
            if rows:
                blocks.append({'kind': 'table', 'rows': rows, 'cont': first_on_page, 'page': pi})
        elif kind == 'image':
            img_counter[pi] += 1
            name = f'page{pi+1:03d}-{img_counter[pi]}.png'
            pad = 2
            bb = (max(0, obj[0]-pad), max(0, obj[1]-pad), min(page.width, obj[2]+pad), min(ph, obj[3]+pad))
            page.crop(bb).to_image(resolution=150).save(os.path.join(OUT, 'images', name))
            blocks.append({'kind': 'image', 'src': name, 'page': pi})
        else:
            l = obj
            l['page'] = pi
            l['first'] = first_on_page
            blocks.append({'kind': 'line', 'l': l, 'page': pi})
        first_on_page = False

# ---------------------------------------------------------------- lines -> markdown blocks
BODY_X = 72

# headings that wrap onto several lines: merge consecutive large-font lines
merged = []
for b in blocks:
    if (b['kind'] == 'line' and merged and merged[-1]['kind'] == 'line'):
        l, pl = b['l'], merged[-1]['l']
        if (l['size'] >= 11.9 and abs(l['size'] - pl['size']) < 0.5 and l['page'] == pl['page']
                and 0 <= l['top'] - pl['bottom'] < l['size'] * 0.8):
            pl['words'] = pl['words'] + [dict(w, x0=pl['x1'] + 3 + (w['x0'] - l['x0']),
                                              x1=pl['x1'] + 3 + (w['x1'] - l['x0'])) for w in l['words']]
            pl['raw'] = pl['raw'] + ' ' + l['raw']; pl['x1'] = pl['words'][-1]['x1']
            pl['bottom'] = l['bottom']
            continue
    merged.append(b)
blocks = merged
md = []   # (kind, payload) ; kind: H (level,num,title), P text, CODE text, TABLE rows, IMG src
para, code, prev = [], [], None

def flush():
    global para, code
    if para:
        md.append(['P', para]); para = []
    if code:
        md.append(['CODE', code]); code = []

def para_text(lines):
    txt = ''
    for i, l in enumerate(lines):
        t = render_inline(l['words'])
        if not txt: txt = t
        elif txt.endswith('-') and not txt.endswith(' -') and re.match(r'[a-z]', t):
            txt = txt + t  # keep hyphen (could be a real compound)
        else: txt += ' ' + t
    prev = None
    while prev != txt:
        prev = txt
        txt = re.sub(r'(?<!`)`([^`]+)` `([^`]+)`(?!`)', r'`\1 \2`', txt)
    return txt

for b in blocks:
    if b['kind'] == 'table':
        flush()
        rows = b['rows']
        last = md[-1] if md else None
        if b['cont'] and last and last[0] == 'TABLE' and len(last[1][0]) == len(rows[0]):
            if rows[0] == last[1][0]: rows = rows[1:]
            last[1].extend(rows)
        else:
            md.append(['TABLE', rows])
        prev = None; continue
    if b['kind'] == 'legal':
        flush(); md.append(['LEGAL', None]); prev = None; continue
    if b['kind'] == 'image':
        flush(); md.append(['IMG', b['src']]); prev = None; continue
    l = b['l']
    raw = l['raw'].strip()
    h = match_heading(raw) if (l['size'] > 11.5 or l['x0'] < BODY_X + 2) and re.match(r'^\d', raw) else None
    if h:
        flush(); md.append(['H', h]); prev = None; continue
    gap = (l['top'] - prev['bottom']) if prev is not None and prev['page'] == l['page'] else None
    lh = l['bottom'] - l['top']
    # caption (Table N.N. / Figure N.)
    if l['bold'] and re.match(r'^(Table \d+\.\d+\.|Figure \d+\.)', raw):
        flush(); md.append(['CAP', raw]); prev = l; continue
    if l['mono']:
        # monospace line continuing a prose paragraph (wrapped inline code)?
        if para and not code and gap is not None and gap < lh * 0.6 and prev and prev['x1'] > 480 \
                and abs(l['x0'] - para[0]['x0']) < 20 and not raw.endswith((';', '{', '}')):
            para.append(l); prev = l; continue
        if para: md.append(['P', para]); para = []
        if code and gap is not None and gap > lh * 4:
            md.append(['CODE', code]); code = []
        code.append(l); prev = l; continue
    # prose
    if code:
        # page break inside code block: continue only if next line is mono (handled above)
        md.append(['CODE', code]); code = []
    newpara = (not para or (gap is not None and gap > lh * 0.6) or raw[:1] in '•–'
               or (gap is None and para and (para[-1]['x1'] < 440)) )
    if newpara and para:
        md.append(['P', para]); para = []
    para.append(l); prev = l
flush()

# ---------------------------------------------------------------- render + split
def slug(s):
    s = norm_title = re.sub(r'[^\w\s-]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()).strip().lower()
    return re.sub(r'[\s_-]+', '-', s)[:60].strip('-')

def render_block(kind, p, chap):
    if kind == 'P':
        x0 = min(l['x0'] for l in p)
        t = para_text(p)
        if t.startswith('•'):
            indent = '  ' if x0 > BODY_X + 25 else ''
            return indent + '- ' + t.lstrip('•').strip()
        if t.startswith('–') or t.startswith('o '):
            return '  - ' + t[1:].strip()
        return t
    if kind == 'CODE':
        return '```metal\n' + code_text(p) + '\n```'
    if kind == 'TABLE': return table_md(p)
    if kind == 'IMG': return f'![]({"../" if chap else ""}images/{p})'
    if kind == 'CAP': return f'**{esc(p)}**'

files = {}      # path -> list of md strings
order = []
chapters = []   # (num,title,dir,[(num,title,file)])
cur_path, cur_chap = None, None
pre = []        # anything before the first heading (shouldn't happen)
for kind, p in md:
    if kind == 'LEGAL':
        cur_path = 'NOTICE.md'; files[cur_path] = ['# Legal Notice']; continue
    if kind == 'H':
        num, title, _ = p
        depth = num.count('.') + 1
        if depth == 1:
            d = f'{int(num):02d}-{slug(title)}'
            cur_chap = [num, title, d, []]
            chapters.append(cur_chap)
            cur_path = os.path.join(d, 'README.md')
            files[cur_path] = [f'# {num} {esc(title)}']
        elif depth == 2:
            fn = f'{num}-{slug(title)}.md'
            cur_chap[3].append((num, title, fn))
            cur_path = os.path.join(cur_chap[2], fn)
            files[cur_path] = [f'# {num} {esc(title)}']
        else:
            files[cur_path].append('#' * min(6, depth - 1) + f' {num} {esc(title)}')
        continue
    s = render_block(kind, p, True)
    if cur_path is None: pre.append(s)
    else: files[cur_path].append(s)

def nav(chap, idx):
    secs = chap[3]
    parts = [f'[↑ {chap[0]} {esc(chap[1])}](README.md)']
    if idx > 0: parts.insert(0, f'[← {secs[idx-1][0]} {esc(secs[idx-1][1])}]({secs[idx-1][2]})')
    if idx < len(secs) - 1: parts.append(f'[{secs[idx+1][0]} {esc(secs[idx+1][1])} →]({secs[idx+1][2]})')
    return ' · '.join(parts)

for chap in chapters:
    readme = files[os.path.join(chap[2], 'README.md')]
    if chap[3]:
        readme.append('## Sections\n\n' + '\n'.join(f'- [{n} {esc(t)}]({f})' for n, t, f in chap[3]))
    readme.append('[↑ Contents](../README.md)')
    for i, (n, t, f) in enumerate(chap[3]):
        files[os.path.join(chap[2], f)].append('---\n' + nav(chap, i))

# root index
idx = ['# ' + ARGS.title, '',
       '_Mechanically converted from Apple\'s PDF (' + (ARGS.source or os.path.basename(PDF)) + '); '
       'tables, code and headings were reconstructed from page layout and may contain conversion artifacts._']
for chap in chapters:
    idx.append(f'\n## [{chap[0]} {esc(chap[1])}]({chap[2]}/README.md)\n')
    for n, t, f in chap[3]:
        idx.append(f'- [{n} {esc(t)}]({chap[2]}/{f})')
if 'NOTICE.md' in files: idx.append('\n[Legal notice](NOTICE.md)')
files['README.md'] = idx

for path, parts in files.items():
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    parts = [x for x in parts if x is not None and x.strip() != '']
    text = ''
    for i, x in enumerate(parts):
        if i:
            li = lambda y: re.match(r'^\s*- ', y) is not None
            text += '\n' if path == 'README.md' or (li(parts[i-1].split('\n')[-1]) and li(x)) else '\n\n'
        text += x
    text += '\n'
    text = fix_links(text)
    text = re.sub(r'\n{3,}(?![^`]*```)', '\n\n', text)
    with open(full, 'w') as fh: fh.write(text)

missing = [f'{n} {t}' for k, (n, t, _) in enumerate(toc) if k not in FOUND]
print(f'files: {len(files)}, headings found: {len(FOUND)}/{len(toc)}', file=sys.stderr)
for m in missing: print('  missing heading:', m, file=sys.stderr)
matched = set()
print('pre-heading blocks:', len(pre), file=sys.stderr)
