#!/usr/bin/env python3
"""Mechanically convert Apple's Metal Feature Set Tables PDF (a Numbers export)
into Markdown: one file per titled table, with the table split at its group
rows ("Function arguments", "Ordinary 8-bit pixel formats", ...) into
subsections that repeat the column header.

Usage: convert_fst.py PDF OUT [--source S]

Dropped as PDF-only furniture: cover, running footers, page numbers.
The trailing legal page becomes NOTICE.md.
"""
import re, os, logging, unicodedata, argparse
from collections import Counter
import pdfplumber

logging.disable(logging.WARNING)
ap = argparse.ArgumentParser()
ap.add_argument('pdf'); ap.add_argument('out')
ap.add_argument('--title', default='Metal Feature Set Tables')
ap.add_argument('--source', default=None)
ARGS = ap.parse_args()
pdf = pdfplumber.open(ARGS.pdf)


# ---------------------------------------------------------------- helpers
def is_mono(fn): return 'Mono' in fn or 'Courier' in fn
def is_bold(fn): return 'Bold' in fn

def esc(s):
    s = re.sub(r'[-]', '', s)
    s = s.replace('\\', '\\\\')
    return re.sub(r'([*_<>\[\]`|])', r'\\\1', s)

def code_span(s):
    s = s.strip()
    tick = '``' if '`' in s else '`'
    pad = ' ' if s.startswith('`') or s.endswith('`') else ''
    return f'{tick}{pad}{s}{pad}{tick}'

def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    s = re.sub(r'[^\w\s-]', '', s).strip().lower()
    return re.sub(r'[\s_-]+', '-', s)[:60].strip('-')

def attach_links(page, words):
    for h in page.hyperlinks:
        if not h.get('uri'): continue
        uri = h['uri'].replace('(', '%28').replace(')', '%29').replace(' ', '%20')
        for w in words:
            cx, cy = (w['x0'] + w['x1']) / 2, (w['top'] + w['bottom']) / 2
            if h['x0'] - 1 <= cx <= h['x1'] + 1 and h['top'] - 1 <= cy <= h['bottom'] + 1:
                w['uri'] = uri

def group_lines(words, tol=3):
    words = sorted(words, key=lambda w: (w['top'], w['x0']))
    lines = []
    for w in words:
        # superscripts sit higher: compare against line bottom too
        if lines and (abs(lines[-1]['top'] - w['top']) < tol or
                      (w['top'] >= lines[-1]['top'] - 2 and w['bottom'] <= lines[-1]['bottom'] + 1)):
            lines[-1]['words'].append(w)
            lines[-1]['bottom'] = max(lines[-1]['bottom'], w['bottom'])
        else:
            lines.append({'top': w['top'], 'bottom': w['bottom'], 'words': [w]})
    for l in lines:
        l['words'].sort(key=lambda w: w['x0'])
        ws = l['words']
        l['x0'] = ws[0]['x0']; l['x1'] = max(w['x1'] for w in ws)
        l['size'] = max(w['size'] for w in ws)
        for w in ws:
            w['sup'] = w['size'] < l['size'] * 0.8 and re.fullmatch(r'[\d,]+', w['text']) is not None
        l['bold'] = all(is_bold(w['fontname']) for w in ws if not w['sup'])
        l['raw'] = ' '.join(w['text'] for w in ws)
    return lines

def render_inline(ws):
    """Words -> markdown with code spans, links and <sup> footnote markers."""
    runs = []   # [kind, text, uri]  kind: 'code' | 'text' | 'sup'
    for i, w in enumerate(ws):
        sp = i and w['x0'] - ws[i-1]['x1'] > 1.2
        kind = 'sup' if w.get('sup') else ('code' if is_mono(w['fontname']) else 'text')
        u = w.get('uri')
        if runs and runs[-1][0] == kind and runs[-1][2] == u and kind != 'sup':
            runs[-1][1] += (' ' if sp else '') + w['text']
        else:
            if sp and runs: runs[-1][1] += ' '
            runs.append([kind, w['text'], u])
    segs = []
    for kind, t, u in runs:
        lead = ' ' if t.startswith(' ') else ''
        trail = ' ' if t.endswith(' ') else ''
        if kind == 'sup':
            body = f'<sup>{t.strip()}</sup>'; lead = ''
            if segs: segs[-1][1] = segs[-1][1].rstrip()
        elif kind == 'code' and t.strip():
            body = code_span(t)
        else:
            body = esc(t.strip())
        md = lead + body + trail
        if segs and segs[-1][0] == u and u: segs[-1][1] += md
        else: segs.append([u, md])
    out = ''
    for u, md in segs:
        if u and md.strip():
            lead = ' ' if md.startswith(' ') else ''
            trail = ' ' if md.endswith(' ') else ''
            out += f'{lead}[{md.strip()}]({u}){trail}'
        else:
            out += md
    return re.sub(r',?</sup><sup>', ',', out.strip())

def fix_links(text):
    prev = None
    while prev != text:
        prev = text
        text = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)( ?)\[([^\]]+)\]\(\2\)', r'[\1\3\4](\2)', text)
    return re.sub(r'\[([^\]]*?)([.,;:])\]\(([^)\s]+)\)', r'[\1](\3)\2', text)

def inside(w, b, pad=1):
    cx, cy = (w['x0'] + w['x1']) / 2, (w['top'] + w['bottom']) / 2
    return b[0] - pad <= cx <= b[2] + pad and b[1] - pad <= cy <= b[3] + pad

def cell_md(ws, bbox):
    if not ws: return ''
    lines = group_lines(ws)
    width = bbox[2] - bbox[0]
    out = ''
    for i, l in enumerate(lines):
        t = render_inline(l['words'])
        if i == 0: out = t
        elif (lines[i-1]['x1'] - lines[i-1]['x0'] > width * 0.7 and lines[i-1]['x1'] > bbox[2] - width * 0.3
              and not lines[i-1]['raw'].endswith(':')):
            out += ' ' + t          # wrapped prose
        else:
            out += '<br>' + t       # stacked values
    return out.replace('|', '\\|')

def is_furniture(l, page):
    return (re.search(r'Page \d+ of \d+', l['raw']) or 'All Rights Reserved' in l['raw']
            or l['top'] > page.height - 30)


# ---------------------------------------------------------------- tables
def find_tables(page, words):
    vr = [r for r in page.rects if r['width'] < 1.5 and r['height'] > 2] + \
         [l for l in page.lines if abs(l['x0'] - l['x1']) < 1]
    hr = [r for r in page.rects if r['height'] < 1.5 and r['width'] > 2] + \
         [l for l in page.lines if abs(l['top'] - l['bottom']) < 1]
    if len(vr) < 2 or len(hr) < 2: return []
    # columns are drawn with alternating cell fills, not rules: use fill edges
    c = Counter()
    for r in page.rects:
        if r['width'] > 2 and r['height'] > 2:
            c[round(r['x0'])] += 1; c[round(r['x1'])] += 1
    xs = sorted(x for x, n in c.items() if n >= 4)
    # link underlines are thin rects too: keep only rules that meet a column edge
    edges = xs + [r['x0'] for r in vr]
    hr = [r for r in hr if any(abs(r['x0'] - x) < 2.5 for x in edges) and any(abs(r['x1'] - x) < 2.5 for x in edges)]
    if len(hr) < 2: return []
    ts = {'vertical_strategy': 'explicit', 'horizontal_strategy': 'explicit',
          'explicit_vertical_lines': vr + [float(x) for x in xs],
          'explicit_horizontal_lines': hr,
          'snap_tolerance': 3, 'join_tolerance': 3, 'intersection_tolerance': 3}
    out = []
    for t in page.find_tables(ts):
        rows = []
        for r in t.rows:
            cells = [c for c in r.cells]
            if not any(cells): continue
            rbox = (min(c[0] for c in cells if c), min(c[1] for c in cells if c),
                    max(c[2] for c in cells if c), max(c[3] for c in cells if c))
            rws = [w for w in words if inside(w, rbox)]
            if not rws: continue
            col_boxes = [c for c in cells if c]
            first = col_boxes[0]
            data_l, data_r = first[2], rbox[2]
            first_ws = [w for w in rws if inside(w, first)]
            data_ws = [w for w in rws if not inside(w, first)]
            bounds = [c[2] for c in col_boxes[1:-1]]
            crosses = any(w['x0'] < b - 2 and w['x1'] > b + 2 for w in data_ws for b in bounds)
            merged_fill = len(col_boxes) > 2 and any(
                f['width'] > 2 and f['height'] > 4 and f['top'] <= rbox[1] + 3 and f['bottom'] >= rbox[3] - 3
                and f['x0'] <= data_l + 3 and f['x1'] >= data_r - 3 and f['x1'] - f['x0'] < page.width * 0.9
                for f in page.rects) or (len(col_boxes) == 2 and any(
                f['width'] > 2 and f['height'] > 4 and f['top'] <= rbox[1] + 3 and f['bottom'] >= rbox[3] - 3
                and f['x0'] <= rbox[0] + 3 and f['x1'] >= rbox[2] - 3 and f['x1'] - f['x0'] < page.width * 0.9
                for f in page.rects))
            trivial = not any(re.search(r'\w', w['text']) for w in data_ws)
            row = {'cells': [], 'bold': bool(rws) and all(is_bold(w['fontname']) for w in rws if
                                                        w['size'] > 8)}
            if crosses or trivial or merged_fill:
                row['group'] = cell_md(first_ws, first)
                desc = cell_md(data_ws, (data_l, rbox[1], data_r, rbox[3]))
                nosup = lambda x: re.sub(r'\W', '', re.sub(r'<sup>.*?</sup>', '', x))
                row['desc'] = '' if nosup(desc) == nosup(row['group']) or not nosup(desc) else desc
                if len(col_boxes) == 2 and merged_fill:   # title spanning a 2-column table
                    row['group'] = cell_md(rws, rbox); row['desc'] = ''
            else:
                row['cells'] = [cell_md([w for w in rws if inside(w, c)], c) for c in col_boxes]
            rows.append(row)
        if rows: out.append((t.bbox, rows))
    return out


# ---------------------------------------------------------------- pages -> sections
LEGAL = {i for i in range(len(pdf.pages) - 2, len(pdf.pages))
         if 'No part of this publication may be' in (pdf.pages[i].extract_text() or '')}
sections = []      # {'title', 'parts': [...]}
notice = []
cur = None
header = None      # current table header (list of cells)
open_table = None  # list of row lists being accumulated (the current markdown table)

def emit(md):
    cur['parts'].append(md)

def close_table():
    global open_table
    if open_table and len(open_table) > 1:
        n = max(len(r) for r in open_table)
        rows = [r + [''] * (n - len(r)) for r in open_table]
        md = ['| ' + ' | '.join(rows[0]) + ' |', '|' + '---|' * n]
        md += ['| ' + ' | '.join(r) + ' |' for r in rows[1:]]
        emit('\n'.join(md))
    open_table = None

def flush_para(buf):
    if not buf: return
    t = ' '.join(buf)
    emit(t)
    buf.clear()

for pi in range(1, len(pdf.pages)):
    page = pdf.pages[pi].dedupe_chars()
    words = page.extract_words(extra_attrs=['fontname', 'size'], x_tolerance=1.2)
    attach_links(page, words)
    if pi in LEGAL:
        lines = [l for l in group_lines(words) if not is_furniture(l, page)]
        buf = []
        for i, l in enumerate(lines):
            if i and l['top'] - lines[i-1]['bottom'] > 6 and buf:
                notice.append(' '.join(buf)); buf = []
            buf.append(render_inline(l['words']))
        if buf: notice.append(' '.join(buf))
        continue
    tables = find_tables(page, words)
    tboxes = [b for b, _ in tables]
    body = [w for w in words if not any(inside(w, b, 2) for b in tboxes)]
    lines = [l for l in group_lines(body) if not is_furniture(l, page)]
    items = [(l['top'], 'line', l) for l in lines] + [(b[1], 'table', rows) for b, rows in tables]
    items.sort(key=lambda x: x[0])
    # a title further down the page owns the text above it (e.g. an intro)
    tix = [i for i, it in enumerate(items) if it[1] == 'line' and it[2]['size'] >= 17 and it[2]['bold']]
    if tix and tix[0] > 0:
        items.insert(0, items.pop(tix[0]))
    buf, prev = [], None
    bullet_x = min([l['x0'] for l in lines if l['raw'].startswith('•')] or [0])
    for _, kind, obj in items:
        if kind == 'line':
            l = obj
            if l['size'] >= 17 and l['bold']:
                flush_para(buf)
                if cur: close_table()
                cur = {'title': l['raw'], 'parts': []}
                sections.append(cur); header = None; prev = None
                continue
            close_table()
            t = render_inline(l['words'])
            gap = l['top'] - prev['bottom'] if prev else 99
            new = (gap > l['size'] * 0.5 or t.startswith('•') or re.match(r'^\d+\.\s', l['raw'])
                   or (l['bold'] and len(l['words']) <= 3))
            if new: flush_para(buf)
            if t.startswith('•'):
                t = ('  ' if l['x0'] > bullet_x + 6 else '') + '- ' + t.lstrip('•').strip()
            elif l['bold'] and len(l['words']) <= 3 and not buf:
                t = f'**{t}**'
            buf.append(t)
            if l['bold'] and len(l['words']) <= 3: flush_para(buf)
            prev = l
            continue
        # table
        flush_para(buf); prev = None
        rows = obj
        # header rows: consecutive all-bold rows at the top of a table or right after
        # a group row; group rows become subheadings and restart the table
        def hdr_join(col):
            seen, out = set(), []
            for x in col:
                key = re.sub(r'<sup>.*?</sup>', '', x).strip()
                if x and key not in seen:
                    seen.add(key); out.append(x)
            return '<br>'.join(out)
        first = lambda h: [re.sub(r'<sup>.*?</sup>', '', c).split('<br>')[0].strip() for c in h]
        at_top, i = True, 0
        while i < len(rows):
            r = rows[i]
            if 'group' in r:
                close_table()
                emit(f'## {r["group"]}')
                if r['desc']: emit(r['desc'])
                at_top = True; i += 1
                continue
            if at_top and (r['bold'] or i == 0):
                hdr, j = [r['cells']], i + 1
                while (j < len(rows) and 'group' not in rows[j] and rows[j]['bold']
                       and len(rows[j]['cells']) == len(hdr[0])):
                    hdr.append(rows[j]['cells']); j += 1
                merged = [hdr_join(col) for col in zip(*hdr)]
                if header is None or first(merged) != first(header):
                    close_table()
                    header = merged
                if open_table is None:
                    open_table = [list(header)]
                at_top = False; i = j
                continue
            at_top = False
            if open_table is None:
                open_table = [list(header)] if header else [[''] * len(r['cells'])]
            open_table.append(r['cells'])
            i += 1
    flush_para(buf)
if cur: close_table()

# ---------------------------------------------------------------- write
os.makedirs(ARGS.out, exist_ok=True)
index = ['# ' + ARGS.title, '',
         '_Mechanically converted from Apple\'s PDF (' + (ARGS.source or os.path.basename(ARGS.pdf)) +
         '); tables were reconstructed from page layout and may contain conversion artifacts._', '']
names = []
for i, s in enumerate(sections, 1):
    fn = f'{i:02d}-{slug(s["title"])}.md'
    names.append(fn)
    index.append(f'- [{esc(s["title"])}]({fn})')
for i, s in enumerate(sections):
    navs = []
    if i: navs.append(f'[← {esc(sections[i-1]["title"])}]({names[i-1]})')
    navs.append('[↑ Contents](README.md)')
    if i + 1 < len(sections): navs.append(f'[{esc(sections[i+1]["title"])} →]({names[i+1]})')
    parts = [f'# {esc(s["title"])}'] + s['parts'] + ['---\n' + ' · '.join(navs)]
    text = ''
    for j, x in enumerate(parts):
        if j:
            li = lambda y: re.match(r'^\s*(- |\d+\. )', y) is not None
            text += '\n' if li(parts[j-1].split('\n')[-1]) and li(x) else '\n\n'
        text += x
    with open(os.path.join(ARGS.out, names[i]), 'w') as fh: fh.write(fix_links(text) + '\n')
if notice:
    with open(os.path.join(ARGS.out, 'NOTICE.md'), 'w') as fh:
        fh.write('# Legal Notice\n\n' + fix_links('\n\n'.join(notice)) + '\n')
    index += ['', '[Legal notice](NOTICE.md)']
with open(os.path.join(ARGS.out, 'README.md'), 'w') as fh: fh.write('\n'.join(index) + '\n')
print('sections:', [s['title'] for s in sections])
