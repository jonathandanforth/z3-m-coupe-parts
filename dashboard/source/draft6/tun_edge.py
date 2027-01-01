from ov6 import *
p=C['ri']; H,W=cv2.imread('work/ov/riycz7.png').shape[:2]
m=trimesh.load('w6/dash_driver_cover.stl'); b=trimesh.load('w6/dash_body.stl') ; q=trimesh.util.concatenate([m]); 
s=4; W2,H2=W+800,H+500; yy,xx=np.mgrid[-250:H+250:s,-400:W+400:s]; uv=np.c_[xx.ravel(),yy.ravel()].astype(float); D=ray(p,uv)
T=np.asarray(q.vertices); 
def cast(D):   # vtk ray casting, light on memory
    import vtk
    from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
    global OB
    if 'OB' not in globals():
        pd=vtk.vtkPolyData(); P=vtk.vtkPoints(); P.SetData(numpy_to_vtk(T.copy(),deep=1)); pd.SetPoints(P); c=np.c_[np.full(len(q.faces),3),q.faces].astype(np.int64).ravel(); ca=vtk.vtkCellArray(); ca.SetCells(len(q.faces),numpy_to_vtkIdTypeArray(c,deep=1)); pd.SetPolys(ca); OB=vtk.vtkStaticCellLocator(); OB.SetDataSet(pd); OB.BuildLocator(); OB.pd=pd
    o=np.full((len(D),3),np.nan); t=vtk.reference(0.); x=[0,0,0]; pc=[0,0,0]; si=vtk.reference(0); a=p[3:6]
    for i,d in enumerate(D):
        if OB.IntersectWithLine(a,a+d*900,1e-6,t,x,pc,si): o[i]=x
    return o
hit=~np.isnan(cast(D)[:,0]).reshape(xx.shape)
f=(~hit).astype('u1'); n,l,st,_=cv2.connectedComponentsWithStats(f,connectivity=4); c=l[(H//2+250)//s,(W//2+400)//s]; print(st[c],xx.shape); g=(l==c).astype('u1'); k,_=cv2.findContours(g,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); k=max(k,key=len)[:,0].astype(float)
ctr=k.mean(0); k2=k+(k-ctr)/np.linalg.norm(k-ctr,axis=1,keepdims=True)*1.6; uv=k2*s+[-400,-250]; D=ray(p,uv); E=cast(D); E=E[~np.isnan(E[:,0])]; 
np.save('work/ov/open_edge.npy',E); print(len(k),len(E),E.min(0).round(),E.max(0).round()); 
for j in range(0,len(E),len(E)//24): print(E[j].round(1).tolist())
