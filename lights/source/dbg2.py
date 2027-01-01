"""Left headlight: housing with brackets, caps, adjusters, clips, turn signal bulb and holder, plugs and cables."""
from lib import *
from hl_dims import *
which=sys.argv[1:]
def want(n): return not which or n in which
Yb=lambda f:(lambda x,z:f(x)-HL.y(x,z))
YHI=lambda x:np.interp(x,[280,300,330,352,720],[-636,-622,-585,-556,-556])   # back wall round the high beam
YLO=lambda x:np.full(np.shape(x),-446.)                                     # back wall round the low beam
YTU=lambda x:HL.y(x,np.full(np.shape(x),568.))+64                                 # back wall behind the turn signal
P0=sq(L0,3.2).simplify(.05); t=2.2
ZH=P0.intersection(sbox(0,0,436,900)); ZL=rnd(P0.intersection(unary_union([sbox(436,0,596,900),Point(515,573).buffer(83,48)])),1.)
def tub(z,f,g=0.,front=15.5): 
    p=z if g==0 else sq(P0,g).intersection(z.buffer(-g,quad_segs=8)); p=p.simplify(.05)
    return csheet(HL,p,0.,0.,front,(lambda x,zz:Yb(f)(x,zz)-g*1.),n=(64,9))
def ring(c,yw,steps): return [rev([(r0,-t-1),(r1,-t-1),(r1,h),(r0,h)],(c[0],yw,c[1])) for r0,r1,h in steps]
def box(x0,x1,y0,y1,z0,z1,r=0.):
    b=cq.Workplane(obj=bx(x0,x1,y0,y1,z0,z1)); return (b.edges('|Y').fillet(r) if r else b).val()
if want('headlight_housing'):
    front=lambda x,z:rim(x,z)*0+15.5
    A=csheet(HL,P0,0.,0.,15.5,Yb(YTU),n=(64,9)).fuse(tub(ZH,YHI),tub(ZL,YLO))
    zh=ZH.union(sbox(420,500,437,620)).intersection(P0)   # the rooms inside run into each other
    B=[csheet(HL,sq(P0,t).simplify(.05),0.,0.,-20.,(lambda x,z:Yb(YTU)(x,z)-t),n=(64,9)),csheet(HL,sq(ZH,t).simplify(.05),0.,0.,-20.,(lambda x,z:Yb(YHI)(x,z)-t),n=(64,9)),csheet(HL,sq(ZL,t).simplify(.05),0.,0.,-20.,(lambda x,z:Yb(YLO)(x,z)-t),n=(64,9))]
    for n,q in (('A',csheet(HL,P0,0.,0.,15.5,Yb(YTU),n=(64,9))),('ZH',tub(ZH,YHI)),('ZL',tub(ZL,YLO)),('Af',A),*[(f'B{i}',b) for i,b in enumerate(B)]):
        b=q.BoundingBox(); print(n,round(q.Volume()/1e3,1),q.isValid(),len(q.Solids()),[round(v) for v in (b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax)])
