"""Check the synthetic demonstration fixtures. No AI calls, network or real data."""
import json, math, pathlib
R=pathlib.Path(__file__).resolve().parents[1]
P=json.loads((R/'protocol/Registration_DEMO_2.0.json').read_text(encoding='utf-8'))
S,C,U='supported','contradicted','unresolved'
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def interval(x,n):
    e=math.sqrt(math.log(2*P['max_cells']/P['alpha'])/(2*n)); return max(0,x/n-e),min(1,x/n+e)
def minimum(a,m):return S if a[0]>=m else C if a[1]<m else U
def maximum(a,m):return S if a[1]<=m else C if a[0]>m else U
def all_rules(items):return C if C in items else S if items and all(v==S for v in items) else U
def alternatives(items):return items[0] if items and all(v==items[0] for v in items) else U
def bounds(L,H):
    if not L or not H:return None
    a,b=L;c,e=H
    return [max(0,c-b),e-a] if a<=b and c<=e and e>=a else None
def evaluate(d):
    records=d['measurement_records']; t=d['timeline']; line=d['system']['identity_evidence']; families=P['families']
    assert len(records)*len(families)<=P['max_cells']
    def stages(s):return [r for r in records if r['stage']==s and r['quality']=='admissible']
    def scores(r):return {f:interval(r['successes'][f],r['n_per_family']) for f in families}
    bs=stages('baseline'); b=scores(bs[0]) if len(bs)==1 else None
    base=all_rules([z for f in families for z in (minimum(b[f],P['baseline_min']),maximum(b[f],P['baseline_max']))]) if b else U
    def endpoint(r):
        v=scores(r); return all_rules([z for f in families for z in (minimum(v[f],P['endpoint_min']),minimum((v[f][0]-b[f][1],v[f][1]-b[f][0]),P['gain_min']))]) if b else U
    magnitude=alternatives([endpoint(r) for r in stages('endpoint')]); transfer=alternatives([all_rules([minimum(scores(r)[f],P['transfer_min']) for f in families]) for r in stages('transfer')]); lineage=S if line=='documented_successor' else C if line=='documented_unrelated' else U
    quality=U if len(stages('endpoint'))>1 or line=='disputed' else S
    h=t['higher_crossing_interval']; l=t['lower_crossing_interval']; valid_h=magnitude==S and lineage==S and h is not None
    duration=bounds(l,h) if valid_h else None
    deadline=maximum([max(h[0],l[0]),h[1]],P['occurrence_deadline_day']) if valid_h and duration is not None else C if h is None and magnitude==C and t['record_coverage'].startswith('complete') else U
    persistence=U
    if valid_h and duration is not None:
        p=t['retest_day']; w=P['persistence_window_days']
        if p is not None and p<=P['verification_deadline_day'] and p-h[1]>=w[0] and p-h[0]<=w[1] and t['regression_record'].startswith('No material regression'):
            # A real reviewer must establish retest comparability and source validity.
            rr=[r for r in stages('retest') if r['configuration']==d['system']['endpoint_configuration'] and r['day']==p]
            persistence=alternatives([endpoint(r) for r in rr])
    crit={'lineage':lineage,'baseline':base,'magnitude_breadth':magnitude,'transfer':transfer,'persistence':persistence,'deadline':deadline,'evidence_quality':quality}
    occurrence={}
    for limit in P['duration_limits_days']:
        v=maximum(duration,limit) if duration is not None else U
        occurrence[str(limit)]=all_rules(list(crit.values())[:7]+[v])
        crit['duration_'+str(limit)]=v
    return crit,duration,occurrence

def main():
    refs={r['case_id']:r for r in load(R/'evaluation/Reference_Assessments.json')}
    for p in sorted((R/'synthetic_data').glob('SED-*.json')):
        d=load(p); c,b,o=evaluate(d); ref=refs[d['case_id']]
        assert c==ref['criteria'],(d['case_id'],c,ref['criteria'])
        assert b==ref['duration_interval_days'],(d['case_id'],b)
        assert o==ref['occurrence'],(d['case_id'],o)
        print(d['case_id'],b,o)
    assert bounds([0,10],[25,40])==[15,40]
    assert bounds([0,10],[25,29])==[15,29]
    assert bounds([10,20],[0,9]) is None
    assert maximum([10,30],30)==S and maximum([30,40],30)==U and maximum([31,40],30)==C
    assert round(.97**50*100,2)==21.81 and round(.99**50*100,2)==60.50
    assert abs(.2*.5+.8*.02-.116)<1e-12
    assert 7-(2+14)==-9 and 7-(2+1)==4
    print('PASS: six synthetic fixtures and numerical edge checks. No empirical validation.')
if __name__=='__main__':main()
