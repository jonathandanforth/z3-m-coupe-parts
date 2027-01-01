from lib import *
from hl_dims import *
W=WL; Do=W.buffer(1.4,quad_segs=8).simplify(.05); b=Do.bounds
s=sheet(HL,(b[0]-2,b[1]-2,b[2]+2,b[3]+2),12.6,12.6,0,290); print('sheet',s.Volume(),s.isValid(),s.BoundingBox().ymin,s.BoundingBox().ymax)
q=cprism(Do,-900,-200)[0]; print('prism',q.Volume(),q.isValid(),len(q.Faces()))
c=s.intersect(q); print('c',c.Volume(),c.isValid(),c.BoundingBox().ymin,c.BoundingBox().ymax,Do.area*290)
o=V(515,-458,573);R=79;P=[o+V(a,-a*a/88,0) for a in np.linspace(0,R,14)]
e=cq.Edge.makeSpline(P,tangents=[V(1,0,0),V(1,-R/44,0)]);top=o+V(R,-330,0)
w=cq.Wire.assembleEdges([e,cq.Edge.makeLine(P[-1],top),cq.Edge.makeLine(top,o+V(0,-330,0)),cq.Edge.makeLine(o+V(0,-330,0),o)])
p=cq.Solid.revolve(cq.Face.makeFromWires(w),360.,o,o+V(0,1,0)); print('par',p.Volume(),p.isValid())
for nm,x,y in (('c^p',c,p),('p^c',p,c),('q^p',q,p)):
    try: k=x.intersect(y); print(nm,k.Volume(),k.isValid(),k.BoundingBox().ymin)
    except Exception as E: print(nm,'fail',E)
try: k=p.intersect(q); k=k.intersect(s); print('pqs',k.Volume(),k.isValid(),k.BoundingBox().ymin)
except Exception as E: print('fail',E)
