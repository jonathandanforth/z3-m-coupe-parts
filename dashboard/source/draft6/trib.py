import json,numpy as np
from scipy.spatial.transform import Rotation as Ro
d=json.load(open('interior/source/overlay/cameras-2026-12-29.json'))['cameras']
def ray(c,uv): u=(np.array(uv,float)-c['center'])/c['f_px']; v=np.r_[u,1]@Ro.from_rotvec(c['rvec_car_to_camera']).as_matrix(); return np.array(c['eye_mm']),v/np.linalg.norm(v)
D={}
for k,c in d.items():
    for p in c['picks']:
        if len(p[1])==2 and not isinstance(p[1][0],list): D.setdefault(p[0],[]).append((k,p[1],ray(c,p[1])))
for n,L in D.items():
    if len(L)<2: continue
    A=0;b=0
    for k,_,(o,v) in L: M=np.eye(3)-np.outer(v,v); A=A+M; b=b+M@o
    x=np.linalg.solve(A,b); print(n,x.round().tolist(),[(k,round(float(np.linalg.norm(np.cross(x-o,v))),0)) for k,_,(o,v) in L])
print('---- console frame')
import pickle,ovl,ba
C,X,R=pickle.load(open('work/ov/ba.pkl','rb')); off=np.array([-6,26.,-4])
def near(L):
    A=0;b=0
    for o,v in L: M=np.eye(3)-np.outer(v,v); A=A+M; b=b+M@o
    x=np.linalg.solve(A,b); return x.round().tolist(),[round(float(np.linalg.norm(np.cross(x-o,v)))) for o,v in L]
def r2(k,uv): o,v=ray(d[k],uv); return o-off,v
def r1(k,uv): return C[k][3:6],ovl.ray(C[k],[uv])[0]
P=lambda k,n:next(p[1] for p in d[k]['picks'] if p[0]==n)
svc={k:np.mean([ba.O[k][n] for n in('SVa','SVb','SVc','SVd')],0) for k in('sj','qx')}
print('side vent R centre b17+sj+qx',near([r2('b17',P('b17','sventR')),r1('sj',svc['sj']),r1('qx',svc['qx'])]),'sj+qx only',near([r1('sj',svc['sj']),r1('qx',svc['qx'])]))
print('lock',near([r2('b17',P('b17','glock')),r1('sj',ba.O['sj']['GK']),r1('qx',ba.O['qx']['GK'])]),near([r1('sj',ba.O['sj']['GK']),r1('qx',ba.O['qx']['GK'])]))
print('light',near([r2(k,P(k,'light')) for k in('b11','cc93','cc77')]),near([r2(k,P(k,'light')) for k in('b11','cc93','cc77')]+[r1('dv',ba.O['dv']['LS'])]))
for a,b in(('cF','R1'),('cW','R4')): print(b,near([r2('cc77',P('cc77',a)),r1('dv',ba.O['dv'][b])]+([r1('ff',ba.O['ff'][b])] if b in ba.O['ff'] else [])),X[b].round())
print('vent V0 vs cv',near([r2(k,P(k,'cv')) for k in('cc77','cc79','cc93')]),'mine',((X['VI']+X['V0'])/2).round())
print('=== left vent')
o,v=r2('b11',P('b11','sventL'))
for x in(560,575,590,605): t=(x-o[0])/v[0]; print('b11 sventL ray at X',x,(o+t*v).round())
o,v=r1('dv',(331,407))
for x in(530,540,550,560): t=(x-o[0])/v[0]; print('dv thumbwheel ray at X',x,(o+t*v).round())
o,v=r1('dv',ba.O['dv']['LS'])
for x in(510,520,530,540,550): t=(x-o[0])/v[0]; print('dv knob ray at X',x,(o+t*v).round())
o,v=r2('b11',P('b11','light'))
for x in(510,520,530,540): t=(x-o[0])/v[0]; print('b11 knob ray at X',x,(o+t*v).round())
for n in ('LVa','LVb','SVa','SVb','CEL','CER'): 
    o,v=r1('bl',ba.O['bl'][n]); t=(990-o[1])/v[1]; print('bl',n,'at Y 990',(o+t*v).round()); t=(1040-o[1])/v[1]; print('   at Y 1040',(o+t*v).round())
