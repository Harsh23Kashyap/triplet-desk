from pathlib import Path
import json,shutil,hashlib
P=Path(__file__).resolve().parents[1];d=json.loads((P/'site/study.json').read_text());names=['index.html','style.css','app.mjs','math.mjs','study.json','data-hash.json']+['cases/'+n for n in d['bundles']]
assert {str(f.relative_to(P/'site')) for f in (P/'site').rglob('*') if f.is_file()}==set(names)
out=P/'_site';out.mkdir(exist_ok=True)
for n in names:
 p=out/n;p.parent.mkdir(exist_ok=True,parents=True);shutil.copy2(P/'site'/n,p)
(P/'PUBLICATION_MANIFEST.json').write_text(json.dumps({'files':{n:hashlib.sha256((out/n).read_bytes()).hexdigest() for n in names}},indent=2)+'\n');print('Built',len(names),'runtime files')
