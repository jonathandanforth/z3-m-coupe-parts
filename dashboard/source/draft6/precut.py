"""Vent openings cut into the undeformed covers with the photo's outlines bent back, so that the reshaped covers fit the new vents."""
import sys,pickle,numpy as np,ffd
sys.modules['__main__'].Lat=ffd.Lat; Lw=pickle.load(open('ffd.pkl','rb'))
from build123d import *
import oedge as oe
def inv(Y):
    X=np.array(Y,float); X=X-(Lw(X)-X)
    for _ in range(40): X=X-.8*(Lw(X)-Y)
    print('inverse error',np.abs(Lw(X)-Y).max().round(3)); return X
L,Rr=oe.L,oe.Rr
def tool(side,g=.35,z=(-22,18)):
    P,c,R=oe.new(side); m=P.mean(0); from shapely.geometry import Polygon as SP; q=SP(P).buffer(g+2).buffer(-2) ; q=np.array(q.buffer(.0).exterior.coords)[:-1]
    q=np.array(SP(P).simplify(.05).buffer(g+3,join_style=2).buffer(-3,quad_segs=3).simplify(.05).exterior.coords)[:-1]
    o=[]
    for a,b in zip(q,np.roll(q,-1,0)): m=max(1,int(np.linalg.norm(b-a)//30)); o+=[a+(b-a)*t/m for t in range(m)]
    q=np.array(o); W=[]
    for k in z: X=inv(c+q[:,:1]*R[0]+q[:,1:]*R[1]+k*R[2]); m0=X.mean(0); n0=np.linalg.svd(X-m0)[2][2]; X=X-np.outer((X-m0)@n0,n0); W.append(Wire.make_polygon([Vector(*p) for p in X],close=True))
    s=Solid.make_loft(W,ruled=True); from OCP.BRepLib import BRepLib; BRepLib.OrientClosedSolid_s(s.wrapped); print(side,'tool',s.volume,s.is_valid()); return s
D='dashboard/step/'
if __name__=='__main__':
    T={k:tool(k) for k in('left','right')}
    for nm,cs in(('driver_cover',['left']),('passenger_cover',['right']),('cover_flange',['left','right'])):
        o=[]
        for q in import_step(f'{D}dash_{nm}.step').solids():
            v=q.volume; r=q
            for c in cs:
                t=r-T[c]; S=sorted(t.solids(),key=lambda x:-x.volume); r=S[0] if S else r
            o.append(r); print(nm,round(v/1e3,1),'->',round(r.volume/1e3,1),r.is_valid(),flush=True)
        export_step(Compound(o),f'pre/dash_{nm}.step')
