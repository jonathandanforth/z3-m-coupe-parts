"""Back of the dash: ducts, vent collars, cover brackets, ribbed front panel. Layout from BMW's repair manual photos R51 0716 to 0730,
sizes scaled in those photos from the dash width and the gap between the covers (about 1 to 2 cm)."""
import numpy as np
from pods import fp,yb,zb
from brep import *
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakePolygon
from scipy.interpolate import PchipInterpolator
U=lambda v:np.array(v,float)/np.linalg.norm(v)
def se(c,u,v,a,b,e,m=48): th=np.linspace(0,2*np.pi,m+1)[:-1]; k=2/e; return np.array(c,float)+np.outer(a*np.sign(np.cos(th))*np.abs(np.cos(th))**k,u)+np.outer(b*np.sign(np.sin(th))*np.abs(np.sin(th))**k,v)
def pl_(R):   # flat-sided segments
    L=BRepOffsetAPI_ThruSections(True,True,1e-4)
    for r in R: m=BRepBuilderAPI_MakePolygon(); [m.Add(P3(p)) for p in r]; m.Close(); L.AddWire(m.Wire())
    L.Build(); return pos(L.Shape())
def path(ST,n,up=(0,0,1.)):   # ST rows: centre, half width, half height, roundness; axis from the path itself unless given
    C=np.array([s[0] for s in ST],float); t0=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; t=np.linspace(0,t0[-1],n); f=PchipInterpolator(t0,C); P=f(t); T=f(t,1); T/=np.linalg.norm(T,axis=1)[:,None]; q=[PchipInterpolator(t0,[s[i] for s in ST])(t) for i in(1,2,3)]
    o=[]; w=None
    for c,x,a,b,e in zip(P,T,*q): u=np.cross(x,up); u=U(u) if np.linalg.norm(u)>.05 else w; w=u; o.append((c,u,np.cross(u,x),a,b,e,x))
    return o
def shell(S,th=2.):
    n=len(S)-1; return pl_([se(c,u,v,a,b,e) for c,u,v,a,b,e,x in S]),pl_([se(c+x*(1.5 if k==n else -1.5 if k==0 else 0),u,v,a-th,b-th,e) for k,(c,u,v,a,b,e,x) in enumerate(S)])
def flip(s): t=gp_Trsf(); t.SetMirror(gp_Ax2(gp_Pnt(0,0,0),gp_Dir(1,0,0))); return pos(mv(s,t))
def room(S,nm): q=np.vstack([se(c,u,v,a,b,e) for c,u,v,a,b,e,_ in S]); print(nm,'room under the pad, mm',round(float((fp(np.abs(q[:,0]),q[:,1])-4.5-q[:,2]).min()),1))
from geo import C as CAM
M0=np.array([602.,888,753]); M0=CAM+(M0-CAM)*(1+28/abs(CAM[1]-M0[1]))   # the photo fixes the line of sight; 28 mm further along it leaves room for the vent's neck
PORT=(150.,781.)
def side(sx):
    S=path([(M0,36,36,2),(M0-[0,14,0],36,36,2),(M0-[13,38,1],34,33,2),((552,812,752),32,31,2),((470,811,754),31,30,2),((330,811,762),31,30,2),((230,804,772),31,30,2.2),((172,792,777),32,30,2.6)],25); room(S,'side duct')
    o,i=shell(S); x,y=PORT; R=lambda w,z0,z1:mv(rbox(w,w,7,z0,z1),tr(x,y,0)); O=R(84,748,822); I=R(79,740,819.5)
    s=main(cut(fuse(o,[O]),[i,I]))[0]
    rib=[cut(cyl(M0-[0,k,0],(0,-1,0),38.6,2.6),[cyl(M0-[0,k-1,0],(0,-1,0),35,5)]) for k in(5,11)]+[cut(R(88,748,751.5),[R(80,740,760)])]
    s=main(fuse(s,rib))[0]; return s if sx>0 else flip(s)
def tr(x,y,z): t=gp_Trsf(); t.SetTranslation(gp_Vec(float(x),float(y),float(z))); return t
def center():
    S=[(np.array(c,float),np.array([1.,0,0]),np.cross([1.,0,0],U(ax)),a,b,e,U(ax)) for c,ax,a,b,e in(((0,1000,779),(0,-1,0),97,27,3.2),((0,955,781),(0,-1,0),97,28,4),((0,925,784),(0,-1,.05),76,29,4),((0,895,787),(0,-1,.05),55,30,4.5),((0,835,790),(0,-1,0),52,30,4.5),((0,806,789),(0,-1,-.1),62,31,5),((0,780,784),(0,-1,-.45),88,31,5.5),((0,762,773),(0,-.62,-.78),99,30,6),((0,754,759),(0,-.05,-1),100,28.5,7))]
    room(S,'centre duct'); o,i=shell(S); rb=[]
    for y in(972,962,952): a=pl_([se((0,y-d,780.5),(1.,0,0),(0,0,1.),98.6,29.4,4) for d in(0,2.4)]); rb.append(cut(a,[pl_([se((0,y-d,780.5),(1.,0,0),(0,0,1.),95.5,26.2,4) for d in(-1,3.4)])]))
    return main(fuse(main(cut(o,[i]))[0],rb))[0]
def seal():   # felt ring round the centre duct's joint
    f=lambda a,b,y0,y1:pl_([se((0,y,779),(1.,0,0),(0,0,1.),a,b,3.2) for y in(y0,y1)]); return cut(f(109,38,983,977.5),[f(99.5,30.5,985,976)])
def demist(sx,O,n):   # small duct from the pad to the window outlet, ribbed round end; the loose one in the owner's photo
    O=np.array(O,float); a=O-n*17; b=np.array([446.,794,float(fp(446,794))-26])
    S=path([(a,25,15,2.6),(a+[-14,-24,4],25,14,2.8),((506,824,float(fp(506,824))-24),23,13,2.6),(b+[14,9,-1],17,16,2),(b,17,17,2)],15); room(S,'window duct'); o,i=shell(S,1.8); x=S[-1][-1]
    s=main(cut(o,[i]))[0]; s=main(fuse(s,[cut(cyl(b-x*k,-x,19,2.2),[cyl(b-x*(k-1),-x,16,5)]) for k in(2,8,14)]))[0]; return s if sx>0 else flip(s)
def collar(pl,w,sx):   # vent box narrows to a round neck that meets the side duct
    from shapely.geometry import LineString as LS
    c=w.centroid; th=np.linspace(0,2*np.pi,49)[:-1]; s0=np.sign(pl.u[0])
    def ring(p,z): r=[]; e=p.exterior; [r.append(max((np.array(q.coords[0]) for q in [e.intersection(LS([(c.x,c.y),(c.x+300*np.cos(a),c.y+300*np.sin(a))]))]),key=lambda v:0)) for a in th]; r=np.array(r); return pl.o+r@np.array([pl.u,pl.v])+pl.n*z
    m=M0*[sx,1,1]; circ=lambda r,y:np.c_[m[0]+s0*r*np.cos(th),np.full(48,y),m[2]+r*np.sin(th)]
    o=pl_([ring(w.buffer(-.4),-34),ring(w.buffer(-.4),-37),circ(38,M0[1]+12),circ(38,M0[1]+6.5)]); i=pl_([ring(w.buffer(-2.8),-33),ring(w.buffer(-2.8),-37.5),circ(35.6,M0[1]+12.5),circ(35.6,M0[1]+5)]); s=main(cut(o,[i]))[0]; print('collar',sx,round(vol(o)/1e3),round(vol(i)/1e3)); return s
def felt(sx): m=M0*[sx,1,1]; return cut(cyl(m+[0,.3,0],(0,1,0),45,5.8),[cyl(m-[0,2,0],(0,1,0),34,12)])
BR=[(454,853),(246,853),(596,938),(122,985),(-190,872),(-408,851),(-580,932),(-126,1015)]   # car axes, read off R51 0722 and 0727
def brackets():
    o=[]
    for X,Y in BR:
        x,y=X/1.025,(Y-4)/1.0236; x=np.sign(x)*(484 if abs(X)>550 else abs(x)); z=float(fp(abs(x),y))-5; d=22
        s=fuse(box(-14,-15,-d,14,15,-d+2.5),[box(-14,-15,-d,-11.6,15,0),box(11.6,-15,-d,14,15,0),box(-14,12.6,-d,14,15,0),cyl((0,0,-d-2.6),(0,0,1),6.6,2.8),cyl((0,0,-d-4.4),(0,0,1),4.6,2)]); s=cut(s,[cyl((0,0,-d-6),(0,0,1),2.2,12)]); o.append(mv(main(s)[0],tr(x,y,z)))
    return o
def mv_(s):
    from OCP.GProp import GProp_GProps
    from OCP.BRepGProp import BRepGProp
    g=GProp_GProps(); BRepGProp.VolumeProperties_s(s,g); return g.Mass()
def tray(S_,wd,layer,prism):   # ribbed panel under the front edge: raised pads, every second one with a screw hole
    b=np.linspace(-585,585,80); P=lambda x,f:np.c_[x,-(yb(x)-wd(x)+1+f*(wd(x)+24))]
    base=Polygon(np.r_[P(b,0),P(b,1)[::-1]]); pan=[];bos=[];hol=[]
    for x0,x1,sk,h in((-103,103.3,0,0),(116,196,14,1),(208,318,10,0),(330,412,-12,1),(424,476,-8,0),(488,530,-8,1),(542,574,-4,0)):
        for s in((1,) if x0<0 else (1,-1)):
            r=np.linspace(0,1,9); lo=x0+(x1-x0)*r; hi=lo+sk*(1-2*r if h else 1)*.6
            q=Polygon(np.r_[P(s*lo,.12),P(s*hi,.88)[::-1]]).buffer(0).buffer(-3).buffer(3); (bos if h else pan).append(q)
            if h: c=q.centroid; hol.append(Polygon([(c.x+5*np.cos(t),c.y+5*np.sin(t)) for t in np.linspace(0,2*np.pi,28)[:-1]]))
    def one(o,q):   # finer or coarser skin, then a nudged outline, when the boolean comes back empty
        for e in(0,.21,.47):
            for st in(2,1,3,4):
                if (o,st) not in LY: LY[o,st]=layer(S_,*o,st)
                r=main(common(LY[o,st],prism(S_,q.buffer(-e) if e else q,600,1100)))
                if r and abs(mv_(r[0])/q.area)>.5: return r[0]
        raise RuntimeError('tray')
    LY={}
    def L(o0,o1,qs): return [one((o0,o1),q) for q in qs]
    s=fuse(L(-10,-12.6,[base])[0],L(-12,-16,pan)+L(-12,-20,bos)); return main(cut(s,[x for q in hol for x in prism(S_,q,600,1100)]))[0]
if __name__=='__main__':
    for n,f in(('side',lambda:side(1)),('center',center),('seal',seal),('felt',lambda:felt(1)),('demist',lambda:demist(1,(561,892,805),U((0,.5,.8))))): s=f(); print(n,len(solids(s)),round(vol(s)/1e3,1),BRepCheck_Analyzer(s).IsValid())
    print([BRepCheck_Analyzer(x).IsValid() for x in brackets()])
