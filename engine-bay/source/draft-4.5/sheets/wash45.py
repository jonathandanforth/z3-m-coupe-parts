"""4.5: windshield washer tank as a blow-moulded shell; outline and creases of the top measured in two photos of S52 M Coupes (cameras s2/camr2p.npy and camtdv).
Outer skin = smooth union of a main body, a front leg and a foot; inner skin = the same field 3 mm further in."""
import numpy as np,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
def smin(a,b,r):h=np.clip(.5+.5*(b-a)/r,0,1);return b+(a-b)*h-r*h*(1-h)
def smax(a,b,r):return -smin(-a,-b,r)
def pl(P,n,p):n=np.array(n,float);n/=np.linalg.norm(n);return (P-np.array(p,float))@n
CAP=np.array((-479.,-150.,733.2));PUMP=(-356.,-221.);LP=np.array((-546.,-284.,569.6));LN=np.array((.494,-.29,.82));LN=LN/np.linalg.norm(LN);LP=LP+LN*2.
SP=np.array((-374.6,-199.,562.));SN=np.array((.83,.23,-.5));SN=SN/np.linalg.norm(SN)     # level switch in the lower inner side
PZ=732.;FA=np.array((-560.,-124.));FN=np.array((-.640,-.768))          # flat rear part of the top; crease that runs from the outer rear corner to the leg
def sg(t):t=np.clip(t,0,1);return t*t*(3-2*t)
def topz(x,y):
    """top skin: flat behind the crease, a slanted pad with the level mark in front of it (left), falling to the leg (right)"""
    d=(x-FA[0])*FN[0]+(y-FA[1])*FN[1];sp=lambda t,r:.5*(t+np.sqrt(t*t+r*r))-.0*r
    p1=-.12*sp(-216-y,5.);p2=p1-.25*sp(d,5.)-.62*sp(-284-y,8.)*sg((x+446)/26.);p3=-.21*sp(d,4.);k=sg((x+455.5+.05*(y+222)+4)/8.);return PZ+1.4+p3*(1-k)+p2*k
def field(P,neck=True):
    x,y,z=P[...,0],P[...,1],P[...,2]
    e=.5;gx=(topz(x+e,y)-topz(x-e,y));gy=(topz(x,y+e)-topz(x,y-e));top=(z-topz(x,y))/np.sqrt(1+gx*gx+gy*gy)
    i1=pl(P,(1,0,.27),(-368.,0,728));i2=pl(P,(1,0,.2),(-383.,0,700));w=sg((y+276)/36.);inn=i1*w+i2*(1-w)
    # rear wall: right half stands 5 mm further back than the left half
    rear=y+82.-4.5*sg((x+480)/24.)-.02*(z-728);out=pl(P,(-1,-.028,-.05),(-570.,-175,728));fr=-y-290.5+7.*sg((x+455)/16.)-.1*np.maximum(712-z,0)*sg((-455-x)/10.);fr=np.where(z<640,-y-290.,fr)
    lego=-423.-x-.05*(700-z);legf=pl(P,(0,-1,.12),(0,-327,690))
    # floor: follows the wheel housing below with some air
    f1=pl(P,(-.70,.88,-1),(-470,-240,572));f2=pl(P,(-.72,.42,-1),(-470,-240,569));f3=518.5-z
    f4=(694+2.5*(y+101)+1.15*np.clip(-510-x,-200,0)-z)/2.95;fl=smax(smax(smax(f1,f2,14),f3,8),f4,14)
    inn=smax(inn,pl(P,(1,.2,-.5),(-334,-194,645)),20)          # hidden lower part leans away from the engine: room for the two hoses
    body=smax(smax(inn,rear,20),out,46);f_=smin(fr,smax(lego,legf,13),12);b=smax(body,f_,26);r_=np.interp(x,[-440,-400],[26,20])
    b=smax(b,top,np.interp(y,[-300,-240],[13,10]));b=smax(b,fl,16)
    # pump pocket in the inner side: round, open to the engine, arched at the top
    px,py=PUMP;h=np.clip((z-640)/60,0,1);r=20.5*np.sqrt(np.clip(1-h**2.,0,1));u=np.maximum(px-x,0);k=np.hypot(u,y-py)-r;k=np.maximum(k,z-700.5);k=np.where(z>640,k*.8,k);b=smax(b,-np.maximum(k,543-z),4)
    if neck:
        rr=np.hypot(x-CAP[0],y-CAP[1]);b=smin(b,np.maximum(rr-26.6,np.maximum(z-CAP[2]-3.,709-z)),2.5)
    # lug with the pad for the push button, standing on the wheel housing
    lx=np.interp(z,[572,640,684],[-543,-537,-534]);lug=np.maximum(np.maximum(abs(x-lx)-2.2,abs(y+284)-10),np.maximum(z-690,574-z));b=smin(b,lug,5)
    q=P-LP;a=q@LN;pad=np.maximum(np.sqrt(np.maximum((q*q).sum(-1)-a*a,0))-14,abs(a)-1.7);b=smin(b,pad,3)
    b=smax(b,12.-np.hypot(np.hypot(x+335,y+223)*1.,np.maximum(abs(z-604)-14,0)),5)      # room for the lower bolt of the front cover
    return b
def seam(P):
    """mould parting line, a fine ridge from the leg up to the filler neck, as in both photos"""
    L=np.array([(-404,-323),(-408,-305),(-418,-280),(-428,-255)]);d=np.full(P.shape[:-1],1e9)
    for a,b in zip(L,L[1:]):
        t=np.clip(((P[...,:2]-a)@(b-a))/((b-a)@(b-a)),0,1);d=np.minimum(d,np.linalg.norm(P[...,:2]-a-t[...,None]*(b-a),axis=-1))
    return d
def build(h=1.6,wall=3.,out='work/n45/washer-tank',cap=17500):
    import pyvista as pv,trimesh,manifold3d as M
    lo=np.array((-582.,-342,510));hi=np.array((-304.,-62,744));n=((hi-lo)/h).astype(int)+1;ax=[lo[i]+h*np.arange(n[i]) for i in range(3)]
    G=np.stack(np.meshgrid(*ax,indexing='ij'),-1);F=field(G);s=seam(G);fo=F-.8*np.exp(-(s/1.5)**2)*(G[...,2]>560)
    x,y,z=G[...,0],G[...,1],G[...,2];rr=np.hypot(x-CAP[0],y-CAP[1]);inner=field(G,False)+wall
    inner=np.minimum(inner,np.maximum(rr-22.7,696-z))               # open filler neck
    inner=np.minimum(inner,np.maximum(np.hypot(x-PUMP[0],y-PUMP[1])-8.4,np.maximum(z-548,530-z)))   # hole for the pump grommet
    q=G-SP;a=q@SN;inner=np.minimum(inner,np.maximum(np.sqrt(np.maximum((q*q).sum(-1)-a*a,0))-10.8,abs(a)-9))      # hole for the grommet of the level switch
    q=G-LP;a=q@LN;inner=np.minimum(inner,np.maximum(np.sqrt(np.maximum((q*q).sum(-1)-a*a,0))-3.6,abs(a)-6))      # hole for the push button
    def iso(f):
        f=f.copy()
        for a in range(3):
            for e in(0,-1):np.moveaxis(f,a,0)[e]=5.
        g=pv.ImageData(dimensions=n,spacing=(h,)*3,origin=lo);g['f']=f.ravel(order='F');c=g.contour([0.],scalars='f').triangulate();t=trimesh.Trimesh(np.asarray(c.points,float),np.asarray(c.regular_faces));t.merge_vertices();
        if t.volume<0:t.invert()
        q=M.Mesh(np.asarray(t.vertices,'f4'),np.asarray(t.faces,'u4'));q.merge();return M.Manifold(q)
    A,B=iso(fo),iso(inner);print('outer',A.status(),A.volume()/1e6,'l; inner',B.volume()/1e6,'l')
    def dec(k,nt):
        k=k.simplify(.006);g=k.to_mesh();d=pv.PolyData.from_regular_faces(np.array(g.vert_properties[:,:3],float),np.array(g.tri_verts)).decimate(1-nt/k.num_tri(),volume_preservation=True)
        q=M.Mesh(np.asarray(d.points,'f4'),np.asarray(d.regular_faces,'u4'));q.merge();r=M.Manifold(q);print('decimated',k.num_tri(),r.num_tri(),r.status(),round(r.volume()/k.volume()-1,5));return r
    T=dec(A,int(cap*.62))-dec(B,int(cap*.3));T=max(T.decompose(),key=lambda k:k.volume()).simplify(.01);g=T.to_mesh();m=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts)
    print('tri',len(m.faces),'tight',m.is_watertight,'wall volume cm3',m.volume/1e3,m.bounds.round(1).tolist());m.export(out+'.stl');return m
def faceted(stl,out):
    """STEP of the finished mesh, one closed solid of flat faces"""
    import trimesh,cadquery as cq
    from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing as SW
    from OCP.TopoDS import TopoDS
    from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeSolid as MS
    import pyvista as pv
    import manifold3d as M
    m0=trimesh.load(stl);q=M.Mesh(np.asarray(m0.vertices,'f4'),np.asarray(m0.faces,'u4'));q.merge();k=M.Manifold(q)
    for t in(.3,.4,.5,.6,.8,1.):
        r=k.simplify(t)
        if r.num_tri()<6200:break
    g=r.to_mesh();m=trimesh.Trimesh(g.vert_properties[:,:3],g.tri_verts);print('light mesh for the STEP',len(m.faces),m.is_watertight);s=SW(.01)
    for t in m.triangles:
        w=cq.Wire.makePolygon([cq.Vector(*map(float,p)) for p in t],close=True);s.Add(cq.Face.makeFromWires(w).wrapped)
    s.Perform();sh=cq.Shape.cast(s.SewedShape());k=cq.Solid(MS(TopoDS.Shell_s(sh.Shells()[0].wrapped)).Solid());print('step',sh.ShapeType(),k.isValid(),round(k.Volume()/1e3,1),round(m.volume/1e3,1));cq.exporters.export(cq.Workplane(obj=k),out)
if __name__=='__main__':
    if 'draft' in sys.argv:build(h=2.2,cap=16000)
    elif 'fine' in sys.argv:build(h=1.15,out='work/n45/fine/washer-tank',cap=60000)
    else:build(h=1.3);faceted('work/n45/washer-tank.stl','work/n45/step/washer-tank.step')
