import sys;sys.argv=['x'];sys.path[:0]=['work/w/ov','work/w/src','work/w']
from rend import *
from scipy.spatial.transform import Rotation as R
z=np.load('work/w/ov/cams7_good.npz')
CC=dict(a=(768,1024),b=(1024,682.5),c=(1024,682.5),d=(768,1024),h=(1024,768))
def pj(p,P,c): q=R.from_rotvec(p[:3]).apply(np.atleast_2d(P)-[740,1385,560])+p[3:6]; return q[:,:2]/q[:,2:]*p[6]+c
S=trimesh.load('out/door_shell.stl'); NT=trimesh.load('out/stl/door_hinge_nuts.stl')
Y0,Y1,Z0,Z1=835,960,380,720; pts=np.array([(691,y,q) for y in(Y0,Y1) for q in(Z0,Z1)],float); out=[]
for k in 'abch':
    im=photo(k,1); P=pj(z[k],pts,CC[k]); a=np.maximum(P.min(0)-20,0).astype(int); b=P.max(0).astype(int)+20; K=max(1,1500/max(b-a)); 
    c=im[a[1]:b[1],a[0]:b[0]]; c=cv2.resize(c,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); o=c.copy()
    def ln(A,B,col):
        for u,v in zip(((pj(z[k],A,CC[k])-a)*K).astype(int),((pj(z[k],B,CC[k])-a)*K).astype(int)): cv2.line(o,tuple(map(int,u)),tuple(map(int,v)),col,1,cv2.LINE_AA)
    for q in range(Z0,Z1,20):
        L=trimesh.intersections.mesh_plane(S,[0,0,1],[0,0,q]); L=L[(L[:,:,1].max(1)<945)]; ln(L[:,0],L[:,1],(255,0,255))
    e=NT.face_adjacency_edges[NT.face_adjacency_angles>.5]; ln(NT.vertices[e[:,0]],NT.vertices[e[:,1]],(255,255,0))
    g=np.hstack([c,o]) if c.shape[0]>c.shape[1] else np.vstack([c,o]); cv2.imwrite(f'edge/f_{k}.png',g); print(k,g.shape,K)
print()
def back(k,px,X):   # pixel in the crop -> Y,Z on the plane x=X(z)
    im=photo(k,1); P=pj(z[k],pts,CC[k]); a=np.maximum(P.min(0)-20,0).astype(int); b=P.max(0).astype(int)+20; K=1500/max(b-a)
    u=(np.array(px)/K+a-CC[k])/z[k][6]; r=R.from_rotvec(z[k][:3]).inv(); C=r.apply(-z[k][3:6])+[740,1385,560]; d=r.apply(np.c_[u,np.ones(len(u))]); q=np.full(len(u),550.)
    for _ in range(9): t=(X(q)-C[0])/d[:,0]; P=C+d*t[:,None]; q=P[:,2]
    return P[:,1:].round(0).astype(int).tolist()
st=lambda q:699-.054*(q-400); cf=lambda q:681-.054*(q-400)
crd=dict(b=[(282,640),(258,900),(237,1100),(215,1290)],c=[(312,650),(285,850),(255,1060),(225,1220)]); stl=dict(b=[(305,640),(283,900),(262,1080),(235,1290)],c=[(335,650),(310,850),(292,1000),(262,1150)])
for k in 'bc': print(k,'card edge',back(k,crd[k],cf),'steel corner',back(k,stl[k],st))
for q in(420,450,500,550,600,650,700): L=trimesh.intersections.mesh_plane(S,[0,0,1],[0,0,q]).reshape(-1,3); s=L[(L[:,1]<945)&(np.abs(L[:,0]-st(q))<3)]; print(q,'model corner Y',s[:,1].min().round(1))
def bk(k,px,X):
    u=(np.array(px,float)*1.024-CC[k])/z[k][6]
    if PH[k][1]: u=(np.array([2048-px[0]*1.024,px[1]*1.024])-CC[k])/z[k][6]
    r=R.from_rotvec(z[k][:3]).inv(); C=r.apply(-z[k][3:6])+[740,1385,560]; d=r.apply(np.r_[u,1]); return np.round((C+d*(X-C[0])/d[0])[1:]).astype(int).tolist(),C.round().tolist()
for X in(620,640,660): print(X,'grille front upper',bk('b',(1722,332),X)[0],bk('c',(262,318),X)[0])
for X in(655,670): print(X,'insert corner',bk('b',(1797,690),X)[0],bk('c',(183,690),X)[0])
for X in(665,675): print(X,'handle frame front/rear',bk('b',(1183,575),X)[0],bk('c',(822,575),X)[0],bk('b',(1008,580),X)[0],bk('c',(1002,585),X)[0])
print(bk('b',(1000,600),660)[1])
b='a'; im=photo('a',1);P=pj(z['a'],pts,CC['a']);a=np.maximum(P.min(0)-20,0).astype(int);b=P.max(0).astype(int)+20;K=1500/max(b-a)
u=((np.array([(705,480),(1270,553),(700,335),(1250,345)])/K+a-CC['a'])/z['a'][6]); r=R.from_rotvec(z['a'][:3]).inv(); C=r.apply(-z['a'][3:6])+[740,1385,560]; d=r.apply(np.c_[u,np.ones(4)]); print('black: holes, corner',(C+d*((np.array([682,690,691,699])-C[0])/d[:,0])[:,None])[:,1:].round().tolist())
print('CAP')
for X in(640,665,690):
    print(X,'b',[bk('b',p,X)[0] for p in((1863,350),(1928,358),(1925,412),(1888,425))],'c',[bk('c',p,X)[0] for p in((103,332),(36,340),(38,395),(85,405))])
for k in 'bc':
    im=photo(k,1); P=pj(z[k],np.array([(665,y,q) for y in(840,960) for q in(740,850)],float),CC[k]); a=np.maximum(P.min(0)-40,0).astype(int); b=P.max(0).astype(int)+40; c=im[a[1]:b[1],a[0]:b[0]]; K=900/c.shape[0]; c=cv2.resize(c,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); o=c.copy()
    for n,col in(('stl/door_front_cap',(255,255,0)),('door_shell',(255,0,255))):
        m=trimesh.load(f'out/{n}.stl'); e=m.face_adjacency_edges[m.face_adjacency_angles>.4]; V=m.vertices; e=e[(V[e][:,:,1].max(1)<960)&(V[e][:,:,2].min(1)>700)]
        q=((pj(z[k],V,CC[k])-a)*K).astype(int)
        for u,v in e: cv2.line(o,tuple(map(int,q[u])),tuple(map(int,q[v])),col,1,cv2.LINE_AA)
    cv2.imwrite(f'edge/cap_{k}.png',np.hstack([c,o]))
i=[cv2.imread(f'edge/cap_{k}.png') for k in 'bc']; w=min(x.shape[1] for x in i); cv2.imwrite('edge/cap.png',np.vstack([x[:,:w] for x in i]))
