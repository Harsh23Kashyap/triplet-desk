from pathlib import Path
import json,hashlib
P=Path(__file__).resolve().parents[1]
seal=json.loads((P/'SCIENTIFIC_SEAL.json').read_text())
assert all(hashlib.sha256((P/n).read_bytes()).hexdigest()==s for n,s in seal.items())
b=(P/'site/study.json').read_bytes();assert hashlib.sha256(b).hexdigest()==json.loads((P/'site/data-hash.json').read_text())['sha256'];d=json.loads(b);source=json.loads((P/'first-results/records.json').read_text());assert len(source)==len(d['cases'])==9625
rows=[]
for name,sha in sorted(d['bundles'].items()):
 b=(P/'site/cases'/name).read_bytes();assert hashlib.sha256(b).hexdigest()==sha;rows+=json.loads(b)
assert rows==source
assert d['summary']==json.loads((P/'first-results/summary.json').read_text())
repeat=Path('/tmp/triplet-desk-repeat')
if repeat.exists():
 for f in (P/'first-results').glob('*.json'):assert f.read_bytes()==(repeat/f.name).read_bytes()
print('All9625 projected cases,97bundles and6 scientific seals match; cloud repeat compared when present.')
