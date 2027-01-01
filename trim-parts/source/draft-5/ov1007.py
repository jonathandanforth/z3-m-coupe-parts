"""model over IMG_1007 with the car camera: visible feature edges only"""
from cf import *; import trimesh,cadquery as cq
M=np.load('place.npy'); x0,y0,w,h,k=720,140,320,330,3.2
im=cv2.imread('project/w/n6/look/console-free-IMG_1007.jpg')[y0:y0+h,x0:x0+w]; im=(255*(im/255.)**.6).astype(np.uint8); im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); raw=im.copy()
ms=[trimesh.load(f'loc_{n}.stl') for n in('upper','lower')]; ms=[m.apply_transform(M) for m in ms]; eye=pc[3:6]; al=trimesh.util.concatenate(ms); ri=al.ray
for n,c in(('upper',(0,0,255)),('lower',(255,140,0))):
    s_=cq.importers.importStep(f'loc_{n}.step')
    for e in s_.edges().vals():
        m=max(3,int(e.Length()/1.5)); P=np.array([p.toTuple() for p in e.positions(np.linspace(0,1,m))]); X=np.c_[P,np.ones(m)]@M.T; X=X[:,:3]; d=eye-X; L=np.linalg.norm(d,axis=1); d/=L[:,None]; vis=~ri.intersects_any(X+d*.8,d); u=(pj7(X)-(x0,y0))*k
        for a,b,i,j in zip(u[:-1],u[1:],vis[:-1],vis[1:]):
            if i and j: cv2.line(im,tuple(np.round(a*8).astype(int)),tuple(np.round(b*8).astype(int)),c,1,cv2.LINE_AA,3)
cv2.imwrite('ov1007.png',np.hstack([raw,im]))
