"""4.6.4: inner fender with strut tower in one sheet. Tower and inner slope: the formulas of 4.x at their places of 4.6. Front end, slope to the
wheel arch, seat of the front panel and front wall: measured in two photos of cars with the fender off (cameras: gray 5 near points within 1 to 8 mm,
silver 7 points within 1 to 12 mm, median 4). Every hole is a true cylinder square to the sheet."""
import sys,os,json,numpy as np,trimesh,manifold3d as M
sys.path[:0]=['project/w/cad3/sheets','work','project/w/s4']
from sdfkit import man,unman,decimate,step
from scipy.ndimage import gaussian_filter as GF,gaussian_filter1d as G1
from scipy.interpolate import RectBivariateSpline as RB
sm=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))
def smin(a,b,r):h=np.clip(.5+.5*(b-a)/r,0,1);return b*(1-h)+a*h-r*h*(1-h)*.5
ip=np.interp;H=1.25;TH=3.
ARCH=(7.78,228.24,481.53)
xs=np.arange(346,726,H);ys=np.arange(-402,165,H);X,Y=np.meshgrid(xs,ys)
arch=lambda y:ARCH[1]+np.sqrt(np.maximum(ARCH[2]**2-(y-ARCH[0])**2,1))
_ye=np.arange(-440,200.);_xe=G1(ip(_ye,[-370,-318,-268,-220,-172,-124,-76,-28,20,163],[717,716.5,713.5,712,712.6,714.3,716.6,718.9,720.2,721]),22)
XE=lambda y:ip(y,_ye,_xe)
XC=lambda y:XE(y)-8.2
PAD=lambda y:667.2+.435*(y+244)                                                        # seat of the front panel: level across, falling forward
PO=[(662,-223),(671.5,-234),(676.5,-249),(674,-272),(667,-293),(658,-318)];PI=[(612,-318),(616,-290),(622,-266),(632,-249),(642,-237),(652,-226)]
YF=-316.;ZW=lambda y:PAD(YF)-3.-1.7*(YF-y)                                              # front wall, falling forward along the wheel arch
KN=dict(L=(657.5,-189.5),R=(669.,-204.))
def rnd(P,r):
    c=M.CrossSection([P if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(P,P[1:]+P[:1]))>0 else P[::-1]]);c=c.offset(-r,M.JoinType.Round,2,64).offset(2*r,M.JoinType.Round,2,64).offset(-r,M.JoinType.Round,2,64);return max(c.to_polygons(),key=len)
def sd(poly):
    from matplotlib.path import Path
    p=np.array(poly,float);q=np.roll(p,-1,0);D=np.full(X.shape,1e9)
    for a,b in zip(p,q):d=b-a;t=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1])/(d@d),0,1);D=np.minimum(D,np.hypot(X-a[0]-t*d[0],Y-a[1]-t*d[1]))
    return np.where(Path(p).contains_points(np.c_[X.ravel(),Y.ravel()]).reshape(X.shape),D,-D)
def top(side):
    o=np.load(f'project/w/s4/old_{side}.npz');f=RB(o['ys'],o['xs'],np.nan_to_num(o['T']),kx=3,ky=3,s=0);T0=f(ys,xs)
    yy=ys;xc=XC(yy);t_c=f.ev(yy,np.full(len(yy),703.))                                 # old sheet beside its edge
    zf=ip(yy,[-402,-370,-320,-290,-256,-228,-199,-160,-130],[560,588,618,635.,654.,671,682.5,691.5,700]);k=sm((yy+165)/45);zf=G1(zf*(1-k)+(t_c-1.2)*k,5/H)
    ZF=zf[:,None]*np.ones(len(xs));XC_=xc[:,None]
    # behind the seat: the old flange, brought to the measured fold line
    T1=T0+(ZF-np.array([f.ev(a,b) for a,b in zip(yy,xc)])[:,None])*sm((X-655)/(XC_-655))
    # front: seat, and a level slope from it to the fold; the inner slope stays
    zb=G1(ip(yy,[-402,-244,-199,-160,-130],[PAD(-402)-3.2,PAD(-244)-3.2,679.3,691.,700]),7/H)[:,None]
    po=ip(-Y,[-c[1] for c in PO],[c[0] for c in PO]);u=np.clip((X-po)/(XC_-po),0,1.6);S=zb+(ZF-zb)*u;S=S+3.2*sm(sd(rnd(PO+PI,7.))/3.4+.5)
    S=S+1.*(1-sm((np.hypot(X-KN[side][0],Y-KN[side][1])-14)/4))
    kf=sm((-162-Y)/48);FI=RB(o['ys'],o['xs'],o['F'],s=0)(ys,xs);F=smin(FI,S,9.);T=T1*(1-kf)+F*kf
    # front wall: outer part falls forward along the wheel arch, inner part stands almost upright behind the low beam
    T=smin(T,PAD(-314)-3.2-1.7*(YF-Y)+1e3*(1-sm((X-620)/6)),9.)
    for bx,b0,b1 in((693.,-322.,-357.),(672.,-337.,-357.)):                              # two beads down the wall
        e=np.hypot(X-bx,np.maximum(np.maximum(Y-b0,b1-Y),0));T=T+4.2*sm(1-e/5.5)
    # roll down to the wheel arch
    sl=np.maximum((zf-arch(yy))/(XE(yy)-xc),1.5)[:,None];T=smin(T,ZF+1.5-(X-XC_)*sl,7.+6*sm((-300-Y)/20))
    return GF(T,1.3/H,mode='nearest'),T0
def under(T,t=TH,h=.625):
    b=np.arange(ys[0],ys[-1]+h/2,h);a=np.arange(xs[0],xs[-1]+h/2,h);Z=RB(ys,xs,T,s=0)(b,a);k=int(t/h);Q=np.pad(Z,k,mode='edge');O=np.full(Z.shape,1e9)
    for i in range(-k,k+1):
        for j in range(-k,k+1):
            r=(i*i+j*j)*h*h
            if r<=t*t:O=np.minimum(O,Q[k+i:k+i+Z.shape[0],k+j:k+j+Z.shape[1]]-np.sqrt(t*t-r))
    O=GF(O,1.2);q=int(round(H/h));return O[::q,::q][:len(ys),:len(xs)]
def slab(T,U):
    m,n=T.shape;V=np.vstack([np.c_[X.ravel(),Y.ravel(),T.ravel()],np.c_[X.ravel(),Y.ravel(),U.ravel()]]);N=m*n;I=np.arange(N).reshape(m,n)
    a,b,c,d=I[:-1,:-1].ravel(),I[:-1,1:].ravel(),I[1:,1:].ravel(),I[1:,:-1].ravel();z=T.ravel();alt=abs(z[a]-z[c])<=abs(z[b]-z[d])     # shorter diagonal
    F=np.vstack([np.c_[a,b,c][alt],np.c_[a,c,d][alt],np.c_[a,b,d][~alt],np.c_[b,c,d][~alt]]);G=np.vstack([F,F[:,::-1]+N]);e=np.r_[I[0,:],I[1:,-1],I[-1,-2::-1],I[-2:0:-1,0]];f=np.roll(e,-1)
    G=np.vstack([G,np.c_[e,e+N,f],np.c_[f,e+N,f+N]]);t=trimesh.Trimesh(V,G,process=False)
    if t.volume<0:t.invert()
    return t
def cyl(p,n,r,l=14.,seg=64):
    """cylinder about p along n"""
    n=np.array(n,float)/np.linalg.norm(n);a=np.cross(n,[1,0,0] if abs(n[0])<.9 else [0,1,0]);a/=np.linalg.norm(a);b=np.cross(n,a);c=M.Manifold.cylinder(2*l,r,r,seg,True)
    return c.transform(np.c_[a,b,n,np.array(p,float)])
class Sheet:
    def __init__(s,side):
        s.side=side;s.s=1 if side=='L' else -1;s.T,s.T0=top(side);s.U=under(s.T);s.f=RB(ys,xs,s.T,s=0)
    def at(s,x,y):return float(s.f.ev(y,x))
    def n(s,x,y,d=2.5):
        gx=(s.at(x+d,y)-s.at(x-d,y))/2/d;gy=(s.at(x,y+d)-s.at(x,y-d))/2/d;v=np.array([-gx,-gy,1.]);return v/np.linalg.norm(v)
    def hole(s,x,y,r,l=12.,seg=64,n=None):return cyl((x,y,s.at(x,y)),s.n(x,y) if n is None else n,r,l,seg)
def outline(side):
    q=np.load(f'project/w/s4/old_{side}.npz')['q'];o=M.CrossSection([q if (lambda p:np.sum(p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]))(q)>0 else q[::-1]])
    add=M.CrossSection([[(594,-300),(594,-316.5),(630,-316.5),(631,-371),(724,-371),(724,159.6),(690,159.6),(640,-200)]])
    c=o+add;return c.offset(-4,M.JoinType.Round,2,48).offset(4,M.JoinType.Round,2,48)
def inner(S,y=-316.5,t=2.6):
    """upright sheet behind the low beam, from the inner slope to the outer part of the front wall"""
    x=np.linspace(593.5,631.5,39);z=S.f.ev(np.full(39,y+1.5),x)-1.2;P=[(x[0],557.),(x[-1],557.)]+[(a,b) for a,b in zip(x[::-1],z[::-1])]
    c=M.CrossSection([P]).extrude(t).rotate((90,0,0)).translate((0,y+t,0));n=M.CrossSection([[(588,584),(615,584),(615,612),(588,612)]]).offset(-4,M.JoinType.Round,2,48).offset(4,M.JoinType.Round,2,48).extrude(40).rotate((90,0,0)).translate((0,y+20,0));
    q=M.CrossSection([[(y,557.),(y+t,557.),(y+t,S.at(632.5,y+t)-1.3),(y,S.at(632.5,y)-1.3),(-359.,557.)][::-1]]).extrude(2.6).transform(np.array([[0,0,1,631.2],[1,0,0,0],[0,1,0,0]],float))
    if q.volume()<1:q=M.CrossSection([[(y,557.),(y+t,557.),(y+t,S.at(632.5,y+t)-1.3),(y,S.at(632.5,y)-1.3),(-359.,557.)]]).extrude(2.6).transform(np.array([[0,0,1,631.2],[1,0,0,0],[0,1,0,0]],float))
    return c-n+q
TAN=.435;CO=1/np.hypot(1,TAN);SI=TAN*CO
PF=lambda x,y:np.array([[1,0,0,x],[0,CO,-SI,y],[0,SI,CO,float(PAD(y))]])                  # frame of the seat: x, up the seat, square to it
BOLT=[(660.5,-244.5),(658.,-310.)]
STUD={}
def studs():
    for i in(1,2,3):
        t=trimesh.load(f'project/w/d3/stl/strut-nut-{i}.stl');v=t.vertices;c=(v.min(0)+v.max(0))/2;w,a=np.linalg.eigh(t.moment_inertia)
        # axis: the eigenvector whose two other moments are alike
        k=int(np.argmin([abs(w[(j+1)%3]-w[(j+2)%3]) for j in range(3)]));n=a[:,k]*np.sign(a[2,k]);STUD[i]=(t.center_mass,n)
studs()
ex=M.JoinType.Round
def holes(S):
    """list of round cutters: name, x, y, radius"""
    L=S.side=='L';o=[]
    o.append(('strut opening',cyl((489.3,58.8,780),(0,0,1),43.,40,180)))
    for i,(c,n) in STUD.items():o.append((f'strut stud {i}',cyl(c,n,5.6,26)))
    for x,y,r,n in [(546.5,26.6,2.8,'tower small hole 1'),(492.5,109.5,2.8,'tower small hole 2')]:o.append((n,S.hole(x,y,r)))
    kx,ky=KN[S.side];o.append(('stem of the rubber stop',S.hole(kx,ky,4.2)))
    for x,y,r,n in [(657.,-161.,2.6,'hole A behind the stop, both photos'),(664.,-88.,2.6,'hole B, both photos')]:o.append((n,S.hole(x,y,r)))
    for x,y in BOLT:o.append(('bolt of the front panel',M.Manifold.cylinder(30,4.5,4.5,64,True).transform(PF(x,y))))
    o.append(('opening for the clip nut',M.CrossSection.square((14.5,9.5),True).offset(-1.5,ex,2,32).offset(1.5,ex,2,32).extrude(24,center=True) if 0 else M.CrossSection.square((14.5,9.5),True).offset(-1.5,ex,2,32).offset(1.5,ex,2,32).extrude(24).translate((0,0,-12)).transform(PF(660.5,-264.))))
    o.append(('notch for the front clip nut',M.CrossSection.square((14.5,8.),True).offset(-1.5,ex,2,32).offset(1.5,ex,2,32).extrude(16).translate((0,0,-9)).transform(PF(658.,-323.))))
    if L:o+=[(n,S.hole(x,y,r)) for x,y,r,n in [(689.5,11.6,6.2,'round hole of the flange'),(669.8,-14.2,2.8,'small hole'),(668.8,107.2,2.8,'small hole'),(374.,-163.,17.5,'hole under the rubber of the airbox')]]
    else:o+=[(n,S.hole(x,y,r)) for x,y,r,n in [(447.,-160.5,21.,'grommet of the harness'),(500.,-130.,10.5,'rubber plug'),(583.5,-87.,3.4,'ground stud'),(630.,-207.,4.7,'button of the washer tank')]]
    return o
def welds(S):
    o=[];y=-352.;
    while y<156:
        x=float(XE(y))-3.;z=S.at(x,y)
        if np.hypot(y-ARCH[0],z-ARCH[1])>ARCH[2]+2.5:
            n=S.n(x,y,.8);o.append(M.Manifold.sphere(7.5,40).translate(tuple(np.array([x,y,z])+n*(7.5-.75))))
        y+=28*np.sqrt(max(1-((y-ARCH[0])/ARCH[2])**2,.3))
    return o
def build(side,say=True):
    S=Sheet(side);k=man(slab(S.T,S.U));p=outline(side).extrude(900);a=M.Manifold.cylinder(900,ARCH[2],ARCH[2],720,True).rotate((0,90,0)).translate((1105,ARCH[0],ARCH[1]))
    k=(k^p)-a-M.Manifold.cube((140,60,200)).translate((600,-380,331));k=k+inner(S);H_=holes(S);W=welds(S)
    for n,c in H_:
        v=(k^c).volume()
        if v<5:print('   hole misses the sheet:',n,round(v,1))
    if side=='L':k=k-M.CrossSection([[(560,-400),(651,-400),(651,-337),(560,-337)]]).offset(-4,M.JoinType.Round,2,48).offset(4,M.JoinType.Round,2,48).extrude(63).translate((0,0,530))   # room for the left headlight
    k=k-M.Manifold.batch_boolean([c for _,c in H_],M.OpType.Add)-M.Manifold.batch_boolean(W,M.OpType.Add)
    d=sorted(k.decompose(),key=lambda q:-q.volume());k=d[0]
    if say:print(side,k.status(),k.num_tri(),'bodies',len(d),'genus',k.genus(),round(k.volume()/1e3,1),np.round(k.bounding_box(),1),'welds',len(W),'holes',len(H_))
    return S,k
if __name__=='__main__':
    for side in sys.argv[1] if len(sys.argv)>1 else 'LR':
        S,k=build(side);np.savez(f'project/w/s4/T_{side}.npz',T=S.T,U=S.U,xs=xs,ys=ys);unman(k).export(f'work/raw_{side}.stl')
