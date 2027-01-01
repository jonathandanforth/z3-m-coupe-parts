import sys,os,shutil,time; sys.path.insert(0,'work/w/build')
from build123d import *; from surfmesh import fmesh
A='work/w/c13/all/'; O='work/w/c13/out/'; B='work/w/c13/out130/'
n=sys.argv[1]; K=sys.argv[2].split(','); c=float(sys.argv[3]) if len(sys.argv)>3 else 0.
for e in('.step','.stl'):
    if not os.path.exists(B+n+e): shutil.copy2(os.path.realpath(A+n+e),B+n+e)
S=import_step(B+n+'.step').solids(); R=[]; t0=time.time(); v0=sum(s.volume for s in S); T=[]
for k in K:
    for q in import_step(A+k+'.step').solids():
        T+=[q]+([q.moved(Location((a*c,b*c,d*c))) for a,b,d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))] if c else [])
ok=lambda q:q.is_valid if isinstance(q.is_valid,bool) else q.is_valid()
for s in S:
    b=s.bounding_box()
    for q in T:
        d=q.bounding_box()
        if any(getattr(b.min,x)>getattr(d.max,x) or getattr(d.min,x)>getattr(b.max,x) for x in'XYZ'): continue
        r=s-q; L=sorted(r.solids() if hasattr(r,'solids') else r,key=lambda u:-u.volume)
        if not L: continue
        if sum(u.volume for u in L[1:])>.02*L[0].volume: print('  pieces',[round(u.volume/1e3,2) for u in L[:5]])
        if ok(L[0]): s=L[0]
        else: print('  invalid, left as it was')
    R.append(s)
m=R[0] if len(R)==1 else Compound(R); export_step(m,O+n+'.step'); f=fmesh(m,.08,.3); f.export(O+n+'.stl')
for e in('.step','.stl'):
    if not os.path.islink(A+n+e): os.remove(A+n+e)
    elif os.path.realpath(A+n+e)!=O+n+e: os.remove(A+n+e)
    if not os.path.exists(A+n+e): os.symlink(O+n+e,A+n+e)
print(n,'solids',len(R),'volume',round(v0/1e3,2),'->',round(sum(q.volume for q in R)/1e3,2),'closed',f.is_watertight,all(ok(q) for q in R),round(time.time()-t0,1),flush=True)
