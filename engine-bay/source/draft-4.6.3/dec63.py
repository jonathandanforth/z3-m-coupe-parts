import sys;sys.path[:0]=['project/w/cad3/sheets','work']
import trimesh,numpy as np,manifold3d as M,io
from sdfkit import man,unman
import pymeshlab as ml
def dec(t,nt,q=.3,pw=.01,topo=True):
    s=ml.MeshSet(verbose=False);s.add_mesh(ml.Mesh(np.asarray(t.vertices,float),np.asarray(t.faces)))
    s.meshing_decimation_quadric_edge_collapse(targetfacenum=int(nt),qualitythr=q,preserveboundary=True,preservenormal=True,preservetopology=topo,optimalplacement=True,planarquadric=True,planarweight=pw)
    m=s.current_mesh();return trimesh.Trimesh(m.vertex_matrix(),m.face_matrix())
def re(t):return trimesh.load(io.BytesIO(t.export(file_type='stl')),file_type='stl')
def sep(t,g=.006):
    """points that share one place but belong to different sheets are drawn apart a few microns, each toward its own facets, so that the file stays closed"""
    v=np.asarray(t.vertices,float).copy();f=np.asarray(t.faces)
    for it in range(4):
        u,inv,c=np.unique(v.astype('f4'),axis=0,return_inverse=True,return_counts=True);b=np.flatnonzero(c[inv.ravel()]>1)
        if not len(b):break
        C=np.zeros_like(v);n=np.zeros(len(v));m=v[f].mean(1)
        for k in range(3):np.add.at(C,f[:,k],m);np.add.at(n,f[:,k],1)
        d=C[b]/np.maximum(n[b],1)[:,None]-v[b];l=np.linalg.norm(d,axis=1);v[b]+=d*np.minimum(.4,g*(it+1)/np.maximum(l,1e-9))[:,None]
    return trimesh.Trimesh(v,f,process=False)
def closed(k):
    """trimesh of a manifold that is still closed after a trip through an STL file"""
    m=k.to_mesh();r=trimesh.Trimesh(m.vert_properties[:,:3],m.tri_verts,process=False);q=re(r);return q if q.is_watertight else re(sep(r))
def good(t,cap,vol=None):
    """mesh with at most cap triangles that is closed after a round trip through an STL file"""
    for f,q,pw in((.98,.3,.01),(.97,.3,.002),(.95,.1,.05),(.93,.5,.01),(.9,.3,.02),(.87,.3,.005),(.84,.2,.01),(.8,.3,.01)):
        d=dec(t,cap*f,q,pw) if len(t.faces)>cap*f else t;k=man(d)
        if k.status()!=M.Error.NoError or k.num_tri()==0:continue
        k=max(k.decompose(),key=lambda x:x.volume()) if vol is None else k
        for e in(0,.002,.005,.01,.02,.03):
            r=closed(k.simplify(e) if e else k)
            if r.is_watertight and len(r.faces)<=cap and abs(r.volume/t.volume-1)<.01:return r
    return None
