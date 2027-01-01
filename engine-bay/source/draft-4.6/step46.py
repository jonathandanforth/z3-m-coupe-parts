"""STEP files of 4.6. Parts that only moved: every point and direction in the old STEP file is moved exactly. Stretched parts: transformed as splines.
Redrawn, bent or pocketed parts: from the final mesh.  step46.py [names]"""
import sys,os,re,json,time,numpy as np,trimesh
sys.path[:0]=['project/w/s2/t46','project/w/cad3/sheets']
import move46 as MV
from multiprocessing import Pool
S='project/w/d3_451/step/';D='project/w/d3/step/';NS='project/w/s2/t46/n46/step/';N='project/w/s2/t46/n46/';O='project/w/s2/t46/old46/'
num=r'[-+0-9.Ee]+';PT=re.compile(r"(#(\d+)\s*=\s*(CARTESIAN_POINT|DIRECTION)\s*\(\s*'[^']*'\s*,\s*\()\s*("+num+r")\s*,\s*("+num+r")\s*,\s*("+num+r")\s*(\)\s*\))")
cut={}
for l in open('work/trim.log'):
    m=re.match(r"(\S+) <- .*?'([-\d.]+) cm3",l)
    if m:cut[m[1]]=float(m[2])
def f(x):
    s=repr(float(x));return s if '.' in s or 'e' in s else s+'.'
def text(n,X):
    t=open(S+n+'.step').read();t=re.sub(r'\n\s*(?=[^#])','',t.replace('\r','')) if 0 else t
    skip=set()
    for m in re.finditer(r"(?:SHAPE_REPRESENTATION|ADVANCED_BREP_SHAPE_REPRESENTATION)\s*\(\s*'[^']*'\s*,\s*\(([^)]*)\)",t):
        for i in re.findall(r'#(\d+)',m[1]):
            q=re.search(r'#'+i+r"\s*=\s*AXIS2_PLACEMENT_?3D\s*\(\s*'[^']*'\s*,\s*#(\d+)\s*,\s*#(\d+)\s*,\s*#(\d+)",t)
            if q:skip.update(q.groups())
    if re.search(r'MAPPED_ITEM|ITEM_DEFINED_TRANSFORMATION|NEXT_ASSEMBLY',t):return None
    R=X[:,:3];T=X[:,3]
    def g(m):
        if m[2] in skip:return m[0]
        p=np.array([float(m[4]),float(m[5]),float(m[6])]);p=R@p+(T if m[3]=='CARTESIAN_POINT' else 0);return m[1]+','.join(f(a) for a in p)+m[7]
    return PT.sub(g,t)
def occ(n,X,sides=None):
    import cadquery as cq
    from OCP.gp import gp_GTrsf
    from OCP.BRepBuilderAPI import BRepBuilderAPI_GTransform as GT
    w=cq.importers.importStep(S+n+'.step');o=[]
    for s in w.solids().vals():
        A=X if sides is None else (sides[0] if s.Center().x>0 else sides[1]);g=gp_GTrsf()
        for i in range(3):
            for j in range(4):g.SetValue(i+1,j+1,float(A[i,j]))
        q=cq.Shape.cast(GT(s.wrapped,g,True).Shape());o+=q.Solids()
    if not o or not all(q.isValid() for q in o):return 'invalid'
    cq.exporters.export(cq.Workplane(obj=o[0] if len(o)==1 else cq.Compound.makeCompound(o)),D+n+'.step');return 'splines'
_occ=occ
def occ(*a,**k):
    try:return _occ(*a,**k)
    except Exception as e:print('splines failed',a[0],repr(e)[:80]);return 'invalid'
SHIFT={n:(5.,0,0) for n in 'relay-box relay-latch relay-sockets relay-abs relay-mini-1 relay-two-pole relay-double relay-bridge-plug relay-cover relay-mini-2'.split()};MESH='fuel-lines'.split()
def one(n):
    t0=time.time();how=''
    try:
        m=trimesh.load(D.replace('step/','stl/')+n+'.stl');v=abs(m.volume)/1e3
        big=cut.get(n,0)>.1 or cut.get(n,0)>.006*v
        if os.path.exists(NS+n+'.step') and not big:
            import shutil;shutil.copyfile(NS+n+'.step',D+n+'.step');how='own drawing'
        elif n not in MESH and not big and not os.path.exists(N+n+'.stl') and not os.path.exists(O+f'stl/{n}.stl') and os.path.exists(S+n+'.step'):
            V=np.asarray(trimesh.load(MV.SRC+f'stl/{n}.stl').vertices);p=MV.plan(n,V)
            if n in SHIFT:X_=np.array(p[1],float);X_[:,3]+=SHIFT[n];p=(p[0],X_,*p[2:])
            if p[0] in('rigid','affine'):
                R=p[1][:,:3];e=abs(R@R.T-np.eye(3)).max()
                if e<2e-5:
                    u,_,w=np.linalg.svd(R);t=text(n,np.c_[u@w,p[1][:,3]])
                    if t:open(D+n+'.step','w').write(t);how='moved'
                if not how:how=occ(n,p[1])
            elif p[0]=='sides':how=occ(n,None,p[1:])
        if how in('','invalid'):
            from sdfkit import step;step(D.replace('step/','stl/')+n+'.stl',D+n+'.step');how='mesh'
        return n,how,round(time.time()-t0,1)
    except Exception as e:return n,'FAILED',repr(e)[:200]
if __name__=='__main__':
    A=sys.argv[1:] or sorted(n for n in MV.R);import random
    with Pool(3) as p:
        for r in p.imap_unordered(one,A,chunksize=1):print(*r,flush=True)
