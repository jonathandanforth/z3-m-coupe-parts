"""4.6: Torx bolts of the hood lock: tall round heads on a sleeve, height and place solved from three photos; rivet of the catch cover"""
import numpy as np,trimesh,manifold3d as M,sys
sys.path[:0]=['project/w/cad3/sheets','project/w/s2/t46']
from sdfkit import man,unman
import move46 as MV
D='project/w/d3/';N='project/w/s2/t46/n46/'
pan=trimesh.load(D+'light/front-panel.stl')
def ztop(x,y,r=7):
    t=np.linspace(0,2*np.pi,16,endpoint=False);P=np.c_[x+r*np.cos(t),y+r*np.sin(t),np.full(16,900.)];l,q,_=pan.ray.intersects_location(P,np.tile([0,0,-1.],(16,1)));z=np.full(16,np.nan)
    for p,i in zip(l,q):z[i]=np.nanmax([z[i],p[2]])
    return P[:,:2],z
def bolt(H,n):
    """H height of the head's top over the sheet; origin on the sheet"""
    h=H-6.6;pr=[(0,-16),(2.2,-16),(2.9,-14.5),(2.9,-1.2),(6.6,-1.2),(6.75,-.9),(6.75,h-.5),(6.5,h),(6.5,h+1.2),(5.9,h+1.6),(5.8,h+2.),(5.8,H-1.5),(5.55,H-.8),(5.1,H-.35),(4.2,H-.08),(0,H)]
    b=M.Manifold.revolve(M.CrossSection([pr]),n);k=np.linspace(0,2*np.pi,96,endpoint=False);r=2.42+.34*np.cos(6*k);b=b-M.Manifold.extrude(M.CrossSection([np.c_[r*np.cos(k),r*np.sin(k)]]),6).translate((0,0,H-3.2))
    if n>60:
        g=[]
        for i in range(12):a=i*np.pi/6;g.append(M.Manifold.cube((.5,.5,1.2)).translate((-.25,-.25,0)).rotate((0,0,45)).translate((6.6*np.cos(a),6.6*np.sin(a),h+.2)))
        for q in g:b=b-q
    return b
T={'panel-plug-2':(278.,-552.7,645.2,1),'panel-plug-3':(233.5,-551.9,645.2,1),'panel-plug-1':(251.6,-481.4,665.2,.35)}
if __name__=='__main__':
    for nm,(x,y,zt,tilt) in T.items():
        P,z=ztop(x,y);ok=np.isfinite(z);A=np.c_[P[ok]-[x,y],np.ones(ok.sum())];g=np.linalg.lstsq(A,z[ok],rcond=None)[0];nv=np.array([-g[0],-g[1],1.])*[tilt,tilt,1] if tilt<1 else np.array([0,-.08,1.]);nv/=np.linalg.norm(nv);print(nm,'sheet',g[2]-10,'normal',nv.round(2),'head',zt-(g[2]-10))
        u=np.cross([0,1,0],nv);u/=np.linalg.norm(u);v=np.cross(nv,u)
        H=np.clip((zt-(g[2]-10))/nv[2],8.4,11.4)
        for d,n in(('',72),('light/',160)):
            w=bolt(H,n).transform(np.c_[u,v,nv,[x,y,g[2]]]);t=unman(w);t.export(N+d+nm+'.stl');print(t.is_watertight,len(t.faces))
    o=trimesh.load(D+'stl/hood-latch-cover.stl');m=trimesh.load(D+'stl/hood-latch-cover-rivet.stl');b=m.bounds;s=np.array([200.7,-502.7,0])-[*b.mean(0)[:2],0];s[2]=661.4+2.6-b[1][2]
    for d,f in(('','stl/'),('light/','light/')):
        m=trimesh.load(D+f+'hood-latch-cover-rivet.stl');m.apply_translation(s);m.export(N+d+'hood-latch-cover-rivet.stl')
    print('rivet',(m.bounds-[0,0,10]).round(1).tolist())
