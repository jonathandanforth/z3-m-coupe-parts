"""wheel in its real colours from a photo's camera beside the photo: python look2.py r4|b14w OUT x0,y0,x1,y1 scale"""
import sys,glob,cv2,numpy as np,pyvista as pv,csv; pv.OFF_SCREEN=True
sys.path.insert(0,'work/w/b1311'); ARG=sys.argv[1:5]; sys.argv=['x']
from trace2 import *
k,o,b,sc=ARG; x0,y0,x1,y1=map(int,b.split(',')); sc=float(sc)
COL={r['part'] if 'part' in r else list(r.values())[0]:list(r.values())[4] for r in csv.DictReader(open('interior/parts.csv'))}
if k=='r4': R,c_,f=cam(p4); pp=(1024,576); k1=p4[7]; fn='r4'
elif k=='b14w': R,c_,_=cam(np.r_[pb[:6],1]); f=pb[6]; pp=(605,454); k1=pb[7]; fn='b14w'
else: R,c_,_=cam(np.r_[a7[:6],1]); f=a7[6]; pp=(1288,724.5); k1=a7[7]; fn='1007'
im=cv2.imread(f'work/priv13/{fn}.jpg'); H,W_=im.shape[:2]
print('cam',c_.round(0),'f',round(float(f)),'k1',round(float(k1),3))
p=pv.Plotter(off_screen=True,window_size=(W_,H),lighting='none'); p.set_background('#9fb4c8'); p.add_light(pv.Light(light_type='headlight',intensity=.75)); p.add_light(pv.Light(position=(-900,-900,-300),focal_point=(0,0,500),intensity=.8))
for q in sorted(glob.glob('work/w/b1311/wax/*.stl')):
    n=q.split('/')[-1][:-4]; m=pv.read(q); P=(m.points-c_)@R.T; d=P[:,:2]/P[:,2:]; d=d*(1+k1*(d**2).sum(1))[:,None]; m.points=np.c_[d*P[:,2:],P[:,2:]]
    c=COL.get(n,'#1b1c1e'); c={'#1c1d1f':'#77787c','#1f2022':'#77787c','#1b1c1e':'#5a5b60','#222326':'#a06040'}.get(c,c); p.add_mesh(m,color=c,smooth_shading=True,split_sharp_edges=True,feature_angle=30,specular=.2)
p.camera_position=[(0,0,0),(0,0,100),(0,-1,0)]; p.camera.view_angle=np.degrees(2*np.arctan(H/2/f)); p.camera.SetWindowCenter(-2*(pp[0]-W_/2)/W_,2*(pp[1]-H/2)/H); p.camera.clipping_range=(20,4000)
a=p.screenshot(return_img=True)[...,::-1]; A,B=im[y0:y1,x0:x1],a[y0:y1,x0:x1]
def ce(x): e=cv2.Canny(cv2.GaussianBlur(x,(3,3),0),30,80); return e
O=cv2.resize(A,None,fx=sc*1.5,fy=sc*1.5,interpolation=3); O=(255*(O/255.)**.7).astype(np.uint8); O[ce(cv2.resize(B,None,fx=sc*1.5,fy=sc*1.5,interpolation=3))>0]=(0,255,255)
S=[cv2.resize(q,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA if sc<1 else 3) for q in(A,B)]; cv2.imwrite(o,np.hstack(S)); cv2.imwrite(o.replace('.png','_o.png'),O)
