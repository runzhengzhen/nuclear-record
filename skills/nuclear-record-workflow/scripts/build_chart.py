#!/usr/bin/env python3
"""Generate an editable SVG data layer with shared count scales and no invented logo."""
import argparse
import csv
import json
import math
import textwrap
from pathlib import Path
from xml.sax.saxutils import escape


def build(data, output, title, source_note):
    palettes = json.loads((Path(__file__).resolve().parents[1] / 'assets/palettes.json').read_text(encoding='utf-8'))['palettes']
    with Path(data).open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError('chart has no rows')
    for row in rows:
        value = float(row['value'])
        if not math.isfinite(value) or not value.is_integer() or not 1 <= value <= 5:
            raise ValueError('this demonstration uses a shared 1–5 integer count scale; define other domains explicitly')
        if row['series'] not in palettes or not row['label'].strip():
            raise ValueError('series must be 常设展 or 专题展 and label must be nonempty')
    if not title.strip() or not source_note.strip():
        raise ValueError('title and source note are required')
    if len(title) > 30 or any(len(r['label']) > 14 for r in rows):
        raise ValueError('long title or label needs a custom layout; this data-layer example does not truncate text')
    notes = [line for paragraph in source_note.splitlines() for line in textwrap.wrap(paragraph, width=55)]
    height = 270 + len(rows) * 66 + max(0, len(notes)-1)*28
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1667pt" height="{height}pt" viewBox="0 0 1667 {height}">',
           '<rect width="100%" height="100%" fill="#fff"/>',
           '<g font-family="Source Han Sans SC, sans-serif" fill="#303640">',
           f'<text x="833.5" y="75" text-anchor="middle" font-family="HYh1gj" font-size="48">{escape(title)}</text>',
           '<text x="833.5" y="120" text-anchor="middle" font-size="24">数据层草图 · 正式图需套用合法母版及原始矢量 Logo</text>']
    for i, row in enumerate(rows):
        count = int(float(row['value']))
        color = palettes[row['series']][count - 1]['hex']
        y = 165 + i * 66
        out.extend([f'<text x="380" y="{y+30}" text-anchor="end" font-size="26">{escape(row["label"])}</text>',
                    f'<rect x="405" y="{y}" width="{count*175}" height="42" fill="{color}"/>',
                    f'<text x="{425+count*175}" y="{y+30}" font-size="26">{count} 项 · {escape(row["series"])}</text>'])
    for i, text in enumerate(notes):
        out.append(f'<text x="90" y="{height-60-(len(notes)-1)*28+i*28}" font-size="24" fill="#747E8B">{escape(text)}</text>')
    out.append('</g></svg>')
    with Path(output).open('x', encoding='utf-8') as f:
        f.write('\n'.join(out))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for arg in ('data', 'output', 'title', 'source-note'):
        p.add_argument('--'+arg, required=True)
    a = p.parse_args()
    try:
        build(a.data, a.output, a.title, a.source_note)
    except (ValueError, OSError, KeyError) as exc:
        p.exit(1, f'FAIL: {exc}\n')
    print('SVG data layer created; visual review and brand composition required')


if __name__ == '__main__':
    main()
