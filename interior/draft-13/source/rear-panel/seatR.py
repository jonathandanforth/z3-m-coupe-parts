import trimesh,numpy as np,csv,os,sys
A='work/w/c13/all/'; N='work/w/c13/new/'; L=lambda n:trimesh.load((N if os.path.exists(N+n+'.stl') else A)+n+'.stl'); R=[r for r in csv.DictReader(open('interior/parts.csv'))]
STAY={'seat_floor_rail','seat_rail_bolts','belt_lap_anchor','belt_tongue','seat_belt_webbing'}|{r['name'] for r in R if r['name'].startswith('belt_reel')}
S=[r['name'] for r in R if r['area']=='Seats' and r['side']!='one' and r['name'] not in STAY]; print(len(S),'move with the seat; stay:',sorted(STAY))
X=np.diag([-1,1,1,1.]); O=[]
for r in R:
    n=r['name']
    if n in S or not os.path.exists(A+n+'.stl') : continue
    m=L(n)
    if r['side']=='one': O.append((n,m))
    else: k=m.copy(); k.apply_transform(X); O.append((n+' (right)',k)) 
res={}
for dy in(0.,-12.):
    for s in S:
        m=L(s); m.apply_transform(X); m.apply_translation((0,dy,0))
        for n,b in O:
            if (m.bounds[0]>b.bounds[1]).any() or (m.bounds[1]<b.bounds[0]).any(): continue
            try: i=trimesh.boolean.intersection([m,b],engine='manifold'); v=0 if i.is_empty else abs(i.volume)
            except Exception: v=-1
            if abs(v)>20 or v<0: res.setdefault((s,n),{})[dy]=round(v)
for k,v in sorted(res.items(),key=lambda q:-max(q[1].values())): print(k,v)
