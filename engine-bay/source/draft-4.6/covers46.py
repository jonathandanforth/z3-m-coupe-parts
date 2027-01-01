"""plastic engine covers 4.5: smooth moulded profiles, ribs on the flanks, lip round the left cover, arched cut-outs; place and size of caps
and stripes from two photos (R and B) solved together. Local frame a forward, v left, w up as in p3_v; final() puts it on the engine."""
import sys;sys.path.insert(0,'project/w/cad3')
from sdfkit import *
import cadquery as cq, p3_v as W
CS=M.CrossSection;JR=M.JoinType.Round
W.CR=[(105.5,27.2),(-257.,27.2)];W.CL=[(107.7,86),(-256.5,86)]
d_=np.radians(4-2.2677);R_=np.array([[1,0,0],[0,np.cos(d_),-np.sin(d_)],[0,np.sin(d_),np.cos(d_)]]);OFF=np.array([0,72+4.,690+4.5])
def final(p):return (np.asarray(p,float)-(0,75,690))@R_.T+OFF
def A34():
    A=np.zeros((3,4));A[:,0]=R_@W.F2;A[:,1]=R_@W.L;A[:,2]=R_@W.U2;A[:,3]=final(W.O2);return A
A_=A34()
def place(k):return k.transform(A_)                                      # local a,v,w -> car
def cs(p,r=0,n=20):
    p=np.array(p,float);p=p[::-1] if np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1])<0 else p;c=CS([p])
    if r:c=c.offset(-r,JR,2,n).offset(2*r,JR,2,n).offset(-r,JR,2,n)
    return c
AX=np.array([[0,0,1,0],[1,0,0,0],[0,1,0,0]],float)                         # x,y of the section -> v,w ; extrusion -> a
def ext(c,a0,a1):return M.Manifold.extrude(c,a1-a0).transform(AX).translate((a0,0,0))
def rounded(c,a0,a1,r,n=7):
    """extrusion with a rounded front end"""
    o=[ext(c,a0,a1-r)]
    for i in range(n):
        t0,t1=np.pi/2*i/n,np.pi/2*(i+1)/n;q=c.offset(-r*(1-np.cos((t0+t1)/2)),JR,2,20);o.append(ext(q,a1-r+r*np.sin(t0)-.002,a1-r+r*np.sin(t1)))
    return M.Manifold.batch_boolean(o,M.OpType.Add)
INV=None
def cad(w):
    """shape drawn in the old raw frame (p3_v functions) -> local frame"""
    if not isinstance(w,(list,tuple)):w=[w]
    o=[];B=np.array([W.F2,W.L,W.U2])
    for x in w:
        for s in x.solids().vals():
            v,f=s.tessellate(.03,.1);v=(np.array([p.toTuple() for p in v])-W.O2)@B.T;t=trimesh.Trimesh(v,f);t.merge_vertices();k=man(t);o.append(k if k.volume()>0 else man(trimesh.Trimesh(v,np.array(f)[:,::-1])))
    return M.Manifold.batch_boolean(o,M.OpType.Add)
def cylw(a,v,r,w0,w1,n=96):return M.Manifold.cylinder(w1-w0,r,r,n).translate((a,v,w0))
def loc(p):return (np.asarray(p,float)-A_[:,3])@A_[:,:3]
import sys as _s;_s.path.insert(0,'project/w/s2/t46')
from field46 import TE as _TE,M as _RM,PV as _PV,TR as _TR
CAPT=loc((np.array([-149.,-18.,790.5])-(3.6,2,-2)-_PV-_TR)@_RM+_PV);CAP=CAPT
def ribs(p0,p1,n,h,d=.95):
    """profile points of a flank with n small steps from p0 to p1; h size of a step"""
    p0,p1=np.array(p0,float),np.array(p1,float);t=(p1-p0)/np.linalg.norm(p1-p0);m=np.array([-t[1],t[0]]);L=np.linalg.norm(p1-p0)/n;o=[]
    for i in range(n):o+=[p0+t*L*(i+.0)+m*0,p0+t*L*(i+.62)+m*0,p0+t*L*(i+.70)-m*d,p0+t*L*(i+.92)-m*d]
    return [tuple(q) for q in o]+[tuple(p1)]
def right():
    out=cs(W.ROUT,.7);inn=cs(W.RIN,.5)
    b=rounded(out,-519,6.5,3.2)-ext(inn,-530,3.8)-ext(inn.offset(-3.6,JR,2,20),3,20)
    # the flank steps back at the front, lap by lap
    for i,(v0,v1) in enumerate(((-145.,-153.),(-153.,-163.),(-163.,-174.),(-174.,-200.))):b=b-M.Manifold.cube((60,abs(v1-v0),200)).translate((-3.5-3.2*i,v1,-180))
    # fixing cups under the round caps, opening for the oil filler
    for u,s in W.CR:
        b=b+cad(W.bcyl(u,s,W.RC+2.6,-9.5,-.05));b=b-cad([W.bcyl(u,s,W.RC,-2.6,6)])-cad([W.bcyl(u,s,W.RC-3,-7,1)])-cad([W.bcyl(u,s,4.2,-20,1)])
        for d in(-1,1):b=b-cad(W.brect(u-3.2,u+3.2,s+d*W.RC-1.9,s+d*W.RC+1.9,-1.8,3))
    # 4.6: raised collar round the oil filler, under the knobs of the cap
    t=float(CAP[2])-14.2;pr=[(34.6,-6.2),(41.8,-6.2),(43.8,-3.6),(43.8,-1.2),(42.2,-.2),(40.2,.6),(39.4,t-.9),(38.5,t),(36.4,t),(35.4,t-.5),(34.6,t-1.6)];co=M.Manifold.revolve(CS([pr]),128).translate((CAP[0],CAP[1],0));low=ext(inn,-530,3.8)
    b=b-cylw(CAP[0],CAP[1],36.6,-60,40);b=(b+(co-low))-cylw(CAP[0],CAP[1],34.6,-60,40);print('collar top above the cover',t)
    return b-cad(W.bstripes(-.6,2))-cad(W.letters(-.6,2))
def left():
    P=[(33.6,-3),(33.6,6.4)]+ribs((36.2,8.4),(48.2,18.3),4,1)[0:]+[(51,W.TL(51)),(120.5,W.TL(120.5)),(124.,20.6)]+[(q[0],q[1]) for q in ribs((126.5,19.6),(139.,9.),4,1)]+[(152.5,4.4),(156.,.6),(165.5,-13.4),(165.5,-20)]
    out=cs(P,.45);inn=cs([(36.6,-40),(36.6,5.6),(43,12.6),(50,15.76),(119.7,18.548),(127.,15.9),(137.6,6.4),(150.6,1.8),(153.6,-1.4),(162.7,-14.6),(162.7,-60),(36.6,-60)],.6);b=rounded(out,-519,5.2,2.6)
    sl=M.Manifold.cube((120,240,80)).translate((0,-30,0));t=np.arctan(W.SL);sl=sl.rotate((0,np.degrees(t),0)).translate((W.A0,0,0))
    def plane_cut(d):                                                         # above the front field, which drops to the front and follows the slight tilt of the top
        k=M.Manifold.cube((140,260,90)).translate((-20,-130,0)).rotate((0,np.degrees(t),0)).rotate((np.degrees(np.arctan(.04)),0,0));return k.translate((W.A0,53.5,float(W.TL(53.5))-d))
    b=b-(plane_cut(0)^M.Manifold.cube((60,300,200)).translate((W.A0,-60,-100)))
    i=ext(inn,-530,2.6)-plane_cut(2.6)*1 if False else ext(inn,-530,2.6)-(plane_cut(2.6)^M.Manifold.cube((60,300,200)).translate((W.A0-.6,-60,-100)));b=b-i-ext(cs([(37,-60),(37,2.9),(126,2.2),(150.,-7.),(162.,-24.),(162.,-60)]),0,20)
    # lip along the foot of the front and of the inner side
    lip=ext(cs([(32.2,3.1),(32.2,5.1),(129.,4.3),(129.,2.3)],.6),-519,7.4)-ext(cs([(37,-10),(37,12),(126,12),(126,-10)]),-530,2.4);b=b+lip
    # arched cut-outs for the intake runners
    th=np.linspace(0,np.pi,40);n=2.6
    COILS=[u-188.4+200 for u in(129.5,42.5,-46.,-133.,-218.,-299.)]                       # middle of the runners where they leave the cover, photo R on the plan
    for c in COILS:
        u0,u1=(c-27.5,c+27.5) if c>-280 else (-345,c+27.5);hw=(u1-u0)/2;m=(u0+u1)/2-200;top=(4.4 if c>120 else 6. if c>40 else 7.4 if c>-50 else 6.6 if c>-140 else 6.) if c>-280 else 14;h=top+24
        q=[(m+hw*np.sign(np.cos(x))*abs(np.cos(x))**(2/n),-24+h*np.sin(x)**(2/n)) for x in th];q=[(-x,y) for x,y in q]    # x mirrored: section seen along +v
        b=b-M.Manifold.extrude(cs(q),50).transform(np.array([[-1,0,0,0],[0,0,1,127.5],[0,1,0,0]],float))
    for u,v in W.CL:
        b=b+cad(W.tcyl(u,v,W.RL+2.6,-7.5,-.05));b=b-cad(W.tcyl(u,v,W.RL,-2.6,6))-cad(W.tcyl(u,v,W.RL-3,-5.2,1))-cad(W.tcyl(u,v,3.6,-20,1))
        for d in(-1,1):b=b-cad(W.trect(u-200-2.8,u-200+2.8,v+d*W.RL-1.8,v+d*W.RL+1.8,-1.8,3))
    return b-cad(W.lstripes(-.6,3))
def pieces(n):
    if n=='engine-cover-right':return right()
    if n=='engine-cover-left':return left()
    return cad({'engine-cover-lettering':W.silver_r,'engine-cover-stripes':lambda:W.lstripes(-.6,1.0)}[n]()) if n in('engine-cover-lettering','engine-cover-stripes') else cad(W.reg_fn(n)())
if __name__=='__main__':
    import preg
    W.reg_fn=lambda n:preg.R[n]['fn'];os.makedirs('work/e46/fine',exist_ok=True)
    for n in sys.argv[1:] or ['engine-cover-right','engine-cover-left','engine-cover-lettering','engine-cover-stripes','engine-cover-caps','injector-cover-caps']:
        k=place(pieces(n));ds=sorted(k.decompose(),key=lambda q:-q.volume());ds=[q for q in ds if q.volume()>(20 if 'cover-l' in n or 'right' in n else 3)]
        if n in('engine-cover-right','engine-cover-left'):ds=ds[:1]
        k=ds[0] if len(ds)==1 else M.Manifold.batch_boolean(ds,M.OpType.Add);t=unman(k.simplify(.004));t.export(f'work/e46/fine/{n}.stl');q=k
        for e in(.004,.01,.02,.03,.05,.08):
            q=k.simplify(e)
            if q.num_tri()<19000:break
        u=unman(q);u.export(f'work/e46/{n}.stl');print(n,len(ds),'bodies',len(t.faces),len(u.faces),trimesh.load(f'work/e46/{n}.stl').is_watertight,round(k.volume()/1e3,1),t.bounds.round(1).tolist())
