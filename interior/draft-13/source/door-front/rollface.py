"""Visible face of the door's upper roll, draft 13.5: one smooth surface from true curves, no clearance field of the dashboard in it (that had left dents).
Draft 13.7: the ramp starts 6 mm further out from the door, as the scan reads, and ends 2 mm in front of the dashboard's end as the car model has it now.
Front part: an even ramp, slightly hollow, from the panel's front edge up to the loudspeaker cover, as measured on the car's own scan of the open door (29 December: the scan reads about 27 mm over 130 mm, drawn 21 over 119, hollow by a sixteenth of the rise; the older drawing had a flat and then a step).
Card frame, as doorfield.py: x outward, y rearward, z up."""
import numpy as np, shapely, doorfield as F
from hf import behind,grev
S3=F.S3
ys=grev(890,1910,300); zs=grev(696,856,80); Y,Z=np.meshgrid(ys,zs,indexing='ij'); _P=shapely.points(Y,Z)
XF,XC,YF,YR=667.5,652.5,917.,1036.                          # front edge, flat face, and where the ramp starts and ends
def soft(t,r): return np.where(t<-r,0,np.where(t>r,t,(t+r)**2/(4*r)))      # corner between two straight lines, rounded over 2 r
t=np.clip((YR-Y)/(YR-YF),-5,1.2); q=soft(t,.09); ramp=q+.25*q*(1-np.minimum(q,1.))*np.where(q<1,1,0); face=XC+(XF-XC)*np.minimum(ramp,1.06)
# the roll's own edges: top and ends a quarter round 14 deep, lower edge down to the molding strip
g=F.ROLL; c=np.array(g.exterior.coords); lo=shapely.LineString(F.M(F.ROLLB,664)); lower=shapely.unary_union([shapely.LineString([p,r]) for p,r in zip(c[:-1],c[1:]) if lo.distance(shapely.Point((p+r)/2))<1.5 and abs(p[1]-r[1])<abs(p[0]-r[0])]); rest=shapely.difference(g.exterior,lower.buffer(.5))
ins=shapely.contains(g,_P); dr=shapely.distance(rest,_P); dl=shapely.distance(lower,_P); o_=~ins; dr,dl=np.where(o_&(dr<=dl),-dr,dr),np.where(o_&(dl<dr),-dl,dl)      # inside positive, outside negative
def qr(d,w,e=2.):      # quarter round over w, 1 at the edge and 0 inside; begins 2 mm outside the edge, so that it isn't upright there, and runs on straight beyond
    u=(d+e)/(w+e); f=lambda u:1-np.sqrt(np.clip(1-(1-np.clip(u,0,1))**2,0,1)); u0=.8/(w+e); g=(f(u0+.01)-f(u0))/.01; r=np.where(u>u0,f(u),f(u0)+np.maximum(u-u0,-.35)*g); return r/f(e/(w+e))
k=S3((Y-(YF+20))/110)                                   # at the front end the edges are sharper and the face runs level into the strip
X=face+(3.+9*k)*qr(dr,7+7*k)
_sz=np.array([(y,g.intersection(shapely.LineString([(y,600),(y,900)])).bounds[1]) for y in np.linspace(930,1866,160)]); STRIPX=lambda y:F.STRIPX(y,np.interp(y,_sz[:,0],_sz[:,1])-3.)          # face of the molding strip along the roll
w=S3((Y-1080)/150); X=X+np.maximum((1-w)*(STRIPX(Y)-face+1.2)+w*12.,1.5)*qr(dl,(1-w)*(8+8*k)+w*14.)
X=F.smin(X,673.9,1.5)+F.E(ys)[:,None]
RS=X; RI=np.maximum(676.4+10.6*S3((Z-776)/12)*(1-S3((1262-Y)/10))+F.E(ys)[:,None],X+2.6)
def rollbody(pz):
    a=behind(RS,ys,zs,120); b=behind(RI,ys,zs,120); return (pz(F.ROLL,600,700)&a)-b
if __name__=='__main__':
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as P
    f,a=P.subplots(3,1,figsize=(15,12)); z=np.where(ins,RS,np.nan); q=a[0].pcolormesh(ys,zs,z.T,cmap='viridis'); P.colorbar(q,ax=a[0]); a[0].set_aspect('equal')
    for zz in(740,760,780,800,820): j=abs(zs-zz).argmin(); a[1].plot(ys,z[:,j],label=str(zz))
    a[1].legend(); a[1].invert_yaxis(); a[1].set_xlim(900,1200)
    for yy in(930,960,1000,1030,1060,1100,1200,1400,1850): i=abs(ys-yy).argmin(); a[2].plot(zs,z[i],label=str(yy))
    a[2].legend(); a[2].invert_yaxis(); P.tight_layout(); P.savefig('work/w/b137/rf.png',dpi=65)
