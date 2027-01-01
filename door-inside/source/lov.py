import sys;sys.path[:0]=['work/w/src','work/w','work/w/ov'];sys.argv=['x']
from rend import *
J=json.load(open('work/w/out/claw.json')); z=np.load('work/w/ov/cams7_good.npz',allow_pickle=True)
def L(n,op=False):
    m=trimesh.load(f'work/w/out/stl/{n}.stl')
    if op: m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(-J['open']),J['axis'],J['pivot']))
    m.apply_translation([0,-14,-9.5]); return m
la=L('door_latch').split(only_watertight=False)
it=[(L('door_shell'),YEL,1.),(L('door_hem'),YEL,1.),(L('door_skin') if 0 else trimesh.load('work/w/m/Door_left.stl').apply_translation([0,-3,-4]),YEL,1.),(L('door_latch_claw',True),'a0603a',1.)]+[(k,'b8bcc2' if i==0 else '4a4c52',1.) for i,k in enumerate(sorted(la,key=lambda k:abs(k.extents[0]-58)))]
o=[]
for k,(x,y) in dict(c=(1760,700),b=(150,690)).items():
    if k=='c': x=2048-x-150
    S=3; im=view(it,z[k],PH[k][2],S)[:,:,:3]; ph=photo(k,S); a=slice(y*S,(y+150)*S),slice(x*S,(x+150)*S); q=im[a].copy(); p=ph[a].copy(); e=cv2.Canny(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),30,80); w=p.copy(); w[e>0]=(255,60,255); o.append(np.hstack([p,q,w]))
cv2.imwrite('work/w/lov.png',np.vstack(o))
