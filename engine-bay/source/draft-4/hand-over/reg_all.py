"""one registry for draft 3: new parts plus the kept draft 2.1 parts"""
import sys;sys.path.insert(0,'/home/user/w/s2')
from cmp import reg,reg_new
import reg3,json
def allparts():
    R=reg();N=reg_new();o={}
    S='engine bay LiDAR scan and close-up photos of this car'
    for n,p in R.items():
        if n in N or n in reg3.DROP or n in ('exhaust-manifold',):continue
        q={k:v for k,v in p.items() if k!='fn'};q['draft']='2.1, moved to the new scan';o[n]=q
        if n in reg3.LONLY:q['side']='one'
    o['fender-knob']['title']='Rubber stop on the left fender edge'
    for n,p in N.items():q=dict(p);q['draft']='3';q['source']=q['source'].replace('second engine bay LiDAR scan of this car, 27 December','detailed engine bay LiDAR scan of this car');o[n]=q
    V=json.load(open('/home/user/w/s2/v31.json'));T=(' and photos of this car and a like car')
    for n in V['new']+V['changed']:
        if n not in o:continue
        o[n]['draft']='3.1' if o[n]['draft']=='3' else '2.1, placed again in 3.1'
    W=json.load(open('/home/user/w/s2/v4.json'))
    for n in open('/home/user/w/s2/names_z.txt').read().split():
        if n in o:o[n]['draft']='4'
    for n in W['redrawn']:
        if n in o:o[n]['draft']='4'
    for n in W['moved']:
        if n in o and o[n]['draft']!='4':o[n]['draft']+=', moved in 4'
    A=['front-panel','front-apron','front-apron-right'];return {n:o[n] for n in A+[n for n in o if n not in A]}
if __name__=='__main__':
    P=allparts();from collections import Counter
    print(len(P),Counter(p['draft'] for p in P.values()),Counter(p['level'] for p in P.values()),Counter(p['side'] for p in P.values()));print([n for n,p in P.items() if p['level']!='detailed']);print(Counter(p['source'] for p in P.values() if p['draft']=='3'))
