"""Pipe a JSON array of accepted submissions into python3 import.py."""
import json, re, sys
from pathlib import Path
root = Path(__file__).resolve().parent
index = root / 'index.json'
records = json.loads(index.read_text()) if index.exists() else {}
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
for path, code in writes.items():
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(code)
rows = sorted(records.values(), key=lambda r:(r['number'], r['lang']))
lines = ['# LeetCode solutions', '', f"{len(set(r['number'] for r in rows))} solved problems · Latest accepted solution per language", '']
for level in ('Easy','Medium','Hard'):
    group = [r for r in rows if r['difficulty']==level]
    if group:
        lines.extend([f'## {level}', '', '| # | Problem | Code |','|---:|---|---|'])
        for r in group:
            title = r['slug'].replace('-',' ').title()
            lines.append(f"| {r['number']} | [{title}](https://leetcode.com/problems/{r['slug']}/) | [{r['lang']}]({r['path']}) |")
        lines.append('')
(root/'README.md').write_text('\n'.join(lines))
index.write_text(json.dumps(records, sort_keys=True, indent=2)+'\n')
