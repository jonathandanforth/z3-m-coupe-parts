from look import *;import json,cadquery as cq,hw
col={r[0]:r[4][1:] for r in json.load(open('work/w/out/rows.json'))}; col|=dict(door_shell='2c2e33',door_insulation='202225',door_front_cap='141517')
low,_=hw.build_lifter(False)
T=lambda s:(lambda v,f:trimesh.Trimesh([p.toTuple() for p in v],f))(*cq.Compound.makeCompound([q for x in (s if isinstance(s,list) else [s]) for q in x.vals()]).tessellate(.1,.3))
hide={'door_insulation','door_airbag_brackets','door_airbag_bolts','door_striker','striker_gasket','striker_plate','door_hinge_post_half','door_hinge_post_bolts','door_hinge_pins','door_check_bracket','lifter_rail','lifter_channel'}
L=lambda n:trimesh.load(f'work/w/out/stl/{n}.stl')
it=[(L(n),c,1.) for n,c in col.items() if n not in hide and n not in low]+[(T(s),col[n],1.) for n,s in low.items()]
from remap import face
bez=[trimesh.load(f'work/w/door_handle_{k}.stl') for k in('bezel','inner')]
for b,c in zip(bez,('17181a','c9ccd0')): b.apply_translation((0,2,0)); it.append((b,c,1.))
it+=[(trimesh.load('work/w/m/Door_left.stl'),'24262c',1.)]
col['door_shell']
im=photo_view(it,'a',0,(1536,2048),.75).astype(float); im=np.clip(im*1.15,0,255).astype(np.uint8); ph=cv2.resize(cv2.imread('work/w/photo.png'),None,fx=.75,fy=.75)
cv2.imwrite('work/w/v2.png',np.hstack([ph[150:1300,420:1080],im[150:1300,420:1080]]))
yb=[(m,'e2c22a' if c in('2c2e33','24262c') else c,a) for m,c,a in it if c not in('17181a','c9ccd0')]
im=photo_view(yb,'b',0,(2048,1365),.5); ph=cv2.resize(cv2.imread('work/w/IMG_0428-27775.jpg'),(1024,683)); print(ph.shape,im.shape)
cv2.imwrite('work/w/v3.png',np.vstack([ph,im[:683]]))
