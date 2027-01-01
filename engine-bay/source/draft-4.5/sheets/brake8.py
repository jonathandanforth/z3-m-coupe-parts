"""what hangs on the brake parts follows them: sensor plug, wires, pipes, check valve, hose"""
import trimesh,numpy as np,os,shutil
D='project/w/d3/stl/';N='work/n45/';os.makedirs(N+'fine',exist_ok=True)
def put(m,n):
    for k in('','fine/'):m.export(N+k+n+'.stl')
    print(n,m.is_watertight,m.bounds.round(0).tolist())
def bend(n,f):
    m=trimesh.load(D+n+'.stl');m.vertices=f(np.asarray(m.vertices));put(m,n)
sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
d=np.array([13.,4.,12.])
CC=np.array([359.,467.,0]);q=np.radians(21.);RZ=np.array([[np.cos(q),-np.sin(q),0],[np.sin(q),np.cos(q),0],[0,0,1]])
turn=lambda v:(v+d-(0,0,4.)-CC)@RZ.T+CC
bend('brake-level-plug',turn)
for w in('brown','violet'):bend('brake-level-wire-'+w,lambda v:v+(turn(v)-v)*sm((v[:,2]-700)/60)[:,None])
from brake7 import at,PD,V,E0
old=[np.array([418.,404.,662.]),np.array([412.,453.,662.])]
from pipe5 import sweep
from scipy.interpolate import splprep,splev
from sdfkit import man,unman,save,M
def curve(p,n=220,s=0):
    t,_=splprep(np.array(p,float).T,s=s,k=3);c=np.array(splev(np.linspace(0,1,1200),t)).T;l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];L=np.linspace(0,l[-1],n);return np.stack([np.interp(L,l,c[:,k]) for k in range(3)],1)
def rmin(c):
    a,b,d=c[:-2],c[1:-1],c[2:];A=np.linalg.norm(b-a,axis=1);B=np.linalg.norm(d-b,axis=1);C=np.linalg.norm(d-a,axis=1);S=np.linalg.norm(np.cross(b-a,d-a),axis=1)/2;return float((A*B*C/(4*S+1e-9)).min())
# hose from the intake to the booster: wide bow under the reservoir, seen in two photos
c=curve([(300,432,658),(299.5,410,659.5),(300,381,663),(304.5,348,668),(311,318,674),(315,287,682),(311.5,260,692),(300,241,702),(283,232,712),(262,228.5,721),(238,226,729),(222,225.5,732.6),(209.7,225.3,733.4)],260,3.)
k=man(sweep(c,9.6))-man(sweep(np.r_[[c[0]+(c[0]-c[1])],c,[c[-1]+(c[-1]-c[-2])]],6.3));m=unman(k);print('tightest bend',round(rmin(c)));save(m,'servo-hose',12000,24000);np.save('work/servo_c.npy',c)
m=trimesh.load(D+'servo-check-valve.stl');m.vertices=np.asarray(m.vertices)+np.array([6.,0,-3.])@np.eye(3);put(m,'servo-check-valve')
t=trimesh.load(D+'servo-hose-tie.stl');o=trimesh.load(D+'servo-hose.stl').vertices;p0=o[abs(o[:,1]-333)<6].mean(0);i=np.argmin(abs(c[:,1]-340));print(p0,c[i]);t.vertices=np.asarray(t.vertices)+c[i]-p0+(0,0,0);put(t,'servo-hose-tie')
# brake pipes: their upper ends move with the ports, the lower ends stay
def port(s,l,d):return at(s)+d/np.linalg.norm(d)*l
P1=port(24,45,PD);P2=port(74,31,PD-V*.35)
for n,top,P in(('brake-pipe-master-front',np.array([417.,403.,665.]),P1),('brake-pipe-master-rear',np.array([411.,451.,665.]),P2)):
    v=trimesh.load(D+n+'.stl').vertices;print(n,P.round(0));lo_=v[:,2].min()
    import networkx  # noqa
    bend(n,lambda v,top=top,P=P:v+(P-top)*sm(1-np.linalg.norm(v-top,axis=1)/np.linalg.norm(v-top,axis=1).max())[:,None])
# dipstick: upright ring of 40 mm with a flat grip, ring placed by three photos, foot in the drawn tube
import cadquery as cq,math
from fuse7 import many
C=np.array([242.,270.5,767.]);a=math.radians(19.7);nn=np.array([math.sin(a),-math.cos(a),0.]);T0=np.array([229.,256.,684.])
Fz=C-T0-np.array([0,0,0]);ax_=Fz/np.linalg.norm(Fz);x=np.cross(nn,ax_);x/=np.linalg.norm(x);y=np.cross(ax_,x)
v=lambda p:tuple(map(float,p));L=float(np.linalg.norm(C-T0))
pl=lambda h:cq.Plane(origin=v(T0+ax_*h),xDir=v(x),normal=v(ax_))
side=cq.Plane(origin=v(T0-y*2.6),xDir=v(x),normal=v(np.cross(x,ax_)*1.0))
r=cq.Workplane(cq.Plane(origin=v(C),xDir=v(np.cross(np.array([0,0,1.]),nn)),normal=v(nn))).circle(20.4).circle(13.4).extrude(3.2,both=True).edges().fillet(1.6)
g=cq.Workplane(pl(9)).rect(12.5,6).workplane(offset=16).rect(16.5,6.4).workplane(offset=L-19.-25+3).rect(10.5,5).loft(ruled=True)
g=g.union(cq.Workplane(pl(-14)).circle(4.4).extrude(15)).union(cq.Workplane(pl(0.6)).circle(7.2).extrude(9)).union(cq.Workplane(pl(3)).circle(8.2).extrude(1.8)).union(cq.Workplane(pl(6)).circle(8.2).extrude(1.8))
r=r.union(g);t=many(r,.03,.12);print('dip',t.body_count);save(t,'dipstick',12000,12000)
