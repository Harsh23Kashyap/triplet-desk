from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parent;rows=json.loads((R/'first-results/records.json').read_text());site=R/'site';folder=site/'cases';folder.mkdir(exist_ok=True);index=[];bundles={}
for i,r in enumerate(rows):
 bundle=f'{i//100:03}.json';index.append({k:r[k] for k in ['id','family','edges','gram_psd','negative_input','zero_total']}|{'bundle':bundle});bundles.setdefault(bundle,[]).append(r)
files={}
for name,records in bundles.items():
 b=(json.dumps(records,separators=(',',':'))+'\n').encode();(folder/name).write_bytes(b);files[name]=hashlib.sha256(b).hexdigest()
d={'cases':index,'bundles':files,'summary':json.loads((R/'first-results/summary.json').read_text()),'examples':json.loads((R/'EXAMPLES.json').read_text()),'protocol':'3506758','first_results':'2171ba4','interpretation':'Constructed finite census; no expert-label or semantic-accuracy result.'};b=(json.dumps(d,separators=(',',':'))+'\n').encode();(site/'study.json').write_bytes(b);(site/'data-hash.json').write_text(json.dumps({'sha256':hashlib.sha256(b).hexdigest()}));print(len(index),'indexrecords',len(files),'lazy bundles')
