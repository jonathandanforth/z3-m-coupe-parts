from gbpnp import *
from shapely.geometry import MultiPoint,LineString,Point
A=trimesh.load(R+'airbag_lid.stl').vertices; V=trimesh.load(R+'side_vent_right.stl').vertices
ap=np.array([(297,510),(330,545),(400,568),(600,578),(900,582),(1200,588),(1310,580),(1365,530),(1388,400),(1370,355),(1300,342),(1100,333),(900,333),(700,360),(500,410),(380,455)])*k
vp=np.array([(1425,578),(1842,572),(1806,888),(1402,860),(1640,575),(1600,874),(1825,730),(1412,720)])*k
C=trimesh.load(R+'passenger_cover.stl'); L=[]
for x in range(-655,-240,8):
    q=np.array(C.section([1,0,0],[x,0,0]).vertices); q=q[q[:,1]>900]; L.append(q[q[:,2].argmin()])
L=np.array(L); lp=np.array([(560,878),(700,880),(900,885),(1200,908),(1400,923),(1560,935),(1700,942),(1800,948)])*k
def d(h,P): return np.array([h.distance(Point(q)) for q in P])
def res(p):
    h=MultiPoint(proj(p,A)).convex_hull.exterior; v=MultiPoint(proj(p,V)).convex_hull.exterior; l=LineString(proj(p,L))
    return np.r_[d(h,ap),d(v,vp),d(l,lp),np.linalg.norm(proj(p,O[-1:])-I[-1:],axis=1),(p[6]-1490)/8]
best=None
for dz in(0,150,300):
    q=p.copy(); c=np.array((-420,1500,850+dz)); z=np.array((-420,960,770.))-c; z/=np.linalg.norm(z); x=np.cross(z,(0,0,1)); x/=np.linalg.norm(x); y=np.cross(z,x)
    q=np.r_[Ro.from_matrix(np.array([x,y,z])).as_rotvec(),c,1490]
    s=least_squares(res,q,x_scale=[.1]*3+[100]*4,loss='soft_l1',f_scale=10,diff_step=1e-5,max_nfev=80); print(s.cost,s.x.round(2))
    if best is None or s.cost<best.cost: best=s
P=best.x; np.save('gbcam.npy',P); print(res(P).round(1))
if 1:
    p=P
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
    cv2.imwrite('work/gb/ov2.png',im[500:1536])
