"""cmp.py out view[,view] [hide=a,b] : scan beside model, same camera. models come from stage/ (new) falling back to base-moved draft 2.1"""
import sys,os,glob,numpy as np,trimesh
sys.path.insert(0,'/home/user/w/s2');sys.path.insert(1,'/home/user/w/cad')
from persp import *
from PIL import Image
_c={}
def reg():
    if 'R' not in _c:
        a=sys.argv;sys.argv=['x'];os.chdir('/home/user/w/cad');import preg,run;os.chdir('/home/user/w/s2');sys.argv=a;_c['R']=preg.R
        for f in sorted(glob.glob('/home/user/w/s2/p3_*.py')):__import__(os.path.basename(f)[:-3])
    return _c['R']
def reg_new():
    if 'N' not in _c:
        import subprocess,json
        c="import sys,json;sys.argv=['x'];import run,preg;print('@@'+json.dumps({k:{a:b for a,b in v.items() if a!='fn'} for k,v in preg.R.items()}))"
        o=subprocess.run([sys.executable,'-c',c],cwd='/home/user/w/cad3',capture_output=True,text=True);_c['N']=json.loads(o.stdout.split('@@')[1])
    return _c['N']
def mv(n):
    import reg3
    for k,v in reg3.MOVE.items():
        if k==n or (k.endswith('*') and n.startswith(k[:-1])):return np.array(v,float)
    return np.zeros(3)
def models(hide=(),only=None):
    import reg3;N=reg_new();out=[]
    def hid(n):return n in hide or any(h.endswith('*') and n.startswith(h[:-1]) for h in hide) or (only and n not in only)
    for n,r in N.items():
        if hid(n) or r['group']:continue
        p=f'/home/user/w/cad3/out/{n}.stl'
        if not os.path.exists(p):print('MISSING',n);continue
        m=trimesh.load(p);out.append((pv.wrap(m),r['color']))
        if r['side']=='left':q=m.copy();q.apply_transform(np.diag([-1,1,1,1]));out.append((pv.wrap(q),r['color']))
    return out+models_old(tuple(hide)+tuple(N)+tuple(reg3.DROP),only)
def _mm(n):
    import moves3;return moves3.move(n)
def models_old(hide=(),only=None):
    import reg3
    R=reg();b=np.load('/home/user/w/s2/base.npz');L=[]
    for n,r in R.items():
        if r['group'] or n in hide or any(h.endswith('*') and n.startswith(h[:-1]) for h in hide) or (only and n not in only):continue
        f=f'stage/{n}.stl'
        if os.path.exists(f):m=trimesh.load(f)
        else:m=trimesh.load(f'/home/user/w/cad/car/{n}.stl');m.vertices=m.vertices@b['R'].T+b['t'];M=_mm(n);m.vertices=m.vertices if M is None else m.vertices@M[:,:3].T+M[:,3]
        L.append((pv.wrap(m),r['color']))
        if r['side']=='left' and n not in reg3.LONLY:q=m.copy();q.apply_transform(np.diag([-1,1,1,1]));L.append((pv.wrap(q),r['color']))
    return L
V=dict(a=((-500,-900,1300),(-350,0,650)),b=((-900,300,1200),(-450,250,650)),c=((0,-700,1250),(-100,50,650)),d=((700,-500,1200),(400,100,600)),
 m=((-180,-560,1080),(-150,-240,690)),n=((60,-520,1050),(0,-230,690)),e=((-300,60,1250),(-190,60,740)),f=((-450,-200,1350),(-450,-250,650)),g=((-450,60,1300),(-480,330,650)),h=((60,60,1200),(0,60,740)),i=((450,60,1300),(400,300,650)),j=((400,-200,1250),(330,-150,600)),k=((0,-350,1250),(0,-420,650)),l=((560,-250,1200),(560,-330,650)))
if __name__=='__main__':
    o,vs=sys.argv[1:3];hide=next((a[5:].split(',') for a in sys.argv if a.startswith('hide=')),());fov=float(next((a[4:] for a in sys.argv if a.startswith('fov=')),45))
    ms=models(hide);rows=[]
    for k in vs.split(','):
        e,f=V[k];rows.append(np.hstack([shot(e,f,fov,(1000,760)),shot(e,f,fov,(1000,760),models=ms,scan=False)]))
    Image.fromarray(np.vstack(rows)).save(o,quality=88)
