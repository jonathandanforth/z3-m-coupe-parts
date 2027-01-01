import numpy as np,trimesh
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
R='dashboard/stl/'
k=1.024
O=np.array([(-514.9,977,776.8),(-667.7,947.8,760.3),(-662,948,677.6),(-523.4,975,710.7),(-165.8,1028.5,826.9),(-509,973.9,804.5),(-655,946.5,661.3)],float)
I=np.array([(1425,578),(1842,572),(1806,888),(1402,860),(297,510),(1386,480),(1812,948)])*k
def proj(p,X):
    q=Ro.from_rotvec(p[:3]).apply(X-p[3:6]); return np.c_[1024+p[6]*q[:,0]/q[:,2],768+p[6]*q[:,1]/q[:,2]]
best=None
for f in(1200,1500,1800):
  for c in((-400,1700,1100),(-300,1600,1200),(-450,1500,1000)):
    z=np.array((-420,960,750.))-c; z/=np.linalg.norm(z); x=np.cross(z,(0,0,1)); x/=np.linalg.norm(x); y=np.cross(z,x)
    r=Ro.from_matrix(np.array([x,y,z])).as_rotvec()
    s=least_squares(lambda p:np.r_[(proj(p,O)-I).ravel(),(p[6]-1500)/40],[*r,*c,f],x_scale=[.1]*3+[100]*3+[100],loss='soft_l1',f_scale=15)
    if best is None or s.cost<best.cost: best=s
p=best.x; 
if __name__=='__main__':
    print(best.cost,p.round(2)); print((proj(p,O)-I).round())
    C=trimesh.load(R+'passenger_cover.stl'); L=[]
    for x in range(-655,-110,5):
        s=C.section([1,0,0],[x,0,0]); q=np.array(s.vertices); q=q[q[:,1]>900]; L.append(q[q[:,2].argmin()])
    L=np.array(L); u=proj(p,L)
    for n,x,yy in(('end tip',358,978),('end right',540,896),('lid left',556,900),('lid right',1598,960),('outer left',1620,962),('outer right',1848,975)):
        j=abs(u[:,0]-x).argmin(); print(n,L[j].round(),u[j].round(),'photo y',yy)
    import cv2
    im=cv2.imread('work/gb/a.jpg')
    for q in u.astype(int): cv2.circle(im,tuple(int(v) for v in q),4,(0,255,255),-1)
    for n,c in(('interior/stl/glove_box.stl',(0,255,0)),('interior/stl/dash_lower_end.stl',(255,0,255)),('interior/stl/dash_lower_end_outer.stl',(255,255,0)),('interior/stl/console_side_panel_right.stl',(0,0,255)),('interior/stl/glove_box_handle.stl',(0,160,255))):
        m=trimesh.load(n); w=proj(p,m.vertices); E=m.edges_unique[m.face_adjacency_angles.argsort()[-1:]] 
        e=m.face_adjacency_edges[m.face_adjacency_angles>.5]
        for a,b in e: cv2.line(im,tuple(int(v) for v in w[a]),tuple(int(v) for v in w[b]),c,1)
    cv2.imwrite('work/gb/ov.png',im[500:1536])
