"""Extract the four-level framework from the supplied Markdown without paraphrasing."""
import re, json, sys
from pathlib import Path

def clean(s):
    return s.strip().replace('`','').replace('***','').replace('**','').strip()

source=Path(sys.argv[1]).read_text()
items=[]
for line in source.splitlines():
    cells=[clean(c) for c in line.strip().strip('`').split('|')[1:-1]]
    if not cells: continue
    m=re.match(r'^([A-E])\.?([1-4])\.([1-5])\.?\s+(.+)$',cells[0])
    if not m: continue
    assert len(cells)==6,(m[0],len(cells))
    levels=cells[1:5]
    assert all(len(s)>30 for s in levels),m[0]
    items.append({'id':'.'.join(m.groups()[:3]),'title':m[4],'levels':levels})
assert len(items)==64,len(items)
assert len({i['id'] for i in items})==64
assert len({i['id'][:3] for i in items})==20
Path('dist/data.js').write_text('window.FRAMEWORK = '+json.dumps(items,ensure_ascii=False,indent=2)+';\n')
boxes=[]
for n in range(1,5):
    marker=f'#### Box {n}'
    block=source.split(marker,1)[1]
    block=block.split('`#',1)[0]
    questions=[clean(line).removeprefix('- ').strip() for line in block.splitlines() if clean(line).startswith('- ')]
    assert questions,(n,block[:100])
    boxes.append(questions)
with Path('dist/data.js').open('a') as f: f.write('window.CONTEXT_QUESTIONS = '+json.dumps(boxes,ensure_ascii=False,indent=2)+';\n')
print(f'Imported {len(items)} competences, {sum(len(i["levels"]) for i in items)} descriptors from the 2026 attachment.')
