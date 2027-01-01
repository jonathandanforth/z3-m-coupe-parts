# turn every part for printing: python3 gen/split.py OUTDIR
import trimesh,numpy as np,sys
X='project/work2/31bc1967/x/';O=sys.argv[1]+'/'
def rot(a): R=np.eye(4);R[:3,:3]=a;return R
RP=rot([[0,1,0],[0,0,1],[1,0,0]]);RD=rot([[0,-1,0],[0,0,1],[-1,0,0]])
def put(m,f):
    m=m.copy();c=m.bounds;m.apply_translation([-(c[0][0]+c[1][0])/2,-(c[0][1]+c[1][1])/2,-c[0][2]]);assert m.is_watertight and m.volume>0;m.export(O+f)
for v,n in(('v_brace','plain'),('v_brace_torn','new-rear-wall'),('v_brace_front','new-front-wall'),('v_brace_both','new-front-and-rear-walls')):
    b=trimesh.load(X+v+'.stl');p=b.copy();p.apply_transform(RP);put(p,f'brace-passenger-{n}.stl')
    d=trimesh.Trimesh(b.vertices*[-1,1,1],b.faces[:,::-1],process=False);d.apply_transform(RD);put(d,f'brace-driver-{n}.stl')
t=trimesh.load(X+'tool_right.stl');t.apply_transform(np.diag([1,-1,-1,1]));put(t,'setting-tool.stl')
g=trimesh.load(X+'gauge.stl');g.apply_transform(RP);put(g,'switch-test-piece.stl')
