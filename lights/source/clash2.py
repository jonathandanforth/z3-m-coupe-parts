"""overlap between parts of a lamp, and with the car around it"""
import glob,os,sys,pickle,itertools,numpy as np,trimesh
from lib import M,m3
tag=sys.argv[1]; pre={'H':'headlight_','T':'taillight_'}[tag]
P={os.path.basename(f)[len(pre):-4]:M(trimesh.load(f)) for f in sorted(glob.glob('work/w/out/'+pre+'*.stl'))}
def ov(a,b):
    if not P2[a].bounding_box() : return 0
    A,B=P2[a].bounding_box(),P2[b].bounding_box()
    if any(A[i]>B[i+3] or B[i]>A[i+3] for i in range(3)): return 0
    k=P2[a]^P2[b]; return k.volume(),k.bounding_box()
P2=dict(P); print('--- inside')
for a,b in itertools.combinations(P,2):
    r=ov(a,b)
    if r and r[0]>1: print(f'{a} x {b}: {r[0]:.0f} mm3',[round(v) for v in r[1]])
print('--- car')
al=add=m3.Manifold.batch_boolean(list(P.values()),m3.OpType.Add); 
for t,k,v,f in pickle.load(open('ctx2.pkl','rb')):
    if 'headlight' in k or 'lamp' in k or 'beam_cap' in k or t!=tag or k in('body:headlamp','body:tail_lamp') or 'headlight-' in k or 'f_lamp' in k or 'beam_cap' in k: continue
    m=trimesh.Trimesh(v,f,process=False); L=al.bounding_box(); e=''
    try: q=M(m)
    except Exception: q=None
    if q is None or q.status()!=m3.Error.NoError or q.is_empty(): print(k,'open mesh, distances only'); q=None
    if q is not None:
        for n,p in P.items():
            c=p^q
            if c.volume()>1: print(f'{n} x {k}: {c.volume():.0f} mm3',[round(x) for x in c.bounding_box()])
