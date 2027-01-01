"""Every plug on the center console with about 10 cm of wire, draft 13.
Pins, wire colors and wire sizes: BMW's Z3 wiring manual of 1999 (M roadster pages; the coupe shares them), checked against the owner's photos IMG_0991, 0996, 0998, 1001 to 1006 and 1009. The voltmeter is not in that manual: its two wires are read off the photos.
Outside sizes of the plugs: read off the same photos beside parts of known size (1 to 2 mm); their insides are estimated. Plug frame: +z out of the part toward the cabin, the wires leave toward -z."""
import sys,math,csv,numpy as np
from ccad import *
from switch13 import rr,bb,cy,at,LL,LT,U5,K as SWK,CAR
from gauges13 import TC,GF_,CB
from trim13 import sw
from surfmesh import fmesh
from scipy.optimize import linear_sum_assignment as lsa
from shapely.geometry import Point,MultiPoint
COL={'BR':'#6b4226','SW':'#161616','RT':'#c8161d','GE':'#e8c21a','GN':'#1f8a4c','BL':'#2357b8','VI':'#6d3f97','WS':'#f2f1ec','GR':'#8b8d90'}
NAME={'BR':'brown','SW':'black','RT':'red','GE':'yellow','GN':'green','BL':'blue','VI':'violet','WS':'white','GR':'grey'}
OD={.35:1.4,.5:1.6,.75:1.9,1.:2.1,1.5:2.4,2.5:3.0}; COP={.35:.8,.5:1.0,.75:1.2,1.:1.35,1.5:1.7,2.5:2.2}        # thin-wall car wire: outside and copper diameter for each size in mm2
NEED=None if len(sys.argv)<3 else {t[11:] for t in sys.argv[2:] if t.startswith('plug_wires_')}        # only the colors asked for
WIRES={}; COPPER=[]; TAPE=[]; PLUG={}; ROWS=[]
def V3(a): return np.array([a.X,a.Y,a.Z])
def pt(L,p): return V3((L*Pos(*p)).position)
def frame(o,z):       # right-handed frame with z along the given direction
    z=np.array(z,float)/np.linalg.norm(z); h=np.array([0,0,1.]) if abs(z[2])<.9 else np.array([1.,0,0]); x=np.cross(h,z); x/=np.linalg.norm(x); return Plane(origin=Vector(*map(float,o)),x_dir=Vector(*map(float,x)),z_dir=Vector(*map(float,z)))
def sector(r0,r1,a0,a1):   # ring piece, closed by two arcs and two lines
    P=lambda r,a:Vector(r*math.cos(math.radians(a)),r*math.sin(math.radians(a)),0); m=(a0+a1)/2
    return Wire([Edge.make_three_point_arc(P(r1,a0),P(r1,m),P(r1,a1)),Edge.make_line(P(r1,a1),P(r0,a1)),Edge.make_three_point_arc(P(r0,a1),P(r0,m),P(r0,a0)),Edge.make_line(P(r0,a0),P(r1,a0))])
def sweepf(f,path): return Solid.sweep(f,path) if isinstance(f,Face) else None
def wire(S,ds,E,de,code,mm2,k=.45,k2=.45):
    """One wire from S (direction ds) to E (direction de): copper core, colored sleeve, and the tracer stripes as their own solids."""
    S,E=np.array(S,float),np.array(E,float); ds,de=[np.array(d,float)/np.linalg.norm(d) for d in(ds,de)]; E1=E-de*17.; l=np.linalg.norm(E1-S)          # the last 17 mm run straight, inside the tape
    c=Edge.make_bezier(*[Vector(*map(float,p)) for p in(S,S+ds*l*k,E1-de*l*k2,E1)]); tail=Edge.make_line(Vector(*map(float,E1)),Vector(*map(float,E)))
    if NEED is not None and 'copper' not in NEED and not NEED&{NAME[t] for t in code.split('/')}: return c.length+17
    path=Wire([c,tail]); pl=frame(S,ds); r=OD[mm2]/2; rc=COP[mm2]/2; C=code.split('/'); n=len(C)-1; st=[(-45,45)][:n]; loc=pl.location
    ring=Face(Wire.make_circle(r),[Wire.make_circle(rc)])
    if n: 
        d=.18; cut=[Face(sector(r-d,r,*a)) for a in st]; body=ring
        for q in cut: body=body-Face(sector(r-d,r+.3,*[a for a in st[cut.index(q)]]))
        body=body if isinstance(body,Face) else body.faces()[0]
    else: cut=[]; body=ring
    base=Solid.sweep(loc*body,path); T=[Solid.sweep(loc*q,path) for q in cut]
    if n==2:                # third color: short bands every 24 mm, as on the lighter's red, black and white wire (IMG_0998)
        L=c.length; u=12.
        while u<L-6:
            e=c.trim(u/L,(u+4.5)/L); q=frame(V3(e@0),V3(e%0)); b=Solid.sweep(q.location*Face(Wire.make_circle(r+.005),[Wire.make_circle(r-d)]),Wire([e])); b=one(b-T[0]); base=one(base-b); WIRES.setdefault(C[2],[]).append(b); u+=24.
    WIRES.setdefault(C[0],[]).append(base); NEED is not None and 'copper' not in NEED or COPPER.append(Solid.sweep(loc*Face(Wire.make_circle(rc)),path))
    if n: WIRES.setdefault(C[1],[]).append(T[0])
    return c.length+17
def hexpack(n,p):
    Q=sorted([(x*p+(y%2)*p/2,y*p*math.sqrt(3)/2) for x in range(-4,5) for y in range(-4,5)],key=lambda q:math.hypot(q[0]-.01,q[1]-.02)); Q=np.array(Q[:n]); return Q-Q.mean(0)
_t=np.linspace(0,1,45)[:,None]; _B=np.hstack([(1-_t)**3,3*(1-_t)**2*_t,3*(1-_t)*_t**2,_t**3])
def pack(S,ds,end,de,X,Y,H,r,k):      # which wire goes to which place of the bundle, and how the bundle is turned, so that no two wires run through each other
    n=len(S); Ka,Kb=np.full(n,k),np.full(n,k); ds=np.array(ds,float)/np.linalg.norm(ds); d=np.array(de,float)/np.linalg.norm(de); S=np.array(S); r=np.array(r); best=None; rng=np.random.default_rng(1)
    def curves(E): E1=E-d*17.; l=np.linalg.norm(E1-S,axis=1)[:,None]; C=np.stack([S,S+ds*l*Ka[:,None],E1-d*l*Kb[:,None],E1],1); return np.einsum('tk,nkj->ntj',_B,C)
    I,J=np.triu_indices(n,1)
    def gap(E):
        if n<2: return 9.
        q=curves(E); m=9.
        for i,j in zip(I,J): m=min(m,float(np.sqrt(((q[i][:,None]-q[j][None])**2).sum(-1)).min())-r[i]-r[j])
        return m
    c=S.mean(0); sp=np.array([[(s-c)@X,(s-c)@Y] for s in S]); sp=sp/(np.abs(sp).max()+1e-6)*np.abs(H).max()
    for a in np.arange(0,360,15 if n<7 else 20):
        R=np.array([[math.cos(math.radians(a)),-math.sin(math.radians(a))],[math.sin(math.radians(a)),math.cos(math.radians(a))]]); h=H@R; i,o=lsa(((sp[:,None]-h[None])**2).sum(-1)); o=list(o); f=lambda o:end+h[o,0][:,None]*X+h[o,1][:,None]*Y; g=gap(f(o))
        for _ in range(3):
            if g>=.04: break
            moved=False
            for i_,j_ in zip(I,J):
                q=o[:]; q[i_],q[j_]=q[j_],q[i_]; v=gap(f(q))
                if v>g+1e-4: o,g,moved=q,v,True
            if not moved: break
        if best is None or g>best[0]+1e-3: best=(g,o,h)
        if best[0]>=.04: break
    g,o,h=best; E=end+h[o,0][:,None]*X+h[o,1][:,None]*Y
    for _ in range(4):         # still touching: let single wires leave the plug or enter the bundle a little earlier or later
        if g>=.04: break
        g0=g
        for i in range(n):
            for A in(Ka,Kb):
                b0=A[i]
                for v in(.12,.2,.3,.4,.5,.6,.72):
                    w=A[i]; A[i]=v; t=gap(E); 
                    if t>g+1e-4: g=t
                    else: A[i]=w
        if g<g0+1e-3: break
    return list(E),h,g,Ka,Kb
def harness(plug,conn,L,W,end,de,tape=True,lead=None,k=.45):
    """W: (pin, local point where the wire enters, color code, size, what it does). All wires of one plug meet in a taped bundle at `end`."""
    ds=pt(L,(0,0,-1))-pt(L,(0,0,0)) if lead is None else np.array(lead,float); S=[pt(L,w[1]) for w in W]; p=max(OD[w[3]] for w in W)+.05; H=hexpack(len(W),p); F=frame(end,de); X,Y=V3(F.x_dir),V3(F.y_dir)
    E,H,cl,ka,kb=pack(S,ds,np.array(end,float),de,X,Y,H,[OD[w[3]]/2 for w in W],k); cl<.02 and say('wires touch',plug,conn,round(cl,2))
    for a,w in enumerate(W):
        l=wire(S[a],ds,E[a],de,w[2],w[3],ka[a],kb[a]); ROWS.append((plug,conn,w[0],w[2],w[3],w[4],round(l)))
    if tape and len(W)>1:    # black cloth tape round the bundle, just before the cut end
        z=-V3(Vector(*map(float,np.array(de)/np.linalg.norm(de)))); hull=MultiPoint([tuple(q) for q in H]).convex_hull; G=lambda o,a,h:extrude(Plane(origin=F.origin-F.z_dir*a,x_dir=F.x_dir,z_dir=F.z_dir)*make_face(Polyline(*list(hull.buffer(p/2+o,quad_segs=4).exterior.coords)[:-1],close=True)),h); TAPE.append(one(G(.55,16,11.)-G(.06,17,13.)))
_N={}
def NEAR(*names,g=None):      # finished neighbours that reach into a plug: their solids near one gauge
    L=[]
    for n in names:
        if n not in _N: _N[n]=import_step('work/w/c13/out/'+n+'.step').solids()
        L+=[q for q in _N[n] if (q.bounding_box().center()-pt_(g)).length<62]
    return L
def pt_(L): return (L*Pos(0,-10,-40)).position
def plug(name,parts): PLUG.setdefault(name,[]).extend(parts)
# ---------- plug bodies, in the frame of the part they sit on
def flat2(z0,l=29.,w=20.6,t=10.6,p=10.6,cross=(1,1),bl=6.5):     # black two-way housing for flat blades: open pockets at the wire end, slots for the blades in front, guide ribs on one face
    b=rr(w,t,.8,z0-l,z0); b=one(b+[bb(x-.7,x+.7,t/2-.2,t/2+.9,z0-l,z0-3) for x in(-w/2+1.2,0,w/2-1.2)])
    for s,c in zip((-1,1),cross):
        x=s*p/2; b-=bb(x-4.1,x+4.1,-3.9,3.9,z0-l-1,z0-l+9); b-=(bb(x-1.9,x+1.9,-3.6,3.6,z0-l+8,z0-1.4) if c else bb(x-3.6,x+3.6,-1.9,1.9,z0-l+8,z0-1.4)); b-=(bb(x-.7,x+.7,-3.4,3.4,z0-3,z0+1) if c else bb(x-3.4,x+3.4,-.7,.7,z0-3,z0+1)); b-=bb(x-1.6,x+1.6,-t,0,z0-l+11.5,z0-l+15)
    return one(b)
def fem(z0,cross=True,l=8.,wd=7.2):        # tin-plated female terminal: curled receiver, neck and crimp; open so that the blade passes
    q=one(bb(-wd/2,wd/2,-1.35,1.35,z0-l,z0)-bb(-wd/2+.4,wd/2-.4,-.95,.95,z0-l-1,z0+1)-bb(-wd/2+2.,wd/2-2.,.5,2.,z0-l-1,z0+1)); q=one(q+bb(-1.3,1.3,-1.35,-.95,z0-l-7,z0-l+.5)+(cy(1.55,z0-l-7.,z0-l-2.5,0,0)-cy(1.06,z0-l-8,z0-l-2)-bb(-.3,.3,0,3,z0-l-8,z0-l-2)));
    return Rot(0,0,90)*q if cross else q
def build():
    # ===== gauges
    g=TC*GF_[0]; a0=-35.; M=g*Pos(-8.,-9.6,0)*Rot(0,0,-33.); 
    q=rr(21.,11.,.8,-80.,-50.3); q=one(q+[bb(x-.7,x+.7,5.3,6.4,-80.,-54.) for x in(-9.,0,9.)]); blc=[g*Pos(-11.3,-7.6,0)*Rot(0,0,55),g*Pos(-4.7,-11.6,0)*Rot(0,0,-39)]; B=M*q; S=[]
    for L_ in blc:
        B=B-L_*bb(-3.6,3.6,-.75,.75,-54,-49); B=B-L_*bb(-3.9,3.9,-1.7,1.7,-73,-52.3); S.append(L_)
    for s in(-1,1): B=B-M*bb(s*5.-4.,s*5.+4.,-3.9,3.9,-81,-71.5)
    plug('plug_clock',[one(B)]); plug('plug_terminals',[L_*fem(-53.2,False) for L_ in S])
    harness('clock','X1155',g,[(2,(-11.3,-7.6,-69.),'RT/GN',.5,'battery voltage, always on (fuse 7)'),(1,(-4.7,-11.6,-69.),'BR',.5,'ground')],pt(g,(-8,-16,-80))+np.array([-22,-30,-38.]),(-.35,-.45,-.8))
    for i,(n,c,col) in enumerate((('clock lamp','X9003','black'),('voltmeter lamp','','natural'),('oil temperature gauge lamp','X9002','black'))):
        gg=TC*GF_[i]; x,y=CB if i==0 else (0,13.8); zt=-62.9 if i==0 else -48.2; L_=gg*Pos(x,y+3.8,0)
        plug('plug_gauge_lamp_natural' if col=='natural' else 'plug_gauge_lamps',[L_*flat2(zt,27.)]); plug('plug_terminals',[L_*Pos(s*5.3,0,0)*fem(zt-2.,True) for s in(-1,1)])
        harness(n,c,L_,[(2,(-5.3,0,zt-16.5),'GR/RT',.5,'instrument lighting'),(1,(5.3,0,zt-16.5),'BR',.5,'ground')],pt(L_,(0,0,zt-27))+np.array([(-30,-26,-30),(-8,-34,-38),(14,-32,-40)][i],float),[(-.6,-.5,-.6),(-.2,-.5,-.8),(.3,-.5,-.8)][i])
    g=TC*GF_[2]; z0=-34.2; U,R,Lx=(-.1,-16.2),(5.4,-9.3),(-7.2,-10.6)     # oil gauge: three contacts round the stud, T-shaped housing
    b=one(bb(-11.4,9.6,-14.6,-5.4,z0-28,z0)+bb(-5.2,5.,-19.6,-14.,z0-28,z0)); b=fil(b,[e for e in b.edges().filter_by(Axis.Z) if e.length>27.5 and min(abs(e.center().X+11.4),abs(e.center().X-9.6))<.05],.8); C=[cy(4.9,-41.5,-30,-.1,-9.2),cy(2.6,-47.5,-40,-.1,-9.2)]
    for (x,y),c in((U,0),(R,1),(Lx,1)):
        w_,h_=(1.9,3.7) if c else (3.9,1.9); C+=[bb(x-w_,x+w_,y-h_,y+h_,z0-29,z0-1.2),bb(x-.7,x+.7,y-3.4,y+3.4,-50,-30) if c else bb(x-3.5,x+3.5,y-.7,y+.7,-50,-30)]
    for q in C: b=one(b-q)
    plug('plug_oil_gauge',[one(g*b-NEAR('gauge_terminals','gauge_backs',g=g))]); plug('plug_terminals',[g*Pos(*U,0)*fem(z0-2.,False),g*Pos(*R,0)*fem(z0-2.,True),g*Pos(*Lx,0)*fem(z0-2.,True)])
    harness('oil temperature gauge','X10059',g,[(1,(*Lx,z0-17.),'BR/RT',.5,'supply'),(2,(*U,z0-17.),'BR',.5,'ground'),(3,(*R,z0-17.),'VI/GE',.5,'from the oil temperature sender')],pt(g,(0,-12,z0-28))+np.array([24,-34,-46.]),(.4,-.5,-.75))
    g=TC*GF_[1]; C=[]; W=[]              # voltmeter: two single blades, each with its own clear sleeve
    for n,(x,y),c,zz,code,wh in((1,(-.7,-16.2),0,-36.4,'GN',"switched battery voltage"),(2,(5.4,-9.3),1,-34.6,'BR','ground')):
        r_=90 if c else 0; s_=one(rr(8.8,4.6,1.,zz-22.,zz)-rr(7.6,3.4,.6,zz-23,zz+1)); C.append(g*Pos(x,y,0)*Rot(0,0,r_)*s_); plug('plug_terminals',[g*Pos(x,y,0)*fem(zz-.6,bool(c))]); W.append((n,(x,y,zz-15.),code,.5,wh))
    C=[one(c-NEAR('gauge_backs','gauge_terminals',g=g)) for c in C]; plug('plug_clear_sleeves',C); harness('voltmeter','',g,W,pt(g,(2,-13,-57))+np.array([2,-32,-44.]),(.1,-.5,-.85))
    # ===== lighter
    P=LL*Pos(-4.5,.2,0)*Rot(0,0,90); h=one(rr(9.,5.4,.9,-66.,-44.)-rr(7.6,3.6,.5,-67.,-45.)); h=one(h-bb(-3.5,3.5,-.7,.7,-46,-43)-bb(-1.5,1.5,0,4,-58,-54)); plug('plug_lighter_plus',[one(P*h-list(import_step('work/w/c13/out/lighter_insulator.step').solids())-list(import_step('work/w/c13/out/lighter_contact_plus.step').solids()))]); G=LL*Pos(6.9,.2,0)*Rot(0,0,90)
    s_=one(rr(8.8,4.6,1.,-64.,-44.6)-rr(7.6,3.4,.6,-65.,-40.)); plug('plug_clear_sleeves',[G*s_]); big=lambda z:one(fem(z,False)-cy(1.55,z-16,z-10)); plug('plug_terminals',[P*big(-46.),G*big(-45.4)])
    harness('cigarette lighter','X531',LL,[(1,(-4.5,.2,-57.2),'RT/SW/WS',2.5,'battery voltage, always on (fuse 32)')],pt(LL,(-4.5,.2,-60))+np.array([-4,-52,-30.]),(-.25,-.9,-.3))
    harness('cigarette lighter','X1014',LL,[(1,(6.9,.2,-56.6),'BR',2.5,'ground')],pt(LL,(6.9,.2,-60))+np.array([-7,-50,-36.]),(-.35,-.9,-.3))
    l=LT*Pos(-50.7,4.8,0); h=one(cy(3.1,-26.,-15.)+cy(4.4,-29.5,-24.3)+[bb(-.8,.8,s*3.-.3,s*3.+.3,-20,-16) for s in(-1,1)]); h=one(h-cy(1.25,-20.,-14.5)-[cy(.9,-31,-27.,x,0) for x in(-1.5,1.5)]); plug('plug_lighter_lamp',[one(l*h-import_step('work/w/c13/out/trim.step').solids()[0])]); plug('lighter_lamp_bulb',[l*one(cy(1.2,-19.,-9.)+Pos(0,0,-9.)*Sphere(1.2))])
    harness('lighter lamp','X532',l,[(1,(-1.5,0,-27.2),'GR/RT',.5,'lighting'),(2,(1.5,0,-27.2),'BR',.5,'ground')],pt(l,(0,0,-29.5))+np.array([-9,-62,-24.]),(-.3,-.95,-.2))
    # ===== row of five switches
    u={k:at(x) for x,k in zip(U5,SWK)}
    for k,cn in(('seat_left','X651'),('seat_right','X658')):
        L_=u[k]; d=26.3; y=one(rr(16.6,30.4,1.,-36.8,-d+6.5)-rr(13.6,27.4,.6,-38,-d+4.)); y=one(y-[bb(-10,10,v-1.75,v+1.75,-34.9,-28.6) for v in(-11.2,-5.6,0,5.6)]-bb(-10,10,9.3,20,-38,-28.2))
        y=one(y+[bb(*sorted((s*8.2,s*8.95)),v-2.2,v+2.2,-22.3,-20.4) for s in(-1,1) for v in(8.6,-8.6)]); plug('plug_seat_heater_frames',[L_*y])
        w=one(rr(13.3,27.1,.6,-29.2,-d+3.8)); pin=[(x,v) for v in(-8.,0.,8.) for x in(-3.3,3.3)]; w=one(w-[bb(x-1.3,x+1.3,v-3.,v+3.,-31,-20.) for x,v in pin]); plug('plug_seat_heater_carriers',[L_*w])
        r=one(rr(12.6,26.4,.8,-36.4,-29.4)+bb(-5.2,5.2,12.,18.4,-35.2,-29.6)+bb(-6.3,6.3,10.5,13.2,-39.,-29.4)); r=one(r-bb(-4.9,4.9,8.5,19,-34.5,-30.3)-[bb(x-.9,x+.9,v-2.6,v+2.6,-32.8,-29) for x,v in pin]); plug('plug_seat_heater',[L_*r])
        sig=('WS/GN','WS/RT') if k=='seat_left' else ('WS/BL','WS/GE'); W=[(1,'GR/RT',.5,'lighting'),(2,'GN/GE',.5,'switched battery voltage'),(3,'GN/GE',.5,'switched battery voltage'),(4,'BR',.5,'ground'),(5,sig[0],.5,'to the seat heater control, low'),(6,sig[1],.5,'to the seat heater control, high')]
        e=pt(L_,(0,15,-33))+(np.array([-12,-64,-34.]) if k=='seat_left' else np.array([12,-64,-34.])); up=pt(L_,(0,1,-.35))-pt(L_,(0,0,0))
        harness('seat heater switch, '+('driver' if k=='seat_left' else 'passenger'),cn,L_,[(n,(-3.4+(i%3)*3.4*1.,17.,-31.6-(i//3)*1.65),c,s_,t) for i,(n,c,s_,t) in enumerate(W)],e,(0,-.9,-.35),lead=up,k=.5)
    L_=u['ac']; d=34.7                     # A/C and recirculation: eight flat contacts, black
    for nm,key,dd,cn,l_,W in(('plug_ac_switch','ac',34.7,'X18349',22.,[(1,'BR',1.,'ground'),(2,'SW/VI',1.,'to the evaporator control'),(3,'GE',1.5,'from the blower switch'),(4,'GN/BR',1.,'switched battery voltage'),(5,'GE',1.5,'to the blower switch'),(6,'BR',1.,'ground'),(7,'GN/BR',1.,'switched battery voltage'),(8,'GN',.5,'to the recirculation motor')]),
                        ('plug_rear_window_switch','defrost',24.7,'X898',17.,[(3,'BL/SW',.5,'to the rear window relay'),(4,'BR',.5,'ground'),(5,'GN/BL',.5,'switched battery voltage (fuse 23)'),(7,'GR/RT',.5,'lighting'),(8,'BR',.5,'ground')])):
        L_=u[key]; z1=-dd+7.; z0=z1-l_; b=one(rr(16.6,30.4,1.,z0,z1)+rr(16.9,34.6,1.,z0,-dd-.6)); b=one(b-rr(13.6,31.,.6,z0-1,z0+5.)); CV={6:(-4.,11.),2:(4.,11.),8:(-4.,5.2),4:(4.,3.4),5:(-4.,-3.4),1:(4.,-5.2),7:(-4.,-11.),3:(4.,-11.)}
        b=one(b-[bb(x-2.4,x+2.4,v-1.5,v+1.5,z0+4,z1-2.) for x,v in CV.values()]-[bb(x-2.1,x+2.1,v-.5,v+.5,z1-3,z1+1) for x,v in CV.values()]); plug(nm,[L_*b]); q=pt(L_,(0,0,z0))+(np.array([-3,-46,-16.]) if key=='ac' else np.array([2,-58,-26.]))
        harness('air conditioning and recirculation switch' if key=='ac' else 'rear window heater switch',cn,L_,[(n,(*CV[n],z0+5.),c,s_,t) for n,c,s_,t in W],q,(0,-.95,-.25),k=.42)
    L_=u['asc']; d=24.7; b=one(rr(8.6,22.4,.7,-34.,-d+7.)+bb(-3.,3.,-12.9,-9.,-34.,-28.)+bb(4.1,8.5,-11.6,-7.4,-22.6,-20.6)); pv=[7.5-5*i for i in range(4)]
    b=one(b-[bb(-2.,2.,v-1.8,v+1.8,-35,-19.5) for v in pv]-[bb(-.9,.9,v-.9,v+.9,-21,-16) for v in pv]-[bb(2.9,5.,v-1.3,v+1.3,-31.5,-27.) for v in pv]); plug('plug_asc_switch',[L_*b])
    harness('ASC switch','X2227',L_,[(n,(0,v,-31.),c,.5,t) for (n,c,t),v in zip(((1,'RT/WS/GE','switched battery voltage (fuse 13)'),(2,'BR','ground'),(3,'GR/RT','lighting'),(4,'GN/BL/GE','to the ABS and ASC computer')),pv)],pt(L_,(0,0,-34))+np.array([7,-58,-26.]),(.1,-.95,-.3))
    # ===== window switches: four contacts, yellow plug in the well under the switch
    for s,nm,cn,W in((1,'passenger','X324',(('BL/GN',.35,'window down'),('WS/GN',.35,'window up'),('GR/RT',.5,'lighting'),('BR',.5,'ground'))),(-1,'driver','X316',(('SW/WS',.35,'window down'),('VI/WS',.35,'window up'),('GR/RT',.5,'lighting'),('BR',.5,'ground')))):
        L_=CAR*sw(s)*Pos(4.4,0,0); b=one(rr(4.1,12.7,.4,-33.,-15.6)+rr(6.2,14.6,.6,-33.,-26.6)); pv=[4.35-2.9*i for i in range(4)]; b=one(b-[bb(-.85,.85,v-.95,v+.95,-34,-18.5) for v in pv]-[bb(-.5,.5,v-.5,v+.5,-19,-15) for v in pv]-[bb(2.,4.,v-.9,v+.9,-31.,-28.) for v in pv]); plug('plug_window_switches',[L_*b])
        harness('window switch, '+nm,cn,L_,[(i+1,(0,v,-30.5),c,z_,t) for i,((c,z_,t),v) in enumerate(zip(W,pv))],pt(L_,(0,0,-33))+np.array([16. if s>0 else -6.5,-72,-4.]),(.15 if s>0 else 0,-1,.08),k=.5)
    # ===== hazard switch, red plug with five round contacts
    from hazrear13 import CX,CY,ZC,HP; L_=Location((CX,CY,ZC)); b=one(rr(25.4,11.4,.9,-52.,-31.)+rr(27.6,13.6,1.2,-52.,-41.6)); b=one(b-[cy(1.55,-53,-34.,*HP[i]) for i in HP]-[cy(.85,-35,-30,*HP[i]) for i in HP]-Pos(1.5,6.9,-46.8)*Box(7.,1.6,12.)); plug('plug_hazard_switch',[L_*b])
    harness('hazard warning switch','X516',L_,[(n,(*HP[n],-49.),c,z_,t) for n,c,z_,t in((2,'BR/BL',.5,'to the turn signal relay'),(3,'BR',.5,'ground'),(4,'GR/RT',.5,'lighting'),(5,'BL/GN',.5,'indicator lamp, from the relay'))],np.array([CX+14,CY-70,ZC-41.5]),(.15,-1,.14),k=.36)
    # ===== warning chime, cream plug with three contacts; the wires leave toward its side
    import chime13 as ch; L_=ch.CH; z=ch.BK+.8; X0=-11.8; b=one(rr(8.3,23.6,.8,z-13.,z+4.6,X0,-.4)+rr(10.4,20.,1.,z-14.5,z-1.,X0-.6,-.4)+bb(X0+4.,X0+6.,-5.4,4.6,z-10.,z-1.)); yy=ch.P3
    b=one(b-[cy(.95,z-4.,z+6,X0,y) for y in yy]-[cy(1.5,z-15.,z-1.,X0,y) for y in yy]-[bb(X0-6.5,X0-4.6,y-1.3,y+1.3,z-11.,z-5.) for y in yy]); plug('plug_chime',[L_*b])
    harness('warning chime','X522',L_,[(n,(X0,y,z-11.5),c,.5,t) for (n,c,t),y in zip(((1,'BR','ground'),(2,'SW/RT','from the instrument cluster'),(3,'RT/GE','battery voltage, always on (fuse 31)')),yy)],np.array([42.,1036.,499.]),(-.1,-.62,.78),k=.5)      # the bundle turns up to meet the console harness
    # ===== handbrake warning switch: one blade, bent-over sleeve, one wire (color read off IMG_0985, not in the manual pages seen)
    L_=Location((51.2,1818.,402.))*Rot(180,0,0); s_=one(rr(8.8,4.6,1.,-18.,-1.2)-rr(7.6,3.4,.6,-19,0)); L_=L_*Rot(0,0,90); plug('plug_handbrake_switch',[L_*s_]); plug('plug_terminals',[L_*fem(-2.,False,7.,7.2)]); harness('handbrake warning switch','',L_,[(1,(0,0,-13.5),'BR/SW',.5,'to the warning lamp; the switch body is the ground')],np.array([66.,1766.,407.]),(.25,-.95,-.15),k=.5)
OUT='work/w/c13/out/'
def save(n,L):
    L=[t for q in L for t in(q.solids() if not isinstance(q,Solid) else [q])]; c=L[0] if len(L)==1 else Compound(L); export_step(c,OUT+n+'.step'); fmesh(c,*((.1,.55) if 'wires' in n else (.04,.25))).export(OUT+n+'.stl'); print(n,len(L),all(q.is_valid for q in L),round(c.volume/1e3,2),flush=True)
if __name__=='__main__':
    build(); say('built',len(ROWS),'wires',sorted({r[-1] for r in ROWS}))
    J=[(n,L) for n,L in PLUG.items()]+[('plug_wires_'+NAME[c],L) for c,L in WIRES.items()]+[('plug_wires_copper',COPPER),('plug_wire_tape',TAPE)]
    a,b=(int(x) for x in(sys.argv[1] if len(sys.argv)>1 else '0/1').split('/')); only=sys.argv[2:]      # '1/4' saves every fourth part, starting with the second
    for i,(n,L) in enumerate(sorted(J,key=lambda t:-len(t[1]))):
        if i%b==a and (not only or n in only): save(n,L)
    with open('work/w/c13/wiring.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow(['part','BMW connector','pin','wire color','size mm2','what it does','length drawn mm']); w.writerows([(a,b,c,' with '.join([NAME[d.split('/')[0]]]+([' and '.join(NAME[t] for t in d.split('/')[1:])] if '/' in d else [])),e,f_,g_) for a,b,c,d,e,f_,g_ in ROWS])
    say('saved')
