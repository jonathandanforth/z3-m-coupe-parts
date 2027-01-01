from gcad import *
import pickle
T0=time.time(); say=lambda *a:print(round(time.time()-T0,1),*a,flush=True)
T,L,R=d['T'],d['L'],d['R']; pick=lambda P,n:P[np.linspace(0,len(P)-1,n).round().astype(int)]
# one clean outline: top edge and nose, straight-ish lower edge, rear edge
from scipy.interpolate import splprep,splev
def sm(P,s,n,w=40.):
    wt=np.ones(len(P)); wt[[0,-1]]=w; tk,_=splprep(P.T,s=s,w=wt); return np.array(splev(np.linspace(0,1,n),tk)).T
T=sm(T,len(T)*.35**2,160); L=sm(L,len(L)*.3**2,60); R=sm(R,len(R)*.25**2,30); L[0]=T[-1]; L[-1]=R[0]; R[-1]=T[0]
OUT=[pick(T,26),pick(L,8),pick(R,6)]
shell,cF,cB=slab(d['F'],d['B']); say('slab',shell.isValid(),round(shell.Volume()))
Fx=lambda y,z:float(ev(cF,np.array([y]),np.array([z]))[0]); Bx=lambda y,z:float(ev(cB,np.array([y]),np.array([z]))[0])
prism=outline(OUT,700,860); skin=shell.intersect(prism); skin=skin.Solids()[0] if isinstance(skin,cq.Shape) else skin; say('skin',skin.isValid(),round(skin.Volume()))
# ---------- the chrome bar: crown, flanks and keel, as sections along y
yy,B3=d['yy'],d['bar']; zc=B3[:,12,2]; w=(B3[:,0,2]-B3[:,-1,2])/2; bu=B3[:,0,0]-ref(yy); bl=B3[:,-1,0]-ref(yy); cr=B3[:,:,0].max(1)-ref(yy)
m=(yy>368)&(yy<796); pf=lambda a,n:np.poly1d(np.polyfit((yy[m]-585)/215,a[m],n)); pz,pw,pu,pl,pc=pf(zc,4),pf(w,6),pf(bu,5),pf(bl,5),pf(cr,5); N=lambda y:(y-585)/215
Y0,Y1=367.8,797.5
def tip(y):
    a=min(1,np.sqrt(max(0,1-max(0,(Y0+8-y)/8)**2.6))); b=min(1,np.sqrt(max(0,1-max(0,(y-(Y1-4))/4)**2.3))); return max(a*b,.08)
def rail(y):
    "height (x) of the rail's top under the bar: a little above the hollow's floor"
    return Fx(y,float(pz(N(y))))+3.0
def barsec(y,g=0.,part='bar'):
    k=tip(y); u=N(y); z0=float(pz(u)); W=float(pw(u))*k+g; r=float(ref(y)); xu,xl,xc=r+float(pu(u)),r+float(pl(u)),r+float(pc(u))
    fr=np.clip((408-y)/24,0,1); fr=fr*fr*(3-2*fr); sk_=Fx(min(y,392),z0); xu+=fr*(max(xu,sk_+.3)-xu); xl+=fr*(max(xl,sk_+.3)-xl); xc+=fr*(max(xc,sk_+1.2+.75*float(pw(u)))-xc)
    h=(xc-(xu+xl)/2)*(.35+.65*k)+g; th=np.linspace(0,np.pi,15)
    X=(xu*(1+np.cos(th))+xl*(1-np.cos(th)))/2+h*np.sin(th)**.9; Z=z0+W*np.cos(th)
    lo=min(rail(y),min(xu,xl)-2.2) if 396<y<690 else min(Fx(y,z0)-3.2,min(xu,xl)-2.2)
    t=np.clip((y-388)/16,0,1) ; t=t*t*(3-2*t); s=np.clip((y-660)/40,0,1); s=s*s*(3-2*s)
    a=min(Fx(y,z0)-3.2,min(xu,xl)-2.2); b=min(rail(y),min(xu,xl)-2.2); lo=a*(1-t)+t*(b*(1-s)+a*s)
    kw=W*.70+g*.3
    lo-=g*2
    def fl(x,sg): h_=min(x-lo-.05,3.6); return [(x,z0+sg*W),(x-.33*h_,z0+sg*W*.985),(x-.62*h_,z0+sg*(W*.985*.45+kw*.55)),(x-h_,z0+sg*kw)]
    return y,list(zip(X,Z)),fl(xu,1),fl(xl,-1),lo,kw,z0
def wire(sec):
    y,c,u,l,lo,kw,z0=sec; P=lambda q:V(q[0],y,q[1]); S=lambda a:cq.Edge.makeSpline([P(q) for q in a])
    lu,ll=(lo,z0+kw*.93),(lo,z0-kw*.93)
    return cq.Wire.assembleEdges([S(c),S(l),cq.Edge.makeLine(P(l[-1]),P(ll)),cq.Edge.makeLine(P(ll),P(lu)),cq.Edge.makeLine(P(lu),P(u[-1])),S(u[::-1])])
YS=np.r_[Y0+.05,Y0+.5,Y0+1.5,Y0+3.5,Y0+7,Y0+12,388,394,399,404,408,412,416,422,430,438,448,460,480,510,540,570,600,630,660,680,700,720,745,770,790,Y1-5,Y1-3,Y1-1.6,Y1-.6,Y1-.05]
def bsurf(P,ky):
    "a clean face through the section points P[section][column]; all faces share the same spline along y, so their edges are the same curves"
    P=np.asarray(P,float); ns,nc,_=P.shape; t=make_interp_spline(YS,P[:,0],k=3).t; C=make_interp_spline(YS,P,k=3,t=t).c
    if ky==1: tv=np.array([0,0,1,1.])
    else:
        sv=np.linspace(0,1,nc); tv=make_interp_spline(sv,C[0],k=3).t; C=np.stack([make_interp_spline(sv,c,k=3,t=tv).c for c in C])
    A=TColgp_Array2OfPnt(1,ns,1,nc)
    for i in range(ns):
        for j in range(nc): A.SetValue(i+1,j+1,gp_Pnt(*map(float,C[i,j])))
    def km(t):
        u=np.unique(t); a_=TColStd_Array1OfReal(1,len(u)); m_=TColStd_Array1OfInteger(1,len(u))
        for i,v in enumerate(u): a_.SetValue(i+1,float(v)); m_.SetValue(i+1,int((t==v).sum()))
        return a_,m_
    (a_,m_),(b_,n_)=km(t),km(tv); return cq.Face(BRepBuilderAPI_MakeFace(Geom_BSplineSurface(A,a_,b_,m_,n_,3,ky),1e-7).Face())
def sewbar(secs):
    from OCP.BRepBuilderAPI import BRepBuilderAPI_Sewing
    G=[[],[],[],[],[],[]]
    for y,c,u,l,lo,kw,z0 in secs:
        q3=lambda q:[(p[0],y,p[1]) for p in q]; lu,ll=(lo,z0+kw*.93),(lo,z0-kw*.93)
        for k,q in enumerate((c,l,[l[-1],ll],[ll,lu],[lu,u[-1]],u[::-1])): G[k].append(q3(q))
    F=[bsurf(g,1 if len(g[0])==2 else 3) for g in G]; sw=BRepBuilderAPI_Sewing(1e-4)
    def near(f,y): return min(f.Edges(),key=lambda e:abs(e.Center().y-y))
    for y in(YS[0],YS[-1]): F.append(cq.Face.makeFromWires(cq.Wire.assembleEdges([near(f,y) for f in F[:6]])))
    for f in F: sw.Add(f.wrapped)
    sw.Perform(); sh=cq.Shape.cast(sw.SewedShape()); s_=cq.Solid.makeSolid(sh if isinstance(sh,cq.Shell) else sh.Shells()[0]); return cq.Solid(s_.wrapped.Reversed()) if s_.Volume()<0 else s_
bar=sewbar([barsec(y) for y in YS]); say('bar',bar.isValid(),round(bar.Volume()))

pickle.dump(dict(cF=cF,cB=cB),open('surf.pkl','wb'))
cq.exporters.export(cq.Workplane(obj=skin),'skin.step'); cq.exporters.export(cq.Workplane(obj=bar),'bar.step')
for y in(376,400,450,540,640,700,760,795): s_=barsec(y); print(y,'crown',round(max(p[0] for p in s_[1])-ref(y),1),'edge u',round(s_[2][0][0]-ref(y),1),'l',round(s_[3][0][0]-ref(y),1),'keel bottom',round(s_[4]-ref(y),1),'skin',round(Fx(y,s_[6])-ref(y),1),'half',round(s_[2][0][1]-s_[6],1))
