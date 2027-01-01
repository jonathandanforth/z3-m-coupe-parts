import trimesh,numpy as np,sys
from PIL import Image
# simple shaded z-buffer render
def render(ms,eye,at,span,sz=700,up=(0,0,1)):
    eye=np.array(eye,float);at=np.array(at,float);f=at-eye;f/=np.linalg.norm(f);r=np.cross(f,up);r/=np.linalg.norm(r);u=np.cross(r,f)
    img=np.full((sz,sz,3),245.);zb=np.full((sz,sz),1e9);k=sz/span
    for m,col in ms:
        V=(m.vertices-at);p=np.c_[V@r*k+sz/2,-V@u*k+sz/2,V@f]; n=m.vertex_normals; L=.25+.6*np.clip(n@(np.array([.3,0,.5])*1+(-f)*.8)/1.0,0,1.2)
        e=m.edges_unique_length.max()*k; pts,fi=trimesh.sample.sample_surface(m,int(min(m.area*k*k*4,6e6)),seed=0); V=pts-at; q=np.c_[V@r*k+sz/2,-V@u*k+sz/2,V@f]
        b=trimesh.triangles.points_to_barycentric(m.triangles[fi],pts); l=(L[m.faces[fi]]*b).sum(1); ix=q[:,:2].astype(int); g=((ix>=0)&(ix<sz)).all(1); ix=ix[g];dz=q[g,2];l=l[g]
        o=np.argsort(-dz); ix=ix[o];dz=dz[o];l=l[o]; a=dz<zb[ix[:,1],ix[:,0]]; ix=ix[a]; img[ix[:,1],ix[:,0]]=np.outer(l[a],col); zb[ix[:,1],ix[:,0]]=dz[a]
    return Image.fromarray(img.clip(0,255).astype('uint8'))
if __name__=='__main__':
    M=trimesh.load(sys.argv[1]); c=M.bounds.mean(0); g=(150,152,158); a=[(M,g)]
    vs=[(0,900,250),(500,700,350),(-600,600,200),(0,-900,100),(-500,-700,-50),(900,0,50)]
    W=Image.new('RGB',(2100,1400))
    for i,v in enumerate(vs): W.paste(render(a,c+v,c,480),(i%3*700,i//3*700))
    W.save(sys.argv[2])
