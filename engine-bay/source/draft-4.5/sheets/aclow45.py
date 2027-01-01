"""4.5, the compressor sits 15 mm further in and 22 mm higher: its switch and the ends of its two hoses follow"""
from pump45 import *
import p3_zi,p3_zu,p3_zr,trimesh
D_=np.array((15.5,.8,21.8))
def line_hose():
    s=np.array(p3_zi.SH,float);w=np.array([0]*(len(s)-6)+[.05,.2,.45,.75,.95,1.]);s=s+w[:,None]*D_;P=p3_zi.even([tuple(p) for p in s],7.);return p3_zi.vtube(P,[10.3]*len(P))
def cond_hose():
    V_=lambda p:tuple(np.array(p3_zu.VPT(p),float)+D_);M=np.array([[1,0,0],[0,np.cos(A_),-np.sin(A_)],[0,np.sin(A_),np.cos(A_)]])
    P=[V_(p) for p in((-276.6,-211,418.2),(-279,-211.8,428),(-300,-236,428))]+[(-331,-250,410),(-334,-262,290),(-333,-330,273),(-330,-410,268),(-316,-487,318),(-314,-487,500),(-314,-452,600),(-306,-439.5,640),(-274,-439.5,640)]
    return big(fuse(p3_zr.tb(P,7.2,22),cyl((-273.6,-439.5,640),(-1,0,0),14,10),cyl(V_((-276.4,-210.9,417.4)),tuple(map(float,M@np.array((-.276,.067,.959)))),12,10.6)))
def switch():
    w=cq.importers.importStep('project/w/d3/step/ac-compressor-switch.step');return w.translate(tuple(D_))
for n,f in{'ac-line-hose':line_hose,'ac-hose-condenser':cond_hose,'ac-compressor-switch':switch}.items():
    if n in sys.argv[1:]:w=f();out(n,w if hasattr(w,'vals') else cq.Workplane(obj=w))
