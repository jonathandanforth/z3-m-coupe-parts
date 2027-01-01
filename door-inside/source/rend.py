import sys;sys.path[:0]=['work/w/src','work/w']
from vr import *;import cv2,json,cadquery as cq,hw
from scipy.spatial.transform import Rotation as R
YEL='e2b91a'
def view(items,p,size,S):
    r=R.from_rotvec(p[:3]).inv(); C=r.apply(-p[3:6])+[740,1385,560]; f=r.apply([0,0,1.]);u=r.apply([0,-1.,0]); W,H=size
    return render(items,int(W*S),int(H*S),C,C+f*1000,u,fov=2*np.degrees(np.arctan(H/2/p[6])))
PH=dict(a=('work/w/photo.png',0,(1536,2048)),b=('work/w/IMG_0428-27775.jpg',0,(2048,1365)),c=('work/w/IMG_0459-27774.jpg',1,(2048,1365)),d=('work/w/ov/w.png',1,(1536,2048)),h=('work/w/ov/h.png',1,(2048,1536)),l=('work/w/ov/l.png',1,(2048,1536)),r=('work/w/ov/r.png',1,(2048,1536)))
def photo(k,S):
    f,m,sz=PH[k]; im=cv2.imread(f); im=im[:,::-1] if m else im; return cv2.resize(im,(int(sz[0]*S),int(sz[1]*S)),interpolation=cv2.INTER_AREA)
def items(k,skip=()):
    rows=json.load(open('work/w/out/rows.json')); col={r[0]:r[4][1:] for r in rows}; col.update(door_shell='2c2e33',door_front_cap='141517',door_sealant='141517',door_hem='2c2e33')
    L=lambda n:trimesh.load(f'work/w/out/stl/{n}.stl'); no={'door_insulation','door_striker','striker_gasket','striker_plate','door_airbag_brackets','door_airbag_bolts'}|set(skip)
    if k in 'dhlr': no|={n for n in col if n not in('door_shell','door_hem','door_hinge_door_half','door_hinge_nuts','door_hinge_clamp_plates')}
    if k!='a': 
        for n in('door_shell','door_hem','door_hinge_door_half','door_hinge_nuts','door_hinge_clamp_plates'): col[n]=YEL
    no|={'door_hinge_post_half','door_hinge_post_bolts','door_hinge_pins','door_check_bracket'}
    skin=trimesh.load('work/w/m/Door_left.stl')
    return [(L(n),c,1.) for n,c in col.items() if n not in no]+[(skin,YEL if k!='a' else '24262c',1.)]
def edges(im): g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); g=cv2.bilateralFilter(g,7,40,5); return cv2.Canny(g,35,90)
if __name__=='__main__':
    z=np.load(sys.argv[2] if len(sys.argv)>2 else 'work/w/ov/cams7.npz')
    for k in sys.argv[1]:
        S=.75 if k in 'ad' else .65; ph=photo(k,S); im=view(items(k),z[k],PH[k][2],S); im=im[:ph.shape[0],:ph.shape[1]]; ph=ph[:im.shape[0]]
        e=cv2.dilate(edges(im),np.ones((2,2),np.uint8)); o=ph.copy(); o[e>0]=(255,60,255) if k!='a' else (0,255,255)
        cv2.imwrite(f'work/w/ov/ov_{k}.png',np.hstack([o,im]) if k in 'ad' else np.vstack([o,im])); print(k,o.shape)
