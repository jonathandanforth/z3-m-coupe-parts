"""Draft 13.10: the tunnel carpet runs straight on to the slanted wall behind the seats (it ended 4 to 8 cm short of it); the two floor carpets, which cover that wall, reach in to it and are cut round it and round the redrawn panel."""
import sys,time; sys.path[:0]=['work/w/build','work/w/b1310']
from ccad import *; import numpy as np, trimesh, tunnel3 as T, carpet13 as C
from surfmesh import fmesh
A='work/w/c13/all/'; N='work/w/c13/new/'; W=sys.argv[1]
rd=lambda n,b=A:import_step(b+n+'.step').solids(); mx=lambda s:max(s.solids(),key=lambda q:q.volume)
def sv(n,ss):
    c=ss[0] if len(ss)==1 else Compound(children=list(ss)); export_step(c,f'{n}.step'); m=fmesh(c,.12,.45); m=m if m.is_watertight else fmesh(c,.1,.4)
    if not m.is_watertight: print('open edges closed',m.fill_holes(),m.is_watertight)
    m.export(N+n+'.stl'); export_step(c,N+n+'.step'); say(n,[q.is_valid for q in ss],'closed',m.is_watertight,m.bounds.round(1).tolist(),round(m.volume/1e3,1))
wall=lambda o,x0,x1,z0=200,z1=640,d=200:Solid.extrude(Face(Wire.make_polygon([Vector(x0,1898+o+.6526*(z-330)+e,z) for z,e in((z0,0),(z1,0),(z1,d),(z0,d))],close=True)),Vector(x1-x0,0,0))      # everything behind the front face of the wall's carpet
H_=C.PI(C.HY,C.HZ); T.H=lambda y:float(min(H_(min(y,1950)),441.))
def sheet(a,b,n):
    G=[]
    for y in np.linspace(a,b,n):
        q=np.array(T.outline(float(y),0.,T.seam(min(float(y),1878.)),(15,25,9))); L=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; k=np.r_[True,np.diff(L)>1e-6]; u=np.linspace(0,L[-1],61); G.append([Vector(float(np.interp(v,L[k],q[k,0])),float(y),float(np.interp(v,L[k],q[k,1]))) for v in u])
    return G
def half(y,sg,o):      # one flank from its foot up to the middle, moved out by o
    q=np.array(T.outline(float(y),-o,T.seam(min(float(y),1878.)),(15,25,9))); i=int(q[:,1].argmax()); q=q[:i+1] if q[0,0]*sg>0 else q[i:][::-1]; q=q[np.abs(q[:,0])>30]; L=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; k=np.r_[True,np.diff(L)>1e-6]; u=np.linspace(0,L[-1],19); return [Vector(float(np.interp(v,L[k],q[k,0])),float(y),float(np.interp(v,L[k],q[k,1]))) for v in u]
def flank(sg,o0,o1,ys):      # closed solid between two offsets; o0 None = filled to the middle
    w=[]
    for y in ys:
        b=half(y,sg,o1); e=Edge.make_spline(b)
        if o0 is None: w.append(Wire([e,Edge.make_line(b[-1],Vector(0,y,b[-1].Z)),Edge.make_line(Vector(0,y,b[-1].Z),Vector(0,y,b[0].Z)),Edge.make_line(Vector(0,y,b[0].Z),b[0])]))
        else: a=half(y,sg,o0)[::-1]; w.append(Wire([e,Edge.make_line(b[-1],a[0]),Edge.make_spline(a),Edge.make_line(a[-1],b[0])]))
    s=Solid.make_loft(w,False); return s if s.volume>0 else mx(mirror(mirror(s,Plane.YZ),Plane.YZ))
if W=='probe':
    for y in(1870,1900,1940):
        for o in(0.,-5.,5.):
            q=np.array(T.outline(float(y),o,T.seam(1878.),(15,25,9))); print(y,o,[(round(float(np.interp(z,q[:len(q)//2][np.argsort(q[:len(q)//2,1]),1],q[:len(q)//2][np.argsort(q[:len(q)//2,1]),0])),1),z) for z in(240,300,330,360,390,410)],q[:,1].max().round(1),q[0].round(1))
YS=[1870,1890,1910,1930,1950,1985]
if W=='tunnel':
    tc=rd('tunnel_carpet')[0]; con=rd('console_shell')[0]; c=[mx(tc-bx(44,300,1870,1990,200,430.5)-bx(-300,-44,1870,1990,200,430.5))]; say('cut',c[0].is_valid)
    for sg in(1,-1):
        s=flank(sg,-5.,0.,YS); say('flank',s.is_valid,s.volume,s.bounding_box()); s=s-wall(-.05,-300,300,d=400)-bx(-300,300,1700,2100,430.5,700); s=s-bx(-44,44,1800,2100,200,700); s=s-con
        for q in rd("rear_side_screws"): s=s-q-Pos(0,.3,.3)*q-Pos(0,-.3,-.3)*q
        for p in [p for p in s.solids() if p.volume>300]: say('   piece',round(p.volume),p.bounding_box()); c=sorted([t for t in (c[0]+p).solids() if t.volume>300],key=lambda t:-t.volume)+c[1:]
        say('joined',[(round(p.volume/1e3,1),p.is_valid) for p in c])
    sv('tunnel_carpet',c)
if W in('floor_carpet','floor_carpet_right'):
    sg=1 if W=='floor_carpet' else -1; c=rd(W)[0]; f=wall(0,min(sg*40,sg*112),max(sg*40,sg*112),240,430.5)+wall(0,min(sg*79,sg*112),max(sg*79,sg*112),430,452)-wall(6.,-300,300,d=500)-rd('bulkhead_carpet_center')[0]; say('flap',f.is_valid,f.volume)
    c=mx(c+f); say('with flap',c.is_valid); c=mx(c-flank(sg,None,5.05,[1700,1780,1810,1850]+YS[1:]) if False else c-flank(sg,None,.05,[1845]+YS)); say('round the tunnel',c.is_valid)
    b=rd('trim_storage_box',N)[0]; c=mx(mx(c-Pos(0,-.15,0)*b)-Pos(0,.15,0)*b); c=mx(c-rd('console_shell')[0]); say('panel',c.is_valid); sv(W,[c])
