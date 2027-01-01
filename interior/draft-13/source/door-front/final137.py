"""Draft 13.7, last step: parts of the door panel into the car's axes (the stretch of 30 December), STEP and mesh. python final137.py NAME"""
import sys; sys.path[1:1]=['work/w/build']
from build123d import *
import doorstretch as S, trimesh, numpy as np
from surfmesh import fmesh
n=sys.argv[1]; D='work/w/c13/new/'
if n.startswith('door_coin'):      # coin holder: 9.6 mm further out, square to the panel, into the deeper pocket; unchanged otherwise
    import doorfield as F; v=F._L@np.array([1.,0,0])*9.6 if abs((F.tocar([669,0,560])-F.tocar([668,0,560]))[0]@(F._L@np.array([1.,0,0])))>.99 else (F.tocar([669,0,560])-F.tocar([668,0,560]))[0]*9.6
    a='work/w/c13/out136/'; k=.978; p0=np.array([684.,1100.,486.5])      # 2 percent smaller about its hinge line's end: the overall size was known to 5 percent, now the pocket sets it
    s=import_step(a+n+'.step'); L=[Pos(*map(float,p0+v))*scale(Pos(*map(float,-p0))*q,k) for q in s.solids()]; s=L[0] if len(L)==1 else Compound(children=L); s.label=n; export_step(s,D+n+'.step')
    m=trimesh.load(a+n+'.stl'); m=trimesh.Trimesh((np.array(m.vertices)-p0)*k+p0+v,m.faces,process=False); m.export(D+n+'.stl'); print(n,np.round(v,2).tolist(),[q.is_valid for q in L],m.is_watertight,round(sum(q.volume for q in L)),round(m.volume))
else:
    s=S.sol(n,import_step(f'work/w/b137/raw/{n}.step')); s.label=n; export_step(s,D+n+'.step'); b=import_step(D+n+'.step')
    for t,a in(((.03,.12),) if n=='door_map_pocket' else ())+((.06,.25),(.08,.3),(.12,.3),(.05,.2),(.15,.35)):
        f=fmesh(b,t,a)
        if f.is_watertight and len(f.faces)<120000: break
    f.export(D+n+'.stl'); print(n,[q.is_valid for q in b.solids()],len(b.faces()),'faces; mesh',f.is_watertight,len(f.faces),f.bounds.round(1).tolist(),round(f.volume/1e3,1),flush=True)
