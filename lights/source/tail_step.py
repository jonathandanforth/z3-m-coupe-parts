"""Left tail light: red lens and the two clear windows set into it, with the molded optics on the inner side."""
from tl_dims import *
sm_=lambda *L: add(*L).simplify(.006)
def roundrim(r,n=8):   # one clean rounded edge round the lamp's outline
    P,N,_=loop(L0,.6); a=np.linspace(0,math.pi/2,n); sec=[(-1.5,r+6.),*[(r*(1-math.cos(t))+.03,r*(1-math.sin(t))+.012) for t in a],(r+.6,-.05),(r+.6,-2.5),(-1.5,-2.5)]; v=[]
    for d,y in sec: q=inset(L0,P,N,d); v.append(np.c_[q[:,0],TL.y(q[:,0],q[:,1])-y,q[:,1]])
    m,k=len(P),len(sec); i=np.arange(m); j=(i+1)%m; f=[]
    for a_ in range(k): b_=(a_+1)%k; f+=[np.c_[a_*m+i,a_*m+j,b_*m+j],np.c_[a_*m+i,b_*m+j,b_*m+i]]
    t=trimesh.Trimesh(np.concatenate(v),np.concatenate(f),process=False)
    if t.volume<0: t.invert()
    return M(t)
which=sys.argv[1:]
def want(n): return not which or n in which
par=lambda x,p,x0=0: 1-(2*(((x-x0)/p)%1.)-1)**2
tri=lambda x,p,x0=0: 1-np.abs(2*(((x-x0)/p)%1.)-1)
def gx(p,q,n,x0=0,ax=0): a,b=(p.bounds[0],p.bounds[2]) if ax==0 else (p.bounds[1],p.bounds[3]); return np.arange(np.floor((a-1-x0)/q)*q+x0,b+1+q,q/n)
def piece(p,h,X,Z,d0=2.6,base=3.): return add(*[slabg(TL,g,d0,lambda x,z:base+h(x,z),X,Z) for g in geoms(p)])
def ywall(p,dy1,dx=2.,dz=2.):
    a,b,c,d=p.bounds; x,z=np.meshgrid(np.linspace(a-1,c+1,int((c-a)/dx)+2),np.linspace(b-1,d+1,int((d-b)/dz)+2),indexing='ij'); return grid((TL.P(x,z,1.),TL.P(x,z,0.,dy1)))^prism(p,2700,3300)
SL=unary_union([q.buffer(.05) for q in STR]); red=L0.difference(TW.buffer(.05)).difference(SL); ringp=L0.difference(sq(L0,2.4))
def stp(n,f): print(n,f.isValid(),len(f.Solids()),round(f.Volume()/1000,2),flush=True); cq.exporters.export(cq.Workplane(obj=f),f'{OUTDIR}/{n}.step')
if want('taillight_lens_red'):
    P=[slab(TL,red,0.,3.,2.5,2.5),ywall(ringp,RIM),slab(TL,BARS.difference(SB.buffer(.3)).difference(TW.buffer(1.8)),2.6,4.9,2.5,2.5)]
    P.append(piece(BR,lambda x,z:1.75*par(z,6.7,581.5),np.linspace(504,601,26),gx(BR,6.7,14,581.5,1)))
    P.append(piece(TA,lambda x,z:1.1*par(z,3.3,580)+.7*par(x,2.3,597),gx(TA,2.3,8,597),gx(TA,3.3,10,580,1)))
    P.append(piece(LI,lambda x,z:1.05*par(z,3.4,582)+.75*np.where(abs(x-453)<25,par(x,4.4,428),par(x,2.2,428)),gx(LI,2.2,8,428),gx(LI,3.4,10,582,1)))
    q=2.6; c=[np.array([math.cos(a),math.sin(a)]) for a in (0,2*math.pi/3,4*math.pi/3)]
    hx=lambda q,h:(lambda x,z:h*np.min([tri(k[0]*x+k[1]*z,q) for k in c],axis=0)); P+=[piece(g,hx(2.6,1.85),np.arange(g.bounds[0]-1,g.bounds[2]+1,.3),np.arange(g.bounds[1]-1,g.bounds[3]+1,.3)) for g in RX]   # corner cubes
    P.append(piece(HX,hx(3.4,1.6),np.arange(666,728,.36),np.arange(574,682,.36)))
    m=T((add(*P)-roundrim(1.6)-slab(TL,GR,-1.,.55,1.6,1.6)).simplify(.004)).split(only_watertight=False);  print([round(p.volume) for p in m if p.volume>1]); z=lambda g:g.simplify(.06); sm=csheet(TL,z(red),0.,3.,n=(40,18)); w=csheet(TL,z(ringp),1.,0.,0.,RIM,n=(40,18)); w=w if w.Volume()>0 else cq.Solid(w.wrapped.Reversed()); f=sm.fuse(w); stp('taillight_lens_red',f)
if want('taillight_lens_clear_turn'):
    k=piece(TW,lambda x,z:1.25*par(z,4.4,690)+.7*par(x,2.2,505),gx(TW,2.2,8,505),gx(TW,4.4,12,690,1),0.); lip=slab(TL,TW.buffer(1.6),3.06,4.2,2.5,2.5)
    m=T(sm_(k,lip)).split(only_watertight=False); z=lambda g:g.simplify(.06); stp('taillight_lens_clear_turn',csheet(TL,z(TW),0.,3.1,n=(20,8)).fuse(csheet(TL,z(TW.buffer(1.6)),3.06,4.2,n=(20,8))))
if want('taillight_lens_clear_reverse'):
    k=[slab(TL,g,0.,3.3,2.,1.8) for g in STR]; b=slab(TL,SB,3.06,4.2,2.,2.); fl=[piece(g,lambda x,z:.8*par(x,1.6,494.5),gx(g,1.6,8,494.5),np.linspace(g.bounds[1]-1,g.bounds[3]+1,3),4.,4.2) for g in STR]
    m=T(sm_(b,*k,*fl)).split(only_watertight=False); z=lambda g:g.simplify(.06); stp('taillight_lens_clear_reverse',csheet(TL,z(SB),3.06,4.2,n=(16,6)).fuse(*[csheet(TL,z(g),0.,3.3,n=(16,4)) for g in STR]))
