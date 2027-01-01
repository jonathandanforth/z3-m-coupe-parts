"""parts regenerated in the older engine frame (run.py in work/cad3p) into the car, into work/n45 with their STEP; and whole groups moved in engine coordinates"""
import sys,os,glob;sys.path[:0]=['project/w/cad3/sheets','work','work/cad3p']
import numpy as np,trimesh,cadquery as cq
from ef2 import W as CAR,Fw,Q,H
from OCP.gp import gp_Trsf
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
sys.argv=[sys.argv[0]]+sys.argv[1:]
def mat():
    """old engine frame of the drafts to the car"""
    from p3_zb import EP,F,QC,NC
    import math;MV,MW=134.,-416.7;C3=math.cos(math.radians(30));S3=.5;B=lambda u,q,h:np.array(EP(u,MV+C3*q-S3*h,MW+S3*q+C3*h))
    o=B(0,0,0);A=np.c_[B(1,0,0)-o,B(0,1,0)-o,B(0,0,1)-o];N=np.c_[CAR(1.,0,0)-CAR(0.,0,0),CAR(0,1.,0)-CAR(0,0,0),CAR(0,0,1.)-CAR(0,0,0)];R=N@np.linalg.inv(A);u,_,v=np.linalg.svd(R);R=u@v;T=np.eye(4);T[:3,:3]=R;T[:3,3]=CAR(-7.7,0,0)-R@o;return T
def shift(du,dq,dh):T=np.eye(4);T[:3,3]=du*Fw+dq*Q+dh*H;return T
def put(n,src_stl,src_step,T,out='work/n45'):
    m=trimesh.load(src_stl);m.apply_transform(T);assert m.is_watertight,n
    os.makedirs(out+'/fine',exist_ok=True);os.makedirs(out+'/step',exist_ok=True);m.export(f'{out}/{n}.stl');m.export(f'{out}/fine/{n}.stl')
    if src_step and os.path.exists(src_step):
        s=cq.importers.importStep(src_step);t=gp_Trsf();t.SetValues(*[float(x) for x in T[:3].ravel()]);v=[cq.Shape.cast(BRepBuilderAPI_Transform(x.wrapped,t,True).Shape()) for x in s.vals()];w=cq.Workplane(obj=v[0]) if len(v)==1 else cq.Workplane(obj=cq.Compound.makeCompound(v));cq.exporters.export(w,f'{out}/step/{n}.step',opt={'write_pcurves':False})
    return m
if __name__=='__main__':
    T=mat();print(np.round(T,4).tolist());N=[]
    for f in sorted(glob.glob('work/cad3p/out/*.stl')):
        n=os.path.basename(f)[:-4]
        if n[0]=='_' or (len(sys.argv)>1 and n not in sys.argv[1:]):continue
        put(n,f,f[:-4]+'.step',T);N.append(n)
    if len(sys.argv)>1:sys.exit()
    D='project/w/d3/'
    for g,d in ((['flywheel','flywheel-bolts','flywheel-dowel','flywheel-friction-plate','crank-pilot-bearing'],(11.7,0,0)),(['starter-motor','starter-solenoid','starter-motor-lead','starter-pinion','starter-bolts'],(11.7,-17,32))):
        for n in g:
            if os.path.exists(D+f'stl/{n}.stl'):put(n,D+f'stl/{n}.stl',D+f'step/{n}.step',shift(*d));N.append(n)
            else:print('missing',n)
    print(len(N),' '.join(N))
