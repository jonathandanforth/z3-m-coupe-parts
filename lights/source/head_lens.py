"""Left headlight: clear outer lens with its molded optics (mesh) and the same lens without optics (solid)."""
from lib import *
from hl_dims import *
def flutes(x,p,h,x0=0): u=((x-x0)/p)%1.; return h*(1-(2*u-1)**2)          # convex vertical ribs
def zone(c,r,S0,parts):   # each beam window: zones of ribs of different pitch
    o=[]
    for q,p,h,x0 in parts:
        q=q.intersection(S0)
        for g in geoms(q):
            a,b,cc,d=g.bounds; n=7; X=np.unique(np.round(np.concatenate([np.arange(np.floor((a-x0)/p)*p+x0,cc+p,p/n)]),4)); Z=np.linspace(b-.5,d+.5,max(3,int((d-b)/5)+2)); o.append(slabg(HL,g,2.6,lambda x,z:3.+flutes(x,p,h,x0),X,Z))
    return o
body=slab(HL,L0,0.,3.,3.,3.)
ringp=L0.difference(sq(L0,2.6)); a,b,c,d=L0.bounds
def ywall(p,dy0,dy1,dx=2.,dz=2.):
    a,b,c,d=p.bounds; x,z=np.meshgrid(np.linspace(a-1,c+1,int((c-a)/dx)+2),np.linspace(b-1,d+1,int((d-b)/dz)+2),indexing='ij'); return grid((HL.P(x,z,1.),HL.P(x,z,0.,dy1(x,z) if callable(dy1) else dy1)))^prism(p,-900,-250)
wall=ywall(ringp,0,rim)
# fine teeth along the top edge of the lens, seen as a dark serrated strip above the lamp
top=np.array([q for q in np.asarray(L0.exterior.coords)[:-1]]); tl=LineString(L0.exterior.coords); teeth=[]
s=np.arange(0,tl.length,1.6)
for t in s:
    p0=np.array(tl.interpolate(t).coords[0]); p1=np.array(tl.interpolate(t+.05).coords[0]); 
    if p0[1]<TOPLINE(p0[0]) : continue
    u=(p1-p0)/np.linalg.norm(p1-p0); nrm=np.array([u[1],-u[0]]); nrm=nrm if L0.contains(Point(*(p0-nrm*.5))) else -nrm
    teeth.append(Polygon([p0-u*.62-nrm*.3,p0+u*.62-nrm*.3,p0+nrm*.55]))
tp=unary_union(teeth); tw=ywall(tp,0,LENS_DEPTH-2)^m3.Manifold.compose([]) if 0 else None
TT=[]
for g in teeth:
    a_,b_,c_,d_=g.bounds; y=float(HL.y((a_+c_)/2,(b_+d_)/2)); TT.append(prism(g,y+2.2,y+LENS_DEPTH-2))
teethm=m3.Manifold.compose(TT) if 0 else add(*TT)
hz=zone(None,None,WH,[(WH.intersection(sbox(300,596,460,620)),6.4,.95,HC[0]),(WH.intersection(sbox(300,556,460,596)).difference(LH),9.6,.55,HC[0]),(LH,3.2,.8,HC[0]),(WH.intersection(sbox(300,500,460,556)),5.,.85,HC[0])])
lz=zone(None,None,WL,[(WL.intersection(FL_(sbox(400,592,620,620))),4.6,.85,LC[0]),(WL.intersection(FL_(sbox(400,500,500,592))),3.6,.85,LC[0]),(WL.intersection(FL_(sbox(500,548,600,592))).difference(FL_(LL)),8.4,.5,LC[0]),(FL_(LL),3.4,.8,LC[0]),(WL.intersection(FL_(sbox(500,500,600,548))),5.4,.6,LC[0])])
# turn signal end: nine bands, each a tilted step crossed by fine ribs
P_=1.9; B_=9.9; Z0=WT.bounds[1]
def turn(x,z): u=((z-Z0)/B_)%1.; v=((x-600)/P_)%1.; return 3.+1.7*np.where(u<.86,.18+.82*u/.86,1-(u-.86)/.14*.82)+.42*(1-(2*v-1)**2)
a,b,c,d=WT.bounds; X=np.arange(a-1,c+1.01,P_/5); zb=np.concatenate([Z0+B_*(k+np.array([0,.3,.6,.86])) for k in range(-1,11)]); zb=zb[(zb>b-3)&(zb<d+B_)]
tz=slabg(HL,WT,2.6,turn,X,zb)
fs=sbox(FS[0],FS[2],FS[1],FS[3]).buffer(1.).intersection(IN); tz=tz+slabg(HL,fs,2.6,lambda x,z:3.+flutes(x,1.5,.4),np.arange(FS[0]-3,FS[1]+3,.3),np.linspace(FS[2]-2,FS[3]+2,3))
frame=[slab(HL,q.buffer(1.1,quad_segs=10).difference(q).intersection(sq(L0,2.)),2.8,4.6,2.,2.) for q in (WH,WL,WT)]   # raised bead round each optic
lens=add(body,wall,teethm,*hz,*lz,tz,*frame); m=T(lens.simplify(.012)); parts=m.split(only_watertight=False); print('pieces',len(parts))
smooth=csheet(HL,L0,0.,3.,n=(30,9)).fuse(csheet(HL,ringp,1.,0.,0.,rim,n=(90,14)))
save('headlight_lens'+('_right' if RIGHT else ''),smooth,max(parts,key=lambda q:q.volume))
