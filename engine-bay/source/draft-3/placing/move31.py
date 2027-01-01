"""draft 3.1: stock airbox and air meter turned and moved as one block, growl airbox set on the dome and the meter.  Reads the untouched copies in d3keep."""
import os,shutil,json,numpy as np,trimesh,cadquery as cq
from scipy.spatial.transform import Rotation as Ro
from OCP.gp import gp_Trsf
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform as BT
D='/home/user/w/d3/';K='/home/user/w/d3keep/'
import fit31 as F
TS,TM,TG=F.M(F.B),F.M(F.E),F.M(F.G)
NEW={'stock-airbox-filter-cover','stock-airbox-rubber-mount'}
def names():
    a=[f[:-4] for f in os.listdir(D+'stl')];s=[n for n in a if (n.startswith('stock-airbox') and n not in NEW and n not in('stock-airbox-cover-clip','stock-airbox-mount-nut')) or n.startswith('air-meter')];return {**{n:TM if n.startswith('air-meter') else TS for n in s},**{n:TG for n in a if n.startswith('growl-')}}
def one(a):
    n,A=a
    for o in('stl','light'):
        os.makedirs(K+o,exist_ok=True)
        if not os.path.exists(K+f'{o}/{n}.stl'):shutil.copy(D+f'{o}/{n}.stl',K+f'{o}/{n}.stl')
        m=trimesh.load(K+f'{o}/{n}.stl');m.vertices=m.vertices@A[:,:3].T+A[:,3];m.export(D+f'{o}/{n}.stl');assert trimesh.load(D+f'{o}/{n}.stl').is_watertight,n
    os.makedirs(K+'step',exist_ok=True)
    if not os.path.exists(K+f'step/{n}.step'):shutil.copy(D+f'step/{n}.step',K+f'step/{n}.step')
    s=cq.importers.importStep(K+f'step/{n}.step').val();t=gp_Trsf();t.SetValues(*[float(v) for v in A.ravel()]);q=cq.Shape.cast(BT(s.wrapped,t,True).Shape());cq.exporters.export(cq.Workplane(obj=q),D+f'step/{n}.step',opt={'write_pcurves':False});return n,q.isValid()
if __name__=='__main__':
    from multiprocessing import Pool
    N=names()
    with Pool(4) as p:r=p.map(one,N.items())
    print(len(r),[a for a in r if not a[1]]);[print(k,T.round(6).tolist()) for k,T in (('box',TS),('meter',TM),('growl',TG))]
