"""Exact, finite conversion diagnostic. No expert labels or model inference."""
from fractions import Fraction as F
from itertools import product,combinations,permutations
from pathlib import Path
import argparse,json,math
ROOT=Path(__file__).resolve().parent
PERMS=list(permutations(range(3)))

def inputs():
    for i,e in enumerate(product(range(21),repeat=3)):
        yield {'id':f'affinity-{i:04}','family':'generic_affinity','edges':[str(F(v,20)) for v in e]}
    points=[(F(1-t*t,1+t*t),F(2*t,1+t*t)) for t in range(-6,7)]+[(F(-1),F(0))]
    assert len(set(points))==14
    for i,ids in enumerate(combinations(range(14),3)):
        vectors=[points[j] for j in ids]
        edges=[sum(x*y for x,y in zip(vectors[a],vectors[b])) for a,b in [(0,1),(0,2),(1,2)]]
        yield {'id':f'cosine-{i:03}','family':'rational_unit_cosine','vectors':[[str(v) for v in p] for p in vectors],'edges':[str(v) for v in edges]}

def convert(e):
    a,b,c=e;t=sum(e);incident=[a+b,a+c,b+c]
    result={'literal':None,'normalized_literal':None,'figure':None,'guard':None,'uniform':[F(1,3)]*3}
    if t:
        result['literal']=[1-s/(2*t) for s in incident]
        result['normalized_literal']=[(1-s/(2*t))/2 for s in incident]
        result['figure']=[1-s/t for s in incident]
        if min(e)>=0:result['guard']=result['figure']
    logits=[-float(s) for s in incident];z=max(logits);ex=[math.exp(v-z) for v in logits];result['softmax']=[v/sum(ex) for v in ex]
    return result

def valid(v):
    if v is None:return False
    if isinstance(v[0],float):return min(v)>=0 and abs(sum(v)-1)<1e-12
    return min(v)>=0 and sum(v)==1

def perm_edges(e,p):
    a,b,c=e;m=[[F(1),a,b],[a,F(1),c],[b,c,F(1)]]
    return [m[p[i]][p[j]] for i,j in [(0,1),(0,2),(1,2)]]

def census(out):
    out.mkdir(exist_ok=False,parents=True)
    cases=list(inputs());(out/'inputs.json').write_text(json.dumps(cases,separators=(',',':'))+'\n')
    records=[]
    for case in cases:
        e=list(map(F,case['edges']));a,b,c=e;det=1+2*a*b*c-a*a-b*b-c*c
        methods=convert(e);permutation_pass=True
        for p in PERMS:
            other=convert(perm_edges(e,p))
            for name,v in methods.items():
                ov=other[name]
                if v is None:assert ov is None
                elif name=='softmax':assert all(abs(ov[i]-v[p[i]])<1e-12 for i in range(3))
                else:assert ov==[v[j] for j in p]
        scaled=convert([v*7 for v in e])
        for name in ['literal','normalized_literal','figure','guard']:
            assert methods[name]==scaled[name]
        if min(e)>=0 and sum(e)>0:
            assert sum(methods['literal'])==2
            assert all(F(1,4)<=v<=F(1,2) for v in methods['normalized_literal'])
            assert methods['figure']==[c/sum(e),b/sum(e),a/sum(e)]
        if case['family']=='rational_unit_cosine':assert det==0
        record={**case,'gram_determinant':str(det),'gram_psd':det>=0,'negative_input':min(e)<0,'zero_total':sum(e)==0,'methods':{},'six_permutations_pass':True,'ratio_scale7_pass':True}
        for name,v in methods.items():
            ok=valid(v);entry={'values':[str(x) if isinstance(x,F) else x for x in v] if v is not None else None,'defined':v is not None,'valid':ok}
            if v is not None:entry['mass']=str(sum(v)) if name!='softmax' else sum(v)
            if ok:
                ps=list(map(float,v));entry['authored_reference_hellinger']=[math.sqrt(max(0,1-math.sqrt(ps[i]))) for i in range(3)]+[math.sqrt(sum((math.sqrt(x)-math.sqrt(1/3))**2 for x in ps)/2)]
            record['methods'][name]=entry
        records.append(record)
    (out/'records.json').write_text(json.dumps(records,separators=(',',':'),allow_nan=False)+'\n')
    summary={}
    for family in ['generic_affinity','rational_unit_cosine']:
        rows=[r for r in records if r['family']==family]
        summary[family]={'cases':len(rows),'gram_psd':sum(r['gram_psd'] for r in rows),'negative_inputs':sum(r['negative_input'] for r in rows),'zero_totals':sum(r['zero_total'] for r in rows),'methods':{}}
        for name in methods:
            summary[family]['methods'][name]={'defined':sum(r['methods'][name]['defined'] for r in rows),'valid':sum(r['methods'][name]['valid'] for r in rows),'undefined_or_abstained':sum(not r['methods'][name]['defined'] for r in rows)}
        summary[family]['by_gram_status']={str(psd):{name:sum(r['methods'][name]['valid'] for r in rows if r['gram_psd']==psd) for name in methods} for psd in [True,False]}
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print('Completed',len(records),'basecases and',len(records)*6,'permutation cases; no expert outcomes')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);census(p.parse_args().out)
