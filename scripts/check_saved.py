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
    import math
    report={'exact_files':{},'floating_leaves':0,'max_float_difference':0.0,'first_differences':[]}
    for name in ['inputs.json','summary.json']:
        assert (P/'first-results'/name).read_bytes()==(repeat/name).read_bytes(),name
        report['exact_files'][name]=True
    def compare(a,b,path=''):
        if isinstance(a,float) or isinstance(b,float):
            assert 'authored_reference_hellinger' in path or 'methods/softmax/' in path,path
            assert isinstance(a,(int,float)) and isinstance(b,(int,float)) and math.isfinite(a) and math.isfinite(b)
            diff=abs(a-b);report['floating_leaves']+=1;report['max_float_difference']=max(report['max_float_difference'],diff)
            if diff and len(report['first_differences'])<12:report['first_differences'].append({'path':path,'saved':a,'repeat':b,'difference':diff})
            assert diff<=1e-12,(path,a,b)
        elif isinstance(a,dict):
            assert isinstance(b,dict) and a.keys()==b.keys(),path
            for k,v in a.items():compare(v,b[k],path+'/'+k)
        elif isinstance(a,list):
            assert isinstance(b,list) and len(a)==len(b),path
            for i,(x,y) in enumerate(zip(a,b)):compare(x,y,path+'/'+str(i))
        else:assert type(a)==type(b) and a==b,(path,a,b)
    compare(source,json.loads((repeat/'records.json').read_text()))
    report['all_rational_primary_fields_exact']=True;report['float_tolerance']=1e-12
    (P/'CLOUD_REPRODUCTION.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='first_differences'}))
print('All9625 projected cases,97bundles and6 scientific seals match. Exact primary fields retained; only declared floating diagnostics allow1e-12 across platforms.')
