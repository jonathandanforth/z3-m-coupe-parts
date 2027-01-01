"""Right end of the cable duct after the photos of two S52 cars: smooth boot from the duct to the ribbed hose, the ribbed hose cut
shorter, the thick conduit and the washer hose led to the duct's new place."""
import sys;sys.path[:0]=['project/w/cad3/sheets','project/w/s2']
from sdfkit import *
from scipy.interpolate import PchipInterpolator as PC
D='project/w/d3_44/stl/';N='work/n45/'
b=trimesh.load(D+'duct-bellows.stl')
def sec(m,x):
    s=m.section([1,0,0],[x,0,0]);return s.bounds
XE=-290.
a=sec(b,XE);ce=np.array((a[:,1].mean(),a[:,2].mean()));print('ribbed hose at the cut',ce.round(1),np.ptp(a,0).round(1))
def boot(h=.5):
    P,lo,n=grid((XE-12,366,718),(-223,440,804),h);x,y,z=P[...,0],P[...,1],P[...,2]
    k=[XE-10,XE+4,XE+18,-252,-240,-223];cy=PC(k,[ce[0]+6,ce[0]-.5,ce[0]-1,403,405,405.5])(x);cz=PC(k,[ce[1]-1,ce[1]+.6,ce[1]+4,769,776,777.5])(x)
    wy=PC(k,[19.4,20,21.5,28.5,31,32])(x);wz=PC(k,[19.4,20,20.5,22,23.4,24])(x);e=PC(k,[2,2,2.15,3.2,4.6,5.5])(x)
    r=(np.abs((y-cy)/wy)**e+np.abs((z-cz)/wz)**e)**(1/e);f=(r-1)*np.minimum(wy,wz)*.92
    f=f-1.6*np.clip(1-((x+236.)/3.)**2,0,1)                                  # bead against the duct
    g=np.maximum(f,-(f+2.4));g=np.maximum(g,np.maximum(XE-9-x,x+226.));return polish(mesh(g,lo,h,n),g,lo,h,n)
if __name__=='__main__':
    t=boot();print(t.bounds.round(1).tolist(),len(t.faces),t.is_watertight);decimate(t,12000).export(N+'fine/duct-boot.stl');decimate(t,9000).export(N+'duct-boot.stl')
    k=man(b);n=np.array((-1.,.45,0));n/=np.linalg.norm(n);q=k.trim_by_plane(tuple(n),float(n@np.array((XE,ce[0],ce[1]))));q=big(unman(q));print('bellows',q.bounds.round(0).tolist(),q.is_watertight);[q.export(N+s+'duct-bellows.stl') for s in('','fine/')]
    h=trimesh.load(D+'duct-hose.stl');v=h.vertices.copy();s=np.clip((v[:,0]+372)/(372-262.),0,1);s=s*s*(3-2*s);v[:,1]+=26*s;h=trimesh.Trimesh(v,h.faces);print('conduit',h.bounds.round(0).tolist());[h.export(N+s+'duct-hose.stl') for s in('','fine/')]
