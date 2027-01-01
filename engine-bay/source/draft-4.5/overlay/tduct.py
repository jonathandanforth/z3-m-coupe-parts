import numpy as np
from scipy.spatial.transform import Rotation as Ro
from scipy.optimize import least_squares
r=np.load('project/w/s2/camr2p.npy');t=np.load('work/camtd3.npy');tu=np.load('work/camtdu.npy')
def pj(v,P,c):
    q=Ro.from_rotvec(v[1:4]).as_matrix()@(np.array(P,float)-v[4:7]);x,y=q[:2]/q[2];rr=x*x+y*y;k,k2,cx,cy=c;g=1+k*rr+k2*rr*rr;return np.array((v[0]*x*g+cx,v[0]*y*g+cy))
CR=(0,0,r[8],r[9]);CT=(t[7],t[8],1024+t[9],578+t[10])
def tri(a,b):
    s=least_squares(lambda P:np.r_[(pj(r,P,CR)-a)*1.4,pj(t,P,CT)-b],(0,390,800));return s.x,s.fun
if __name__=='__main__':
    for n,a,b in(('bolt R',(323,205),(812,116)),('bolt L',(593,204),(1170,113)),('clip1',(322,226),(813,149)),('clip2',(385,227),(896,149.5)),('clip3',(457,226),(990,148)),('clip4',(530,225.5),(1085,148)),('clip5',(594,225),(1170,147)),('lip R',(301,220.5),(785,142)),('lip L',(611,220),(1197,140.5)),('strapfrontR',(302,216),(786,139)),('strap f L',(609,212),(1197,128))):
        P,f=tri(a,b);print(n,P.round(1),f.round(1))
