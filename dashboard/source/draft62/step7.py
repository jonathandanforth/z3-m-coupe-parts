"""STEP files of draft 6.2: rigid parts moved exactly, shell parts by the smooth field. step7.py i n"""
import sys; I_,N_=int(sys.argv[1]),int(sys.argv[2]); sys.argv=['x']
from wcad import *; import turn,glob,re,csv,trimesh,time
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
from OCP.Interface import Interface_Static
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.gp import gp_Trsf
from OCP.TopoDS import TopoDS_Compound
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
import numpy as np
D='project/dash/s0step/'; os.makedirs('st7',exist_ok=True)
def aff(g):
    p=np.array([[0,0,0],[1,0,0],[0,1,0],[0,0,1.]])*100; q=turn.T(g,p); A=((q[1:]-q[0])/100).T; return A,q[0]
def rigid(s,g):
    A,b=aff(g); U,_,V=np.linalg.svd(A); A=U@V; t=gp_Trsf(); t.SetValues(*[float(x) for i in range(3) for x in(*A[i],b[i])]); return BRepBuilderAPI_Transform(s,t,True).Shape()
def vol(s): p=GProp_GProps(); BRepGProp.VolumeProperties_s(s,p); return p.Mass()/1e3
def cen(s): p=GProp_GProps(); BRepGProp.VolumeProperties_s(s,p); c=p.CentreOfMass(); return (c.X(),c.Y(),c.Z())
def save(L,n): Interface_Static.SetIVal_s('write.surfacecurve.mode',0); w=STEPControl_Writer(); [w.Transfer(s,STEPControl_AsIs) for s in L]; w.Write(f'st7/{n}')
R=[(os.path.getsize(D+os.path.basename(r['step'])),r) for r in csv.DictReader(open('dashboard/parts.csv'))]; R.sort(key=lambda t:-t[0])
import shutil
for k,(sz,r) in enumerate(R):
    if k%N_!=I_: continue
    n=os.path.basename(r['stl'])[:-4]; o=os.path.basename(r['step']); g=turn.group(n); t0=time.time()
    if os.path.exists('st7/'+o): continue
    if g=='keep': shutil.copy(D+o,'st7/'+o); print(n,'kept'); continue
    s=rd(D+o); L=smap(s,TopAbs_SOLID) or [s]
    if g=='split': Q=[rigid(x,turn.side(cen(x))) for x in L]
    elif g=='field':
        if n in('dash_body','passenger_cover','window_duct_right'): print(n,'FACET'); continue
        try: Q=[warp(x,turn.F,16.) for x in L]
        except Exception as e: print(n,'FAIL',e,flush=True); continue
    else: Q=[rigid(x,g) for x in L]
    save(Q,o); m=trimesh.load(f'n7/{n}.stl'); print(n,g,'solids',len(Q),'vol',round(sum(vol(x) for x in Q),1),'stl',round(m.volume/1e3,1),'valid',all(BRepCheck_Analyzer(x).IsValid() for x in Q),round(time.time()-t0,1),flush=True)
