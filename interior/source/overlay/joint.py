from bat import *
R=sorted([g.bounds.mean(0) for g in comp('dash:cluster_rings') if g.extents[0]>30],key=lambda p:-p[0]); print('cluster rings',np.round(R).tolist())
if len(R)>=4:
    ids=[R[0],R[1],R[-2],R[-1]] if len(R)==4 else None
    if ids:
        for n,p in zip(('cF','cS','cT','cW'),ids): PT[n]=('D',p)
        OB2['b14']+=[('cF',(464.7,347)),('cS',(552.7,320.7)),('cT',(666,320)),('cW',(749,338.7))]; OBS['cc77']+=[('cW',(588,280)),('cT',(493,285),6),('cF',(270,389),6)]
for v in OB2: OB2[v]=[t for t in OB2[v] if t[0] not in('scrR','obd')]
for v in OBS: OBS[v]=[t for t in OBS[v] if t[0] not in('sealDL','sealDR','st1L','st2L','sventL','qR','lidFR') and not (t[0]=='beltL')]
Z=pickle.load(open('o/bat0.pkl','rb')); W=pickle.load(open('o/red3_both.pkl','rb'))[0]
CA={**{v:Cam(*Z[v],1210,908) for v in OB2},**W}
if __name__=='__main__':
    which=sys.argv[1]; tip='CD' if 'tip' in which else ''
    o={}
    if 'bat' in which: o.update(OB2)
    if 'red' in which: o.update(OBS)
    if 'owner' in which: o.update(JO); CA.update(J)
    p=Prob(o,CA,fixed=tuple(J) if 'owner' in which else (),groups='CDWP',tip=tip,fs=.3,sg=(1.0,15,15,.05)); p.solve(); pickle.dump(({v:p.cam(p.x,v) for v in o},p.off(p.x)),open(f'o/j_{which}.pkl','wb'))
