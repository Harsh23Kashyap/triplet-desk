"""Independent matrix-based exact checker; no import from collector."""
from fractions import Fraction as Q
from pathlib import Path
import json,argparse,itertools,math

def verify(root):
    rows=json.loads((root/'records.json').read_text());inputs=json.loads((root/'inputs.json').read_text());assert len(rows)==len(inputs)==9625
    assert [r['edges'] for r in inputs[:9261]]==[[str(Q(v,20)) for v in e] for e in itertools.product(range(21),repeat=3)]
    points=[(Q(1-t*t,1+t*t),Q(2*t,1+t*t)) for t in range(-6,7)]+[(Q(-1),Q(0))]
    expected_vectors=[[[str(x) for x in point] for point in comb] for comb in itertools.combinations(points,3)]
    assert [r['vectors'] for r in inputs[9261:]]==expected_vectors
    counts={};checks=0
    for source,r in zip(inputs,rows):
        assert all(r[k]==v for k,v in source.items())
        edges=list(map(Q,r['edges']));a,b,c=edges;m=[[Q(1),a,b],[a,Q(1),c],[b,c,Q(1)]]
        det=m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0])
        assert Q(r['gram_determinant'])==det and r['gram_psd']==(det>=0)
        if r['family']=='rational_unit_cosine':
            vectors=[[Q(x) for x in v] for v in r['vectors']];assert all(sum(x*x for x in v)==1 for v in vectors)
            assert edges==[sum(x*y for x,y in zip(vectors[i],vectors[j])) for i,j in [(0,1),(0,2),(1,2)]]
        expected={'uniform':[Q(1,3)]*3};total=sum(m[i][j] for i in range(3) for j in range(3) if i!=j)
        if total:
            expected['literal']=[1-sum(m[i][j] for j in range(3) if i!=j)/total for i in range(3)]
            expected['normalized_literal']=[v/sum(expected['literal']) for v in expected['literal']]
            expected['figure']=[m[(i+1)%3][(i+2)%3]/(total/2) for i in range(3)]
            expected['guard']=expected['figure'] if min(edges)>=0 else None
        else:
            expected.update({k:None for k in ['literal','normalized_literal','figure','guard']})
        # A separate softmax formulation uses the opposite edge, equivalent up to a constant.
        opposite=[float(c),float(b),float(a)];maximum=max(opposite);exp=[math.exp(x-maximum) for x in opposite];expected['softmax']=[x/sum(exp) for x in exp]
        family=counts.setdefault(r['family'],{k:{'defined':0,'valid':0,'undefined_or_abstained':0} for k in expected})
        for k,v in expected.items():
            entry=r['methods'][k];assert entry['defined']==(v is not None)
            if v is None:assert entry['values'] is None;ok=False
            elif k=='softmax':assert max(abs(x-y) for x,y in zip(v,entry['values']))<1e-12;ok=min(v)>=0 and abs(sum(v)-1)<1e-12
            else:assert v==list(map(Q,entry['values']));ok=min(v)>=0 and sum(v)==1
            assert entry['valid']==ok
            if ok:
                refs=[[float(j==i) for j in range(3)] for i in range(3)]+[[1/3]*3]
                h=[math.sqrt(sum((math.sqrt(float(x))-math.sqrt(y))**2 for x,y in zip(v,ref))/2) for ref in refs]
                assert max(abs(x-y) for x,y in zip(h,entry['authored_reference_hellinger']))<1e-10
            else: assert 'authored_reference_hellinger' not in entry
            family[k]['defined']+=v is not None;family[k]['valid']+=ok;family[k]['undefined_or_abstained']+=v is None
        assert r['six_permutations_pass'] and r['ratio_scale7_pass']
        # Check equivariance directly from reordered matrices for the three ratio expressions.
        for order in itertools.permutations(range(3)):
            mm=[[m[i][j] for j in order] for i in order]
            if total:
                q=[1-sum(mm[i][j] for j in range(3) if i!=j)/total for i in range(3)]
                assert q==[expected['literal'][j] for j in order]
                qq=[1-sum(7*mm[i][j] for j in range(3) if i!=j)/(7*total) for i in range(3)]
                assert qq==q
                fig=[1-sum(mm[i][j] for j in range(3) if i!=j)/(total/2) for i in range(3)]
                assert fig==[expected['figure'][j] for j in order]
                assert [v/2 for v in q]==[expected['normalized_literal'][j] for j in order]
        checks+=1
    summary=json.loads((root/'summary.json').read_text())
    for family,methods in counts.items():assert methods==summary[family]['methods']
    return {'independent_checked':checks,'permutations':checks*6,'validity_and_aggregate_counts_pass':True,'source_expert_data_used':False}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('results',type=Path);print(json.dumps(verify(p.parse_args().results),indent=2))
