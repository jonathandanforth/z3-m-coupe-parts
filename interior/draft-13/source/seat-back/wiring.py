"""Draft 13.9: seat wiring loops as plain swept tubes; the former loop turned so sharply at its end that its faces crossed"""
import sys,re; sys.path.insert(0,'work/w/build'); from build123d import *; from surfmesh import fmesh; import numpy as np
s=open('work/w/build/frames.py').read(); print(re.findall(r'F0=[^;\n]+',s)[:2]); CX=354.; o=import_step('work/w/c13/all/seat_wiring.step').bounding_box(); F0=float(sys.argv[1])
W=[([(CX-90,1704,F0+44),(CX-76,1682,F0+24),(CX-44,1650,F0+10),(CX+4,1637,F0+8),(CX+44,1641,F0+11),(CX+63,1653,F0+23),(CX+66,1662,F0+40)],2.5 if 0 else 5.),([(CX+150,1700,F0+56),(CX+136,1672,F0+30),(CX+92,1632,F0+9),(CX+40,1548,F0+7),(CX+22,1522,F0+9)],3.6)]; S=[]
for P,r in W:
    c=Edge.make_spline([Vector(*p)+Vector(0,-38,6.5) for p in P]); t=np.linspace(0,1,200); q=np.array([tuple(c@float(x)) for x in t]); d=np.gradient(q,axis=0); T=d/np.linalg.norm(d,axis=1)[:,None]; k=np.linalg.norm(np.gradient(T,axis=0),axis=1)/np.linalg.norm(d,axis=1); print('tightest bend radius',round(1/k[2:-2].max(),1))
    S.append(sweep(Plane(origin=c@0,z_dir=c%0)*Circle(r),path=c).solids()[0])
n='seat_wiring'; D='work/w/c13/new/'; k=Compound(children=S); print('before',o,'now',k.bounding_box()); export_step(k,D+n+'.step'); b=import_step(D+n+'.step'); m=fmesh(b,.05,.25); m.export(D+n+'.stl'); print(n,[x.is_valid for x in b.solids()],m.is_watertight,round(m.volume))
