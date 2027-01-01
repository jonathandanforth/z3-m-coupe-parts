"""zr.py CAM out x0 y0 x1 y1 [names] : reference photo crop (4000x3000 px) beside the model from the solved camera, distortion included"""
import sys,os
A=sys.argv[:];sys.argv=['x'];sys.path[:0]=['/home/user/w/cad','/home/user/w','/home/user/w/v2'];os.chdir('/home/user/w/cad')
import cv2,numpy as np
import sbs;sbs.MIR=True
from sbs import parts
from show import *
def cam(ms,c,W=3000,H=2250,bg='#30343a'):
    from geo import Q,CI,RR,_c,SH,Ro
    q=Q[CI[c]];s=W/1500;R=Ro.from_rotvec(q[1:4]).as_matrix();eye=(q[4:7]-_c)@RR.T+SH;R2=R@RR.T;f=q[0]*1000*s;P=pv.Plotter(off_screen=True,window_size=(W,H),lighting='none');P.set_background(bg)
    for m,cl in ms:P.add_mesh(m,color=cl,smooth_shading=True,split_sharp_edges=True,feature_angle=28,specular=.2,specular_power=14,ambient=.34,diffuse=1.0)
    for d,i in((R2.T@np.array([-.9,-.8,-.3]),.55),(R2.T@np.array([.9,-.3,-.2]),.3),(R2.T@np.array([0,0,-1.]),.15)):P.add_light(pv.Light(position=np.array(d)*9000,focal_point=(0,0,0),intensity=i,light_type='scene light'))
    P.enable_ssao(radius=14,bias=1.2,kernel_size=96,blur=True);P.camera.position=eye;P.camera.focal_point=eye+R2[2]*1000;P.camera.up=-R2[1];P.camera.view_angle=2*np.degrees(np.arctan(H/2/f));P.camera.clipping_range=(250,4500)
    I=P.screenshot(return_img=True)[...,:3].copy();P.close()
    X,Y=np.meshgrid(np.arange(W),np.arange(H));cx,cy=(750+q[8]*100)*s,(562+q[9]*100)*s;u=(X-cx)/f;v=(Y-cy)/f;a,b=u.copy(),v.copy()
    for _ in range(6):k=1+q[7]*(a*a+b*b);a,b=u/k,v/k
    return cv2.remap(I,(a*f+W/2-.5).astype('f4'),(b*f+H/2-.5).astype('f4'),cv2.INTER_LINEAR)
def zr(c,out,x0,y0,x1,y1,only=None,opt='stock',ov=0):
    a=np.array(Image.open(f'/home/user/w/ref/hi/{c}.jpg').crop((x0,y0,x1,y1)));I=cam(parts(opt,only),c);k=.75;b=I[int(y0*k):int(y1*k),int(x0*k):int(x1*k)];s=min(950/(x1-x0),1400/(y1-y0));z=(int((x1-x0)*s),int((y1-y0)*s));a,b=[cv2.resize(q,z,interpolation=cv2.INTER_AREA) for q in(a,b)]
    if ov:b=(a*.5+b*.5).astype('u1')
    Image.fromarray(np.hstack([a,b])).save(out,quality=88)
if __name__=='__main__':
    ov=os.environ.get('OV')=='1';zr(A[1],A[2],*map(int,A[3:7]),only=A[7].split(',') if len(A)>7 else None,ov=ov)
