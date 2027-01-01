"""intake supports and knock sensors on the four upper bosses of the block (photo of its intake side): sensors at cylinders 2 and 5, supports on the other two"""
import sys;sys.path[:0]=['project/w/cad3','project/w/cad3/sheets','work']
from p3_zq import *
from p3_zq import Zn,Bk
import p3_zq
from ef2 import W
def EN(*w):return w[0] if len(w)==1 else compound(list(w))
import numpy as np,trimesh,cadquery as cq
from sdfkit import save
F0=78.
SF=(198.6,-195.8,-195.8);SR=(196.7,-292.1,-292.1)
def sup(b,q1):
    h,u,um=b;d=(um-u)
    p=[(F0+1.35,h+12,u),(F0+1.35,h-15,u),(118,h-18,u),(200,177,u),(250,172,u),(q1-16,156.6,um),(q1+13,156.6,um)]
    return EN(big(cut(strap(p,22,2.6,(0,0,1)),cyl((F0-6,h,u),(1,0,0),20,4.3),cyl((q1,170,um),(0,-1,0),30,3.4))))
def fast(q1s):
    o=[]
    for (h,u,um),q in zip((SF,SR),q1s):o+=[fuse(cyl((F0-11,h,u),(1,0,0),28,3.95),cq.Workplane('YZ',origin=(F0+4.4,h,u)).polygon(6,15).extrude(6.4),cyl((F0+2.75,h,u),(1,0,0),1.7,9)),lbolt((q,155.2,um),(0,1,0),16,2.95,10,5)]
    return EN(*o)
KN=((173.,52.2),(157.5,-254.5))
def knock():
    o=[]
    for h,u in KN:o.append(cut(ax((F0+.1,h,u),(1,0,0),[(0,0),(9.6,0),(9.6,1.6),(12,2),(12,14),(9.6,14.6),(9.6,16),(0,16)]),cyl((F0-6,h,u),(1,0,0),40,4.3)))
    j=np.array((108,150,-62.));a=tb([(F0+8,162.6,51),(F0+10,156,40),(96,146,0),(102,144,-30),j],2.8);b=tb([(F0+8,167.9,-253.5),(F0+10,174,-244),(98,170,-210),(100,150,-150),(102,146,-100),j],2.8)
    return EN(big(fuse(*o,a,b,plug(j-np.array((0,2,0)),(1,-.1,0),22,18,14))))
def kbolt():return EN(*[lbolt((F0+16.2,h,u),(-1,0,0),27,3.95,13,7.5) for h,u in KN])
def mesh_(w,tol=.05):
    w=w if isinstance(w,cq.Workplane) else cq.Workplane(obj=w);cq.exporters.export(w,'work/_s8.stl',tolerance=tol,angularTolerance=.12);m=trimesh.load('work/_s8.stl');v=m.vertices;m.vertices=np.array([W(b,a,c) for a,c,b in v]);m.invert() if m.volume<0 else None;return m
if __name__=='__main__':
    q1=(303.,303.)
    for n,w in(('intake-support-front',sup(SF,q1[0])),('intake-support-rear',sup(SR,q1[1])),('intake-support-fasteners',fast(q1)),('knock-sensors',knock()),('knock-sensor-bolts',kbolt())):
        m=mesh_(w);print(n,m.is_watertight,m.body_count,len(m.faces),np.round(m.bounds,0).tolist());m.export(f'work/n45/{n}.stl');m.export(f'work/n45/fine/{n}.stl')
