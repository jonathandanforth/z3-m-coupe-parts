"""Draft 13.9: rear panel of the seat's backrest as one clean solid: two smooth faces, cut once along its outline, outer edge rounded. The former file's faces crossed each other near the rim. Same outline, place and thickness as before."""
import sys; sys.path[:0]=['work/w/build','work/w/b138']
import numpy as np, math
s=open('work/w/build/seats.py').read(); i=s.index("# ---- rear panel"); j=s.index("def panel_rows")
from base import *; import seatshape as S; from surfmesh import fmesh; import bspl
exec(compile(s[i:j],'p','exec')); SH=np.array([0,-38,0.])
zt=720+196*math.sin(math.radians(86.5)); ss=np.linspace(sz(408),sz(zt)+12,60)
def uw(s): z=z0+s*S.ES[1]; return float(np.interp(s,ss,UW))
UW=[]
for s_ in ss:
    c=S.BACK.ring(s_,np.linspace(0,3.4,200))[0][:,0].max(); z=z0+s_*S.ES[1]; UW.append(min(max(ud(z)+9 if z<914 else 30,44),c-1))
from scipy.ndimage import gaussian_filter1d as g1; UW=np.minimum(g1(UW,1.5,mode='nearest')+1,[S.BACK.ring(q,np.linspace(0,3.4,200))[0][:,0].max()-.5 for q in ss]); t=np.linspace(-1,1,61)
def g(h): return np.array([S.car(np.array([(a*w,s_,rearn(a*w,s_)-h) for a in t]))+SH for s_,w in zip(ss,UW)])
A,B=g(.3),g(6.4); s0=None
for nu,nv in((14,16),(18,20)):
    f=[bspl.surf(q,nu,nv) for q in(A,B)]; r=[]
    for a,b in(((0,slice(None)),)*2,((-1,slice(None)),)*2,((slice(None),0),)*2,((slice(None),-1),)*2): pass
    ea=[f[0].edges(),f[1].edges()]
    def near(E,p): return min(E,key=lambda e:(e@.5-Vector(*map(float,p))).length)
    side=[]
    for m in((0,30),(-1,30),(30,0),(30,-1)):
        u=near(ea[0],A[m]); v=near(ea[1],B[m]); 
        if (u@0-v@0).length>(u@0-v@1).length: v=v.reversed() if hasattr(v,'reversed') else v
        side.append(Face.make_surface_from_curves(u,v))
    from nanocct.BRepBuilderAPI import BRepBuilderAPI_Sewing
    w=BRepBuilderAPI_Sewing(1e-3); [w.Add(q.wrapped) for q in f+side]; w.Perform(); k=Shell.cast(w.SewedShape()); s0=Solid(k.shells()[0]); s0=s0 if s0.volume>0 else Solid(s0.wrapped.Reversed()); print('slab',s0.is_valid,w.NbFreeEdges(),round(s0.volume)); 
    if s0.is_valid: break
# outline in the backrest's own plane, cut square to it: straight sides and half an ellipse on top
p=lambda u,s_:Vector(*(S.car(np.array([[u,s_,-130.]]))[0]+SH)); s1,s2=sz(420),sz(720); sb=196/S.ES[1]
pl=Plane(origin=p(0,s2),x_dir=p(0,s2+1)-p(0,s2),z_dir=(p(1,s2)-p(0,s2)).cross(p(0,s2+1)-p(0,s2)))
el=Edge.make_ellipse(sb,205.,pl,start_angle=-90,end_angle=90) if sb>205 else Edge.make_ellipse(205.,sb,Plane(origin=p(0,s2),x_dir=p(1,s2)-p(0,s2),z_dir=(p(1,s2)-p(0,s2)).cross(p(0,s2+1)-p(0,s2))),start_angle=0,end_angle=180)
a,b=(el@0,el@1); a,b=(a,b) if a.X>b.X else (b,a); L=Wire([Edge.make_line(p(205,s1),a),el,Edge.make_line(b,p(-205,s1)),Edge.make_line(p(-205,s1),p(205,s1))]); print('outline',L.is_closed,round(L.length))
n_=S.car(np.array([[0,0,1.]]))[0]-S.car(np.array([[0,0,0.]]))[0]; q=max((s0&Solid.extrude(Face(L),Vector(*map(float,n_*170)))).solids(),key=lambda x:x.volume); print('cut',q.is_valid,round(q.volume),len(q.faces()))
back=min(q.faces(),key=lambda f_:-f_.center().Y if f_.area>5e4 else 1e9); 
E_=back.outer_wire().edges(); bot=min(E_,key=lambda e:(e@.5).Z); rim=[e for e in E_ if e is not bot]; print('rim',[round(e.length) for e in E_])
done=0
for r in(5.5,5.,4.5,4.,3.5,3.):
    for r2 in(r,3.,2.):
        try:
            k=q.fillet(r,rim); e2=min([e for e in k.edges() if e.length>250 and (e@.5).Y>(bot@.5).Y-1],key=lambda e:(e@.5).Z); k2=k.fillet(r2,[e2])
            if k2.is_valid and len(k2.solids())==1: q=k2.solids()[0] if not isinstance(k2,Solid) else k2; done=1; print('rounded',r,'below',r2); break
        except Exception as e: print(r,r2,str(e)[:50])
    if done: break
n='seat_rear_panel'; D='work/w/c13/new/'; q.label=n; export_step(q,D+n+'.step'); b=import_step(D+n+'.step'); m=fmesh(b,.06,.2); m.export(D+n+'.stl'); print(n,[x.is_valid for x in b.solids()],len(b.faces()),m.is_watertight,len(m.faces),round(b.volume),round(m.volume),m.bounds.round(1).tolist())
