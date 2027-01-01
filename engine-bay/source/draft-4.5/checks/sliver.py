import trimesh,numpy as np,os,sys
D='project/w/d3/light/';R=[]
def st(m):
    a=np.degrees(m.face_adjacency_angles);e=m.vertices[m.face_adjacency_edges];L=np.linalg.norm(e[:,1]-e[:,0],axis=1);T=m.triangles;l=np.stack([np.linalg.norm(T[:,i]-T[:,(i+1)%3],axis=1) for i in range(3)],1).max(1);h=2*m.area_faces/np.maximum(l,1e-9)
    F=m.face_adjacency;hm=h[F].min(1);k=(L>6)&(a>15)&(hm<.25);return L[k].sum(),k.sum(),(h<.05).sum()
if __name__=='__main__':
    for f in sorted(os.listdir(D)):
        m=trimesh.load(D+f);s=st(m);R.append((s[0].round(),s[1],s[2],len(m.faces),f[:-4]))
    R.sort(reverse=True);print(R[:45])
