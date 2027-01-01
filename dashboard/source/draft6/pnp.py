import numpy as np,trimesh,cv2
from scipy.optimize import least_squares
def V(n): return trimesh.load(f'car/{n}.stl').vertices
import glob
def corner(v,d): return v[np.argmax(v@np.array(d,float))]
kr=V('Kidney_grille_51138397504_51138412950_right');kl=V('Kidney_grille_51138397503_51138412949_left');g=V('Side_fender_grille_51132492950_right');rp=V('Side_turn_signal_right');ws=V('Windshield');mi=V('Outer_mirror_left')
P=[('gill front top',corner(g,(0,-1,1.2)),(204,985),12),('gill front bottom',corner(g,(0,-1,-1.5)),(170,1068),15),
('rep front low',corner(rp,(0,-1,-1)),(150,1098),12),('rep rear top',corner(rp,(0,1,1)),(98,1052),12),
('ws top left',corner(ws,(1,.6,1)),(628,52),15),('ws low left',corner(ws,(1,-.3,-1)),(932,318),15),('hub',np.array([-790,0,317.]),(465,1512),20),('ws low right',corner(ws,(-1,-.3,-1)),(-15,612),25)]
E=[('kr',kr,(1673,1842,1110,1373),8),('kl',kl,(1817,1878,952,1224),8),('mirror',mi[mi[:,2]>800],(941,1035,158,262),14)]
def proj(p,X):
    R=cv2.Rodrigues(p[:3])[0]; c=(X-p[3:6])@R.T; return np.c_[p[6]*c[:,0]/c[:,2]+1024,p[6]*c[:,1]/c[:,2]+768],c[:,2]
XX=np.array([a[1] for a in P]);UV=np.array([a[2] for a in P],float);SG=np.array([a[3] for a in P],float)
def res(p,full=False):
    q,z=proj(p,XX); r=((q-UV)/SG[:,None]).ravel(); o=[r]
    for n,v,b,s in E:
        q,z=proj(p,v); e=np.array([q[:,0].min(),q[:,0].max(),q[:,1].min(),q[:,1].max()])-np.array(b); o.append(e/s)
        if full: print(n,e.round(1))
    o.append([(p[6]-1540)/250])
    return np.concatenate(o)
def look(C,T):
    z=T-C;z/=np.linalg.norm(z);x=np.cross(z,[0,0,1.]);x/=np.linalg.norm(x);y=np.cross(z,x);return cv2.Rodrigues(np.stack([x,y,z]))[0].ravel()
best=None
for C in((-1500,0,1700),(-1300,300,1900),(-1700,-200,1700),(-1200,-300,1600)):
    C=np.array(C,float); p0=np.r_[look(C,np.array([0,100,750.])),C,1540]
    r=least_squares(res,p0,loss='soft_l1',x_scale=np.r_[[.1]*3,[100]*3,200],max_nfev=400); print(r.cost,r.x[3:].round(0))
    if best is None or r.cost<best.cost: best=r
p=best.x; res(p,True); q,z=proj(p,XX)
for a,b in zip(P,q): print(a[0],a[1].round(),a[2],(b-a[2]).round(1))
np.save('carcam.npy',p)
# hood depth along rays at contact places
h=trimesh.load('car/Hood.stl'); R=cv2.Rodrigues(p[:3])[0]
for u,v in((270,870),(490,860),(900,860),(1230,850),(1420,780),(1750,770)):
    d=R.T@np.array([(u-1024)/p[6],(v-768)/p[6],1.]); l=h.ray.intersects_location([p[3:6]],[d])[0]; 
    if len(l): a=l[np.argmin(np.linalg.norm(l-p[3:6],axis=1))]; print((u,v),a.round(),'depth',round(float((R@(a-p[3:6]))[2])))
