"""both cameras once more, this time with anchors and tie points around the washer tank, and one distortion term each"""
import numpy as np
from scipy.optimize import least_squares as LS
from scipy.spatial.transform import Rotation as Ro
k=1500/1536;o=850
PB=[((250,287+o),(-261,-530,642),1),((1284,331+o),(261,-530,642),1),((140,305+o),(-308,-540.5,637),1),((1390,360+o),(308,-540.5,637),1),((382,84+o),(-201,-444,701),1),((777,101+o),(0,-446,703),1),((1071,114+o),(158.6,-446,702),1),((390,311+o),(-186,-543,641),1),((503,222+o),(-136,-500,663),1),((1040,244+o),(136,-500,663),1),((1028,341+o),(131,-541,642),1),((623,372+o),(-67,-573,637),1)]
B=[((x*k,y*k),X,w) for (x,y),X,w in PB]+[((91,411),(-494.5,3,794.9),2),((67,365),(-539.5,86,795),2),((197,401),(-438.9,82.5,764),2),((1365,461),(438.9,82.5,764),1),((1475,480),(494.5,3,794.9),1),((867,652),(54.4,-171.9,717.9),1),((338,758),(-254,-327,713.3),2),((648,622),(-79,-215,751.9),.5)]
A=[((1176,930),(54,-172,718),1),((880,239),(-254,-327,713.3),2),((586,212),(-270,-459,712),1),((350,455),(-136,-502,690),1),((1105,437),(-82,-230,762),1),((1252,690),(-14,-157,705),.5),((955,968),(117,-222,745),.7),((1212,1028),(117,-160,745),.7),((440,370),(-260,-533,657),.6)]
TIE=[((965,137),(258,703),1.5),((1368,14),None,0)]
def proj(p,X):
    f,rx,ry,rz,tx,ty,tz,k1=p;R=Ro.from_rotvec((rx,ry,rz)).as_matrix();q=(np.atleast_2d(X)-(tx,ty,tz))@R.T;u=q[:,:2]/q[:,2:];r2=(u**2).sum(1,keepdims=True);return u*(1+k1*r2)*f+(750,1000)
t=np.linspace(0,2*np.pi,121);CR=np.c_[np.cos(t),np.sin(t),0*t]
def cap(pa,pb,c,r):
    b=proj(pb,np.array(c)+r*CR);a=proj(pa,np.array(c)+r*CR);i=a[:,1].argmax();return np.r_[b[:,0].max()-97,b[:,1].min()-540,b[:,1].max()-597,b[:,0].min()+1,a[i,1]-14,a[i,0]-1368]
def res(v,full=False):
    pa,pb=v[:8],v[8:16];cc,wc,r=v[16:19],v[19:22],v[22]
    f=lambda p,L:np.concatenate([(proj(p,X)[0]-u)*w for u,X,w in L])
    ra,rb=f(pa,A),f(pb,B);rt=np.r_[(proj(pa,cc)[0]-(965,137)),(proj(pb,cc)[0]-(258,703))]*1.5;rc=cap(pa,pb,wc,r)
    if full:return ra.reshape(-1,2),rb.reshape(-1,2),rt,rc
    return np.r_[ra,rb,rt,rc,(r-30)/1.,(pa[0]-1500)/100,(pb[0]-1451)/100,pa[7]/.03,pb[7]/.03]
if __name__=='__main__':
    a0,b0=np.load('cam5.npy'),np.load('cam_bp.npy');print('f',a0[0],b0[0]);v0=np.r_[a0,0,b0,0,(-293,-306,730),(-462,-172,728),30]
    s=LS(res,v0,loss='soft_l1',f_scale=6,x_scale=np.r_[[300,.1,.1,.1,50,50,50,.05]*2,[20]*6,5],max_nfev=600);v=s.x;np.save('bund44.npy',v)
    ra,rb,rt,rc=res(v,True);print('A',v[:8].round(3));print('B',v[8:16].round(3));print('A off',ra.round().tolist());print('B off',rb.round().tolist());print('coolant cap',v[16:19].round(),rt.round(1));print('washer cap',v[19:22].round(1),'r',v[22].round(1),rc.round(1))
