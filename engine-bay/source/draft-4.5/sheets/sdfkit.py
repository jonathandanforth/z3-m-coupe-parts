"""signed-distance modelling for moulded and cast parts: blends, shells, clean closed meshes, STEP. Units mm."""
import numpy as np,sys,os,trimesh,manifold3d as M
def smin(a,b,r):
    h=np.clip(.5+.5*(b-a)/r,0,1);return b+(a-b)*h-r*h*(1-h)
def smax(a,b,r):return -smin(-a,-b,r)
def grid(lo,hi,h):
    lo=np.array(lo,float);hi=np.array(hi,float);n=((hi-lo)/h).astype(int)+1;ax=[(lo[i]+h*np.arange(n[i])).astype('f4') for i in range(3)];return np.stack(np.meshgrid(*ax,indexing='ij'),-1),lo,n
def plane(P,n,p):n=np.array(n,'f4');n/=np.linalg.norm(n);return (P-np.array(p,'f4'))@n
def seg(P,a,b,ra,rb=None):
    """round cone between two points"""
    a=np.array(a,'f4');b=np.array(b,'f4');rb=ra if rb is None else rb;d=b-a;t=np.clip(((P-a)@d)/(d@d),0,1);return np.linalg.norm(P-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
def cyl(P,c,ax,r,h0,h1,e=0):
    """cylinder round axis ax through c, from h0 to h1"""
    ax=np.array(ax,'f4');ax/=np.linalg.norm(ax);q=P-np.array(c,'f4');a=q@ax;rr=np.sqrt(np.maximum((q*q).sum(-1)-a*a,0));f=np.maximum if not e else (lambda x,y:smax(x,y,e));return f(rr-r,np.maximum(h0-a,a-h1))
def poly2(x,y,pts,closed=False):
    """distance to a polyline in the plane, the running parameter (index + part) and side (+ on the left)"""
    p=np.array(pts,'f4');p=np.r_[p,p[:1]] if closed else p;D=np.full(x.shape,1e9,'f4');T=np.zeros(x.shape,'f4');S=np.zeros(x.shape,'f4')
    for i,(a,b) in enumerate(zip(p,p[1:])):
        d=b-a;t=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1])/(d@d),0,1);ex=x-a[0]-t*d[0];ey=y-a[1]-t*d[1];r=np.hypot(ex,ey);k=r<D-1e-4;D=np.where(k,r,D);T=np.where(k,i+t,T);S=np.where(k,np.sign(d[0]*(y-a[1])-d[1]*(x-a[0])),S)
    return D,T,S
def inpoly(x,y,pts):
    """signed distance to a closed polygon, negative inside"""
    p=np.array(pts,'f4');D,_,_=poly2(x,y,p,True);c=np.zeros(x.shape,bool);q=np.roll(p,-1,0)
    for a,b in zip(p,q):
        k=(a[1]>y)!=(b[1]>y);c^=k&(x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1]+1e-12)+a[0])
    return np.where(c,-D,D)
def mesh(f,lo,h,n,near=None):
    """zero level of the field as a closed mesh (field positive outside)"""
    import pyvista as pv
    f=np.array(f,'f4')
    for a in range(3):
        for e in(0,-1):np.moveaxis(f,a,0)[e]=np.maximum(np.moveaxis(f,a,0)[e],h)
    g=pv.ImageData(dimensions=tuple(int(q) for q in n),spacing=(h,)*3,origin=tuple(lo));g['f']=f.ravel(order='F');c=g.contour([0.],scalars='f',method='flying_edges').triangulate();t=trimesh.Trimesh(np.asarray(c.points,float),np.asarray(c.regular_faces));t.merge_vertices()
    if t.volume<0:t.invert()
    return big(t)
def man(t):q=M.Mesh(np.asarray(t.vertices,'f4'),np.asarray(t.faces,'u4'));q.merge();return M.Manifold(q)
def unman(k):g=k.to_mesh();return trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts)
def big(t,keep=1):
    k=man(t)
    if k.status()!=M.Error.NoError:print('not a manifold',k.status());return t
    d=sorted(k.decompose(),key=lambda q:-abs(q.volume()));return unman(d[0] if keep==1 else sum(d[1:keep],d[0]))
def remesh(t,err,emin,emax,it=8,feat=35):
    """even triangles, small ones only where the surface bends: smooth shading without blotches"""
    import pymeshlab as ml
    s=ml.MeshSet(verbose=False);s.add_mesh(ml.Mesh(np.asarray(t.vertices,float),np.asarray(t.faces)))
    s.meshing_isotropic_explicit_remeshing(iterations=it,adaptive=False,targetlen=ml.PureValue(emin),featuredeg=feat,checksurfdist=True,maxsurfdist=ml.PureValue(err))
    m=s.current_mesh();return trimesh.Trimesh(m.vertex_matrix(),m.face_matrix())
def decimate(t,nt,q=.5):
    import pymeshlab as ml
    s=ml.MeshSet(verbose=False);s.add_mesh(ml.Mesh(np.asarray(t.vertices,float),np.asarray(t.faces)))
    s.meshing_decimation_quadric_edge_collapse(targetfacenum=int(nt),qualitythr=q,preserveboundary=True,preservenormal=True,preservetopology=True,optimalplacement=True,planarquadric=True,planarweight=.002)
    m=s.current_mesh();return trimesh.Trimesh(m.vertex_matrix(),m.face_matrix())
def polish(t,f,lo,h,n,it=2):
    """pull the vertices exactly onto the zero level (the contour is linear inside a cell)"""
    from scipy.ndimage import map_coordinates as mc
    v=np.asarray(t.vertices,float).copy();lo=np.array(lo,float)
    G=None
    for _ in range(it):
        c=((v-lo)/h).T;d=mc(f,c,order=1,mode='nearest');g=np.stack([mc(f,((v+np.eye(3)[a]*h-lo)/h).T,order=1,mode='nearest')-mc(f,((v-np.eye(3)[a]*h-lo)/h).T,order=1,mode='nearest') for a in range(3)],-1)/(2*h);L=(g*g).sum(1);v-=np.where((L>.25)[:,None],g*(np.clip(d,-h/2,h/2)/np.maximum(L,.25))[:,None],0)
    return trimesh.Trimesh(v,t.faces,process=False)
def save(t,name,cap=17500,fine=None,out='work/n45'):
    """printable mesh (under 20,000 triangles for the master) and a finer one for the page"""
    os.makedirs(out+'/fine',exist_ok=True);r={}
    for nm,c in((f'{out}/fine/{name}.stl',fine or cap),(f'{out}/{name}.stl',cap)):
        d=decimate(t,c) if len(t.faces)>c else t;k=man(d)
        if k.status()!=M.Error.NoError or k.num_tri()==0:
            for e in(.01,.02,.04,.07,.1,.15,.2):
                k=man(t).simplify(e)
                if k.num_tri()<=c:break
        ks=sorted(k.decompose(),key=lambda q:-abs(q.volume()));k=ks[0] if len(ks)>1 and abs(ks[1].volume())<.02*abs(ks[0].volume()) else k
        d=unman(k)
        for e in(0,.004,.008,.015,.03):
            d=unman(k.simplify(e) if e else k);d.export(nm);d=trimesh.load(nm)
            if d.is_watertight:break
        r[nm]=d;print(name,'tri',len(d.faces),'tight',d.is_watertight,'cm3',round(d.volume/1e3,1),'raw',round(t.volume/1e3,1))
    return r[f'{out}/{name}.stl']
def step(stl,out,cap=5500):
    import cadquery as cq
    from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing as SW,BRepBuilderAPI_MakeSolid as MS
    from OCP.TopoDS import TopoDS
    m0=trimesh.load(stl);k=man(m0);r=k
    for t in(.02,.05,.1,.15,.2,.3,.4,.5,.6,.8,1.):
        r=k.simplify(t)
        if r.num_tri()<=cap:break
    sol=[]
    for d in r.decompose():
        if abs(d.volume())<1:continue
        m=unman(d);s=SW(.01)
        for t in m.triangles:
            try:s.Add(cq.Face.makeFromWires(cq.Wire.makePolygon([cq.Vector(*map(float,p)) for p in t],close=True)).wrapped)
            except Exception:pass
        s.Perform();sh=cq.Shape.cast(s.SewedShape());q=sh.Shells();q=max(q,key=lambda a:len(a.Faces()));k2=cq.Solid(MS(TopoDS.Shell_s(q.wrapped)).Solid())
        if k2.Volume()<0:k2=cq.Shape.cast(k2.wrapped.Reversed())
        sol.append(k2)
    v=sum(s.Volume() for s in sol);print('step',os.path.basename(out),len(sol),'solids',all(s.isValid() for s in sol),round(v/1e3,1),round(m0.volume/1e3,1))
    cq.exporters.export(cq.Workplane(obj=sol[0] if len(sol)==1 else cq.Compound.makeCompound(sol)),out)
