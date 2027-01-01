import sys,glob,cv2,numpy as np,pyvista as pv
from sv import *
pv.OFF_SCREEN=True
def ren(v,ms,s=1):
    R=Ro.from_rotvec(v[:3]).as_matrix();C=-R.T@v[3:6];w,h=W*s,H*s
    # render undistorted with margin, then warp by k1
    m=1.3 if abs(v[9])>1e-4 else 1.0
    rw,rh=int(w*m),int(h*m)
    pl=pv.Plotter(window_size=(rw,rh))
    for f,c in ms: pl.add_mesh(pv.read(f) if isinstance(f,str) else f,color=c)
    c=pl.camera;c.position=tuple(C);c.focal_point=tuple(C+R[2]*1000);c.up=tuple(-R[1])
    c.view_angle=float(np.degrees(2*np.arctan(rh/2/(v[6]*1000*s))));c.clipping_range=(20,8000);pl.background_color='white'
    g=pl.screenshot(return_img=True)[:,:,::-1];pl.close()
    u,vv=np.meshgrid(np.arange(w),np.arange(h));x=(u-v[7]*s)/(v[6]*1000*s);y=(vv-v[8]*s)/(v[6]*1000*s)
    a,b=x.copy(),y.copy()
    for _ in range(8): q=1+v[9]*(a*a+b*b);a,b=x/q,y/q
    return cv2.remap(g,(a*v[6]*1000*s+rw/2).astype('f4'),(b*v[6]*1000*s+rh/2).astype('f4'),cv2.INTER_LINEAR,borderValue=(255,255,255))
def over(g,s=1,col=(40,40,255),lo=25,hi=70):
    ph=cv2.imread('p1.png')
    ph=cv2.resize(ph,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC) if s>1 else ph
    e=cv2.Canny(g,lo,hi)
    if s>1:e=cv2.dilate(e,np.ones((2,2)))
    q=np.clip(ph.astype(float)*1.5+15,0,255).astype('u1');q[e>0]=col;return q
