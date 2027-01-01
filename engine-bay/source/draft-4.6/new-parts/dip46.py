"""4.6: oil dipstick handle at the place and size solved from four photos; upper end of its tube follows"""
import numpy as np,trimesh,sys
sys.path[:0]=['project/w/cad3/sheets','project/w/s2/t46']
import move46 as MV
S='project/w/d3_451/';N='project/w/s2/t46/n46/'
def mv(n,V):return V+MV.disp(n,V)
for d in('stl/','light/'):
    m=trimesh.load(S+d+'dipstick.stl');V=mv('dipstick',np.asarray(m.vertices));zt=V[:,2].max();up=V[V[:,2]>zt-38];c0=np.array([(up[:,0].min()+up[:,0].max())/2,(up[:,1].min()+up[:,1].max())/2,0]);R=np.ptp(up[:,0])
    c=mv('dipstick',np.array([[242.,270.6,767.3]]))[0];rad=20.0;c1=np.array([246.8,249,781.5]);print('ring',c.round(1),'outer radius',rad)
    t=trimesh.load(S+d+'dipstick-tube.stl');T=mv('dipstick-tube',np.asarray(t.vertices));e=T[T[:,2]>T[:,2].max()-1.5].mean(0);print('tube top',e.round(1))
    k=16.1/rad;a=np.radians(-12);Q=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]);e1=e+[4.5,-12.,0]
    w=np.clip((V[:,2]-(c[2]-rad))/8+1,0,1)[:,None];A=(V-c)@Q.T*k+c1     # ring
    # stem: its own cross section carried along the new line from the ring to the tube
    zb=V[:,2].min();u=np.clip((c[2]-V[:,2])/(c[2]-zb),0,1)[:,None];cl=c+(np.array([*V[V[:,2]<zb+6].mean(0)[:2],zb])-c)*u;nb=np.array([*e1[:2],e1[2]-(e[2]-zb)]);B=(V-cl)@Q.T*[.86,.86,1]+c1+(nb-c1)*u+[0,0,0]*1;B[:,2]=c1[2]+(nb[2]-c1[2])*u[:,0]
    m.vertices=w*A+(1-w)*B;m.export(N+('light/' if d=='light/' else '')+'dipstick.stl');print(m.is_watertight,(m.bounds-[0,0,10]).round(0).tolist())
    f=np.clip((T[:,2]-(T[:,2].min()+15))/(e[2]-T[:,2].min()-30),0,1);f=(f*f*(3-2*f))[:,None];t.vertices=T+f*(e1-e);t.export(N+('light/' if d=='light/' else '')+'dipstick-tube.stl');print(t.is_watertight)
