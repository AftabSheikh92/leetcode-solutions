"""Pipe a JSON array of accepted submissions into python3 import.py."""
import json, re, sys
from pathlib import Path
root = Path(__file__).resolve().parent
index = root / 'index.json'
records = json.loads(index.read_text()) if index.exists() else {}
readme = root / 'README.md'


def marker_span(text, name):
    """Return the content span between a unique pair of standalone markers."""
    positions = []
    for suffix in ('START', 'END'):
        marker = f'<!-- {name}:{suffix} -->'
        matches = list(re.finditer(r'^' + re.escape(marker) + r'\r?$', text, re.MULTILINE))
        if text.count(marker) != 1 or len(matches) != 1:
            raise ValueError(f'Missing or duplicate README marker: {marker}')
        positions.append(matches[0])
    start, end = positions
    if start.end() >= end.start():
        raise ValueError(f'Invalid README marker order: {name}')
    return start.end() + 1, end.start()


def update_readme(text, count, tables):
    sections = {name: marker_span(text, name) for name in ('LEETCODE:COUNT', 'LEETCODE:TABLES')}
    if '<!-- GITDIAGRAM:START -->' in text or '<!-- GITDIAGRAM:END -->' in text:
        sections['GITDIAGRAM'] = marker_span(text, 'GITDIAGRAM')
    ordered = sorted(sections.values())
    if any(left[1] >= right[0] for left, right in zip(ordered, ordered[1:])):
        raise ValueError('Overlapping README sections')
    for name, replacement in sorted(
        [('LEETCODE:COUNT', count), ('LEETCODE:TABLES', tables)],
        key=lambda item: sections[item[0]][0], reverse=True,
    ):
        start, end = sections[name]
        newline = '\r\n' if text[start-2:start] == '\r\n' else '\n'
        text = text[:start] + replacement.replace('\n', newline) + newline + text[end:]
    return text


extensions = dict(python3='py', python='py', cpp='cpp', java='java', javascript='js', typescript='ts', golang='go', rust='rs', csharp='cs', mysql='sql', postgresql='sql', kotlin='kt', swift='swift', ruby='rb', c='c', bash='sh', pandas='py')
writes = {}
for row in json.load(sys.stdin):
    if row['status'] != 'Accepted':
        continue
    slug, lang, difficulty = (row[k] for k in ('slug','lang','difficulty'))
    number, sid = int(row['number']), int(row['id'])
    if not all(re.fullmatch('[a-z0-9-]+', s) for s in (slug,lang)) or difficulty not in ('Easy','Medium','Hard') or not row['code'].strip():
        raise ValueError('Invalid submission metadata or empty code')
    key = f'{number}/{lang}'
    if records.get(key,{}).get('id',-1) >= sid:
        continue
    path = f"{difficulty}/{number:04}-{slug}/{lang}.{extensions.get(lang,'txt')}"
    records[key] = dict(id=sid, number=number, slug=slug, lang=lang, difficulty=difficulty, path=path)
    writes[path] = row['code']
rows = sorted(records.values(), key=lambda r:(r['number'], r['lang']))
count = f"{len(set(r['number'] for r in rows))} solved problems · Latest accepted solution per language"
lines = []
for level in ('Easy','Medium','Hard'):
    group = [r for r in rows if r['difficulty']==level]
    lines.extend([f'## {level}', '', '| # | Problem | Code |','|---:|---|---|'])
    for r in group:
        title = r['slug'].replace('-',' ').title()
        lines.append(f"| {r['number']} | [{title}](https://leetcode.com/problems/{r['slug']}/) | [{r['lang']}]({r['path']}) |")
    lines.append('')

# Validate the template before writing any solutions or index changes.
template = readme.read_bytes().decode('utf-8') if readme.exists() else (
    '# LeetCode solutions\n\n'
    '<!-- LEETCODE:COUNT:START -->\n<!-- LEETCODE:COUNT:END -->\n\n'
    '<!-- LEETCODE:TABLES:START -->\n<!-- LEETCODE:TABLES:END -->\n'
)
updated = update_readme(template, count, '\n'.join(lines).rstrip('\n'))
for path, code in writes.items():
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(code)
if not readme.exists() or updated != template:
    readme.write_bytes(updated.encode('utf-8'))
if writes or not index.exists():
    index.write_text(json.dumps(records, sort_keys=True, indent=2)+'\n')
