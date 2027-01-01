import time,sys
from lib import *
from scipy.interpolate import PchipInterpolator as I
def coil(prof,wire,n,k,frenet,cut=True):
    P=np.array(prof,float); N=int(n*k)+1; t=np.linspace(0,1,N); r=I(P[:,0],P[:,1])(t); z=I(P[:,0],P[:,2])(t); a=2*np.pi*n*t
    pts=[V(*map(float,(ri*math.cos(ai),ri*math.sin(ai),zi))) for ri,ai,zi in zip(r,a,z)]
    e=Edge.makeSpline(pts); w=Wire.assembleEdges([e]); d=e.tangentAt(0)
    s=Solid.sweep(Wire.makeCircle(wire/2,pts[0],d),[],w,True,frenet)
    v0=s.Volume(); L=e.Length()
    if cut:
        lo,hi=z.min()-wire*.28,z.max()+wire*.28; R=r.max()+wire; s=s.intersect(cyl((0,0,lo),(0,0,hi),R))
    return s,v0/(np.pi*wire**2/4*L)
w=11.5;r=30.2+w/2;H=119
pr=[(0,r,w*.28),(1/6.5,r,w*.28+w*1.02),(.5,r,H/2),(1-1/6.5,r,H-w*.28-w*1.02),(1,r,H-w*.28)]
for k in(8,12):
  for f in(True,False):
    t=time.time(); s,q=coil(pr,w,6.5,k,f); t1=time.time()-t; v,tr=s.tessellate(.3,.3); print(k,f,'ratio',round(q,3),s.isValid(),len(s.Solids()),s.Volume()/1e3,len(tr),round(t1,1),round(time.time()-t,1),flush=True)
