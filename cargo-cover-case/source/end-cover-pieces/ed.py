import numpy as np
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.optimize import least_squares
h=np.load('hm.npy')
def hs(x,y): return map_coordinates(h,[np.atleast_1d(y)*4-.5,np.atleast_1d(x)*4-.5],order=1,mode="nearest")[0]
# camera from tall features: photo pick (sheet mm), scan pick
pk=[((201,71),(193.5,73),20.5),((145,68.7),(143,69.5),20.5),((126.5,43),(125.8,47),14),((26,95),(35,93.5),23),((32.5,6),(35,8),11),((71,161),(75.5,156),17),((125,178.5),(126,173.5),17),((100,22),(99.5,22),8)]
def f(q): 
    r=[]
    for p,s,z in pk:
        k=1-z/q[2];r+=[q[0]+(p[0]-q[0])*k-s[0],q[1]+(p[1]-q[1])*k-s[1]]
    return r
s=least_squares(f,[126,90,205.],loss='soft_l1');C=s.x
if __name__=='__main__': print('cam',C.round(1),np.array(f(C)).round(1))
def lift(p,inside=None):
    """photo sheet point -> 3D, height from the scan just inside the edge"""
    z=2.
    for _ in range(25):
        k=1-z/C[2];q=C[:2]+(np.array(p,float)-C[:2])*k
        if inside is None: zn=float(hs(*q))
        else:
            a=float(hs(*(q+3*inside)));b=float(hs(*(q+6*inside)));zn=a+(a-b)
            zn=np.clip(zn,1.5,25)
        z=.5*z+.5*zn
    return np.array([q[0],q[1],z])
E_={ # polylines on broken edges, photo sheet mm; interior on the LEFT when walking
'E_rear':[(145,69),(144.5,75),(143.7,84),(142,92),(140.5,100),(139,108),(138,115),(138.5,121),(137,127),(135,135),(132.5,146),(130,157),(127.5,168),(125,178)],
'E_up':[(213.3,134),(212.5,127),(210.5,118),(208,109),(205.3,100),(203.5,92),(202.3,84),(201.5,77),(201,71.5)],
'E_low':[(190,169),(191,166),(193,160.5),(196.5,155),(201,149),(206,142),(210,137),(213.3,134)],
'C_e':[(136,20),(134,26.5),(132.7,34),(131.5,41),(131,48),(131.2,55),(131.8,62)],
'C_o':[(165.3,34.5),(161,31.3),(155,28.4),(150,26),(144,23.3),(136,20)],
'D_l':[(219,64),(219.8,58.5),(217.5,54),(214.5,47.5),(212,41),(209.5,34),(207.8,28.5),(206.5,24)],
'D_b':[(185.3,36.8),(187.3,41),(190,45.5),(194,50.3),(199,54.8),(204.5,58.5),(210.5,61.3),(219,63.7)],
'B_t':[(116.8,94.3),(110,95),(103,95.8),(96,96.8),(88,98.2),(80,100.3),(72,103),(66,104.3),(60.3,105)],
'B_s':[(60.3,105),(59.8,111),(58.3,118),(56,124.5),(52.5,131),(48.5,136),(44,140.5),(39.8,145.3)],
'A_l':[(32.5,6),(31.8,12),(31.6,22),(31.3,32),(30.3,43),(28.5,53),(26.2,63),(24,72),(22.6,80),(22.7,87),(26,95)],
'A_r':[(89,84.3),(92,80.5),(97,76),(101,72),(105.5,68),(107.5,63),(113,56.5)],
}
def rs(P,n=60):
    P=np.array(P,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];from scipy.interpolate import PchipInterpolator
    return PchipInterpolator(d,P)(np.linspace(0,d[-1],n))
cen={'A':(65,45),'B':(82,125),'C':(145,38),'D':(200,42),'E':(170,120)}
def edges():
    o={}
    for k,P in E_.items():
        P=rs(P,int(np.linalg.norm(np.diff(np.array(P,float),axis=0),axis=1).sum())+1)
        t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1)[:,None];n=np.c_[-t[:,1],t[:,0]]
        if ((np.array(cen[k[0]])-P.mean(0))@n.mean(0))<0:n=-n
        Q=np.array([lift(p,m) for p,m in zip(P,n)])
        z=Q[:,2].copy();z=np.convolve(np.pad(z,3,mode='edge'),np.ones(7)/7,'valid');Q[:,2]=z
        # inward 3D direction
        I=[]
        for q,m in zip(Q,n):
            a=float(hs(*(q[:2]+3*m)));b=float(hs(*(q[:2]+8*m)));v=np.r_[m*5,b-a];I.append(v/np.linalg.norm(v))
        o[k]=(Q,np.array(I))
    return o
if __name__=='__main__':
    for k,(Q,I) in edges().items():
        L=np.linalg.norm(np.diff(Q,axis=0),axis=1).sum();print(k,'len %.1f chord %.1f'%(L,np.linalg.norm(Q[-1]-Q[0])),'z',Q[::max(1,len(Q)//8),2].round(1))
