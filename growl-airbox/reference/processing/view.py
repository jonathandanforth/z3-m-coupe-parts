import trimesh,numpy as np
from PIL import Image
s=trimesh.load('/mnt/user-data/uploads/757ded2f-BMW_Airbox_for_1999_S52_E36_M_Coupe.glb',process=False)
g=list(s.geometry.values())[0]
T=s.graph.get(list(s.graph.nodes_geometry)[0])[0]
v=trimesh.transform_points(g.vertices,T)
mat=g.visual.material
im=np.asarray((mat.baseColorTexture if hasattr(mat,'baseColorTexture') else mat.image).convert('RGB'))
uv=g.visual.uv
h,w=im.shape[:2]
c=im[np.clip(((1-uv[:,1])*h).astype(int),0,h-1),np.clip((uv[:,0]*w).astype(int),0,w-1)]
np.savez('scan/scan.npz',v=v,f=g.faces,c=c,uv=uv); Image.fromarray(im).save('scan/tex.png')
print(im.shape,v.min(0),v.max(0))
def splat(a,b,d,sg,name,R=1000):
    lo=v.min(0);hi=v.max(0);sc=R/max(hi[a]-lo[a],hi[b]-lo[b])
    # sample faces centroid + verts
    fc=v[g.faces].mean(1);cc=c[g.faces].mean(1).astype(np.uint8)
    P=np.r_[v,fc];C=np.r_[c,cc]
    x=((P[:,a]-lo[a])*sc).astype(int);y=((hi[b]-P[:,b])*sc).astype(int)
    o=np.argsort(sg*P[:,d]); I=np.zeros((R+3,R+3,3),np.uint8)
    for dx in(0,1,2):
        for dy in(0,1,2): pass
    for k in(0,1):
        I[y[o]+k,x[o]+k]=C[o];
    I[y[o],x[o]]=C[o]
    Image.fromarray(I).save(name)
splat(0,2,1,1,'scan/top.png');splat(0,1,2,1,'scan/front.png');splat(2,1,0,1,'scan/side.png')
