import sys;sys.path[:0]=['work/cad3p','project/w/cad3/sheets','work','project/w/s2/t46/new']
import turn46 as T,sweep as S,numpy as np,trimesh,math,os
from p3_zo import CQ,CH
N='work/n463/light/';D='project/w/d3/light/'
def E(n):
    f=(N if os.path.exists(N+n+'.stl') else D)+n+'.stl';t=trimesh.load(f);v=T.eng(t.vertices);k=T.man(v,t.faces)
    if k.volume()<=0:k=T.man(v,t.faces[:,::-1])
    return k
F={n:E(n) for n in('cylinder-head','valve-guides','engine-block','valve-seats-exhaust','valve-seats-intake','head-gasket','bearing-ledge-exhaust','bearing-ledge-intake','valve-cover')}
def rot(k,c,ds):k=k.translate((-c[0],0,-c[1]));return [k.rotate((0,d,0)).translate((c[0],0,c[1])) for d in ds]
ds=range(0,360,6);a=math.radians(19)
def lift(n,s):k=E(n);return [k.translate((-s*math.sin(a)*l,0,-math.cos(a)*l)) for l in np.arange(0,10.6,1.5)]
J=[('crank',rot(E('crankshaft'),(0,0),ds),('engine-block',)),('rod 1',[S.place(0,math.radians(d)) for d in ds],('engine-block','cylinder-head')),('cam in',rot(E('camshaft-intake'),(CQ,CH),ds),('valve-cover','cylinder-head','bearing-ledge-intake')),('cam out',rot(E('camshaft-exhaust'),(-CQ,CH),ds),('cylinder-head','bearing-ledge-exhaust')),('wheel',rot(E('camshaft-trigger-wheel'),(CQ,CH),ds),('cylinder-head',)),
('valves out',lift('valves-exhaust',-1),('cylinder-head','valve-guides','valve-seats-exhaust')),('valves in',lift('valves-intake',1),('cylinder-head','valve-guides','valve-seats-intake')),('lifters',lift('valve-lifters',-1)[:1],('cylinder-head',))]
for n,M,L in J:print(n,[(b,[round((q^F[b]).volume(),1) for q in M] if len(M)<10 else round(max((q^F[b]).volume() for q in M),1)) for b in L],flush=True)
