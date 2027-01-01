"""Storage net beside the passenger's legs, draft 13.6: one bent wire (two uprights with eyes, one lower rail), its elastic and every knot of the net, traced in the photo through the open passenger door; the wire's four corners come from two photos of two cars whose lines of sight meet within 1 to 13 mm."""
import sys,os; sys.path[:0]=['interior/source/overlay','work/w/build','m-coupe-master/for-other-threads-2027-01-01/cabin-height']
from ov3 import camload
import cabin_height as CH
sys.path.append('work/w/c13'); import trace_floor as T
import numpy as np,trimesh as tm,math
from base import *
from surfmesh import fmesh
D='work/w/c13/new/'; f=np.load('work/w/nt/frame.npz'); E1,E2,F1,F2,n=[f[k] for k in('E1','E2','F1','F2','n')]
down=lambda P:np.array(P)-np.c_[np.zeros((len(P),2)),CH.field(np.array(P),'f')] if np.ndim(P)>1 else np.array(P)-[0,0,float(CH.field(np.array(P)[None],'f')[0])]
def onp(u,off=0.): o,d=T.ray('0479',[u]); o,d=o[0],d[0]; return o+d*((F2+n*off-o)@n/(d@n))
# the plane in the file's axes: the four corners, brought down, made flat and square: both uprights 138 mm, parallel
e1,e2,f1,f2=[down(p) for p in(onp((717,33)),onp((1300,72)),F1,F2)]; N=np.cross(f2-f1,(e1+e2-f1-f2)/2); N/=np.linalg.norm(N); N*=-np.sign(N[0]); U=(f2-f1)/np.linalg.norm(f2-f1); V=np.cross(N,U); V*=np.sign(V[2]); O=f1+N*9.      # 9 mm toward the cabin: the photos put the wire where this model's tunnel is still too wide (10 to 20 mm in the car's own scan, Y 950 to 1060)
to=lambda p:np.array([(np.asarray(p)-O)@U,(np.asarray(p)-O)@V]); P3=lambda a,b,c=0.:O+U*a+V*b+N*c
L=to(f2)[0]; a1,a2=to(e1),to(e2); print('flat: rail length',L.round(1),'eyes',a1.round(1),a2.round(1),'off plane',[round(float((p-O)@N),1) for p in(e1,e2,f1,f2)],'normal',N.round(3),'up',V.round(3))
W=2.5; RB=9.; RE=6.2                                 # wire 5 mm, corner radius, eye radius
a2=np.array([a2[0],a1[1]]); np.savez('work/w/nt/frame_flat.npz',O=O,U=U,V=V,N=N,L=L); H1=H2=a1[1]      # a bent wire has two equal uprights; the front eye is dark in one photo and reads 118 and 132 in the two
c17=camload('work/w/e1/o/b17t_fit.npz')
def b17(p):              # the other photo: where this point of the file falls
    p=np.array(p,float); p[2]+=float(CH.field(p[None],'f')[0]); g=lambda u:np.linalg.norm(np.cross(p-c17.C,(lambda d:d/np.linalg.norm(d))(np.asarray(c17.ray(np.array(u,float))).ravel()[:3])))
    from scipy.optimize import minimize
    r=minimize(g,[650,290],method='Nelder-Mead',options=dict(xatol=.02,fatol=1e-4)); return r.x.round(1)
print('other photo: rear eye',b17(P3(*a1)),'read 528,281; front eye',b17(P3(*a2)),'read 754.5,209.5; front foot',b17(P3(L,0)),'read 756,293')
PL=Plane(origin=tuple(O),x_dir=tuple(U),z_dir=tuple(np.cross(U,V)))
def tang(c,k,sd):        # point where the upright from corner k touches the eye's circle, on the outer side
    d=np.array(k,float)-c; l=np.linalg.norm(d); a=math.acos(RE/l); b=math.atan2(d[1],d[0]); return min((np.array([c[0]+RE*math.cos(b+s*a),c[1]+RE*math.sin(b+s*a)]) for s in(1,-1)),key=lambda p:sd*p[0])
K1,K2=np.array([0.,0]),np.array([L,0.]); t1,t2=tang(a1,K1,1),tang(a2,K2,-1)
def unit(v): return v/np.linalg.norm(v)
def corner(a,k,b):       # tangent arc of radius RB in the corner: start, middle, end
    u,v=unit(a-k),unit(b-k); h=math.acos(np.clip(u@v,-1,1))/2; d=RB/math.tan(h); c=k+unit(u+v)*RB/math.sin(h); return k+u*d,c-unit(u+v)*RB,k+v*d
c1,c2=corner(t1,K1,K2),corner(K1,K2,t2); rot=lambda c,p,g:np.array(c)+np.array([[math.cos(g),-math.sin(g)],[math.sin(g),math.cos(g)]])@(np.array(p)-c)
q=lambda p:Vector(*P3(p[0],p[1])); G=math.radians(270)
ed=[Edge.make_three_point_arc(q(rot(a1,t1,-G)),q(rot(a1,t1,-G/2)),q(t1)),Edge.make_line(q(t1),q(c1[0])),Edge.make_three_point_arc(*map(q,c1)),Edge.make_line(q(c1[2]),q(c2[0])),Edge.make_three_point_arc(*map(q,c2)),Edge.make_line(q(c2[2]),q(t2)),Edge.make_three_point_arc(q(t2),q(rot(a2,t2,G/2)),q(rot(a2,t2,G)))]
w=Wire(ed); z0=w.tangent_at(0); wire=one(sweep(Plane(origin=w.position_at(0),z_dir=z0)*Circle(W),path=w)); print('wire',wire.is_valid,round(wire.volume),'length',round(w.length,1),'expected',round(w.length*math.pi*W*W))
# ---- net, every knot read in the photo through the open door (pixels of the crop)
RR,RK=1.3,2.3; EL=1.6
R0=[(868,62),(950,70),(1036,77),(1122,79),(1200,77),(1268,76)]
NX={1:[(815,83),(902,84),(992,89),(1077,93),(1159,97),(1238,98)],2:[(757,112),(858,115),(947,116),(1037,119),(1120,118),(1198,117),(1280,118)],3:[(806,140),(898,142),(990,144),(1075,148),(1156,150),(1236,152)],4:[(768,166),(857,168),(950,168),(1040,167),(1117,170),(1198,174),(1278,175)],5:[(813,192),(905,190),(998,190),(1080,193),(1163,196),(1240,200)],6:[(780,220),(868,212),(957,213),(1043,214),(1121,216),(1205,222),(1278,226)],7:[(830,228),(912,230),(1003,234),(1080,240),(1165,243),(1245,245)]}
pl=lambda u:to(down(onp(u))); EP=[pl(u) for u in R0]; BEL=5.
el=[a1]+EP+[a2]; els=Edge.make_spline([q(p) for p in el]); elw=Wire([els]); elas=one(sweep(Plane(origin=elw.position_at(0),z_dir=elw.tangent_at(0))*Circle(EL),path=elw)); print('elastic',elas.is_valid,round(elas.volume),'sag',round(min(p[1] for p in EP)-min(H1,H2),1))
ring=[]                  # (place, direction of what it hangs on, its radius)
def cabin(p): return p
nodes={}; cords=[]
def nd(k,p,c): nodes[k]=P3(p[0],p[1],c); return k
for r,X in NX.items():
    for i,u in enumerate(X): p=pl(u); nd((r,i),p,-BEL*math.sin(math.pi*np.clip(p[0]/L,0,1))*math.sin(math.pi*np.clip(p[1]/H1,0,1)))
def hang(k,p,d,rr,toward):           # loop of cord around a wire: a ring, the cords end on its side toward the net
    d=unit(np.array([d[0],d[1]])); s=np.array([-d[1],d[0]]); s=s if s@np.array(toward)>0 else -s; R=rr+RR+.15; nodes[k]=P3(*(np.array(p)+s*R)); ring.append((P3(*p),U*d[0]+V*d[1],R,nodes[k]))
def slope(E,x): i=min(range(len(E)-1),key=lambda i:abs((E[i][0]+E[i+1][0])/2-x)); return E[i+1]-E[i]
for i,p in enumerate(EP):
    t=min(np.linspace(0,1,2001),key=lambda t:np.linalg.norm(np.array(tuple(elw.position_at(t)))-P3(*p))); d=np.array(tuple(elw.tangent_at(t))); hang((0,i),p,(d@U,d@V),EL,(0,-1))
rail=[778,870,957,1040,1116,1200,1283]
for i,x in enumerate(rail): a=pl((x,226+(x-698)*35/607.))[0]; hang((8,i),(a,0),(1,0),W,(0,1))
a=pl((737,228))[0]; hang('rl',(a,0),(1,0),W,(0,1))
def up(k,y,rear):
    b=np.clip(pl((700 if rear else 1310,y))[1],0,H1); A,B=(c1[0],t1) if rear else (c2[2],t2); t=(b-A[1])/(B[1]-A[1]); p=A+(B-A)*t; hang(k,p,B-A,W,(1,0) if rear else (-1,0))
for k,y,r in(('u1',60,1),('u2',92,1),('u3',128,1),('v1',98,0),('v3',155,0),('v5',212,0)): up(k,y,r)
a=pl((1293,260))[0]; hang('rr',(min(a,c2[0][0]-2),0),(1,0),W,(0,1))
E_=set()
def e(a,b): E_.add(tuple(sorted((a,b),key=str)))
off={r:np.array([u[0] for u in X]) for r,X in NX.items()}; off[0]=np.array([u[0] for u in R0]); off[8]=np.array(rail)
for r in range(0,8):
    for i,x in enumerate(off[r]):
        for j,y in enumerate(off[r+1]):
            if abs(x-y)<66: e((r,i),(r+1,j))
for a_,b_ in((('u1'),(1,0)),('u2',(2,0)),('u3',(2,0)),('u3',(4,0)),('rl',(4,0)),('rl',(6,0)),('v1',(0,5)),('v1',(2,6)),('v3',(2,6)),('v3',(4,6)),('v5',(4,6)),('v5',(6,6)),('rr',(6,6))): e(a_,b_)
deg={}
for a_,b_ in E_: deg[a_]=deg.get(a_,0)+1; deg[b_]=deg.get(b_,0)+1
print('knots',len(nodes),'cords',len(E_),'ends with one cord',[k for k in nodes if deg.get(k,0)<2],'longest',round(max(np.linalg.norm(nodes[a]-nodes[b]) for a,b in E_),1))
RG={id(x[3]):x for x in ring}; bod=[]; ms=[]
for k,p in nodes.items(): bod.append(Pos(*p)*Sphere(RK)); m=tm.creation.icosphere(3,RK*1.005); m.apply_translation(p); ms.append(m)
for c,d,R,p in ring:
    t=Plane(origin=tuple(c),z_dir=tuple(d)).location*Torus(R,RR); bod.append(one(t-Pos(*p)*Sphere(RK))); m=tm.creation.torus(R,RR,major_sections=48,minor_sections=20); m.apply_transform(tm.geometry.align_vectors([0,0,1],d)); m.apply_translation(c); ms.append(m)
for a_,b_ in E_:
    a,b=nodes[a_],nodes[b_]; l=float(np.linalg.norm(b-a)); bod.append(one(Plane(origin=tuple(a),z_dir=tuple((b-a)/l)).location*(Pos(0,0,1)*Cylinder(RR,l-2,align=(Align.CENTER,Align.CENTER,Align.MIN))-Sphere(RK)-Pos(0,0,l)*Sphere(RK)))); ms.append(tm.creation.cylinder(RR,segment=[a,b],sections=24))
NT=Compound([x if isinstance(x,Solid) else x.solids()[0] for x in bod]); mu=tm.boolean.union(ms,engine='manifold'); print('net',NT.is_valid,len(bod),'mesh',len(mu.faces),mu.is_watertight,mu.bounds.round(1).tolist())
# the light round clip seen in both photos on the rear upright, 25 mm under the eye (lines of sight meet within 1 mm); how it goes on into the tunnel is a guess: a plain peg
ca=tm.util.concatenate([tm.load('work/w/c13/all/tunnel_carpet.stl'),tm.load('work/w/c13/all/floor_carpet_right.stl')]); bb=H1-25.; cp=P3(*(c1[0]+(t1-c1[0])*(bb-c1[0][1])/(t1[1]-c1[0][1]))); l,_,_=ca.ray.intersects_location([cp],[-N]); gap=np.linalg.norm(l-cp,axis=1).min(); print('clip: carpet',round(gap,1),'mm behind the wire')
cl=Plane(origin=tuple(cp-N*(W+.02)),z_dir=tuple(-N)).location; clip=one(cl*Cylinder(7.5,2.6,align=(Align.CENTER,Align.CENTER,Align.MIN))+cl*Cylinder(3,gap-W-.1,align=(Align.CENTER,Align.CENTER,Align.MIN))); print('clip',clip.is_valid)
fr=Compound([wire,elas,clip]); fm=tm.util.concatenate([fmesh(x,.03,.2) for x in(wire,elas,clip)]); print('frame mesh',len(fm.faces),fm.is_watertight,fm.bounds.round(1).tolist())
export_step(NT,D+'footwell_net.step'); mu.export(D+'footwell_net.stl'); export_step(fr,D+'footwell_net_frame.step'); fm.export(D+'footwell_net_frame.stl')
from build123d import import_step
for nn in('footwell_net','footwell_net_frame'): r=import_step(D+nn+'.step'); m=tm.load(D+nn+'.stl'); print(nn,'read back',r.is_valid,len(r.solids()),all(x.is_valid for x in r.solids()),round(r.volume),'mesh',round(m.volume),m.is_watertight)
np.savez('work/w/nt/net.npz',**{str(k):v for k,v in nodes.items()})
