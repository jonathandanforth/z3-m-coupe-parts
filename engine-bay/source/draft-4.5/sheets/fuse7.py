"""fuse box lid with its lower ledge beside the raised part (two photos solved together), the box's rim and the seal that follow it"""
from sdfkit import *
import cadquery as cq
O=[(501,321),(632.5,321),(658.5,553.5),(501,553.5)];B=[(508.5,328),(625,328),(649.5,540.5),(551.5,540.5),(551,431),(508.5,430)]
def lid():
    P,lo,n=grid((494,313,738),(666,561,780),.55);x,y,z=P[...,0],P[...,1],P[...,2]
    rnd=lambda p,r:(lambda d:d)(inpoly(x,y,p))
    o=inpoly(x,y,O);b=inpoly(x,y,B)
    def body(i):                                                   # i = distance inward
        sk=smax(o+i,z-(759.4-i),2.2);sk=np.maximum(sk,743-z-(0 if i==0 else 5))
        lip=np.maximum(np.maximum(o-1.3,z-749.5),743-z) if i==0 else None
        bl=smax(b-(774-z)*.13+i,z-(774-i),2.6);k=smin(sk,bl,1.6)
        return k if lip is None else smin(k,lip,.8)
    f=np.maximum(body(0),-body(2.4))
    for a in(536.5,606.5):f=np.minimum(f,np.maximum(np.maximum(abs(x-a)-7.5,abs(y-321)-3.4),abs(z-747)-3.4))   # noses for the slide latch
    for c,d in(((560,470),(642,470)),((512,382),(628,382))):f=np.minimum(f,np.maximum(np.maximum(abs(y-c[1])-.8,np.maximum(c[0]-x,x-d[0])),np.maximum(767-z,z-772.6)))   # stiffening ribs under the top
    m=mesh(f,lo,.55,n);return polish(m,f,lo,.55,n)
def off(P,i):
    """inward offset of a convex polygon"""
    P=np.array(P,float);n=len(P);L=[]
    for k in range(n):
        a,b=P[k],P[(k+1)%n];d=(b-a)/np.linalg.norm(b-a);L.append((a+np.array([-d[1],d[0]])*i,d))
    o=[]
    for k in range(n):
        (a,d),(c,e)=L[k-1],L[k];t=np.linalg.solve(np.array([d,-e]).T,c-a);o.append(tuple(map(float,a+d*t[0])))
    return o
def pr(P,z0,z1,r=6):return cq.Workplane('XY',origin=(0,0,z0)).polyline(P).close().extrude(z1-z0).edges('|Z').fillet(r)
def many(w,t=.05,a=.15):
    from cadquery import exporters;import tempfile
    f='work/_f7.stl';exporters.export(w,f,tolerance=t,angularTolerance=a);return trimesh.load(f)
if __name__=='__main__':
    l=lid();print('lid',l.is_watertight,len(l.faces),l.bounds.round(1).tolist());save(l,'fuse-box-lid',17500,60000)
    old=man(big(trimesh.load('project/w/d3/stl/fuse-box.stl')));low=old.trim_by_plane((0,0,-1),-723.)
    rim=pr(off(O,2.9),722,752.2).cut(pr(off(O,5.3),716,760,4))
    deck=pr(off(O,2.9),721,723.4).cut(pr(off(O,9),716,760,4))
    if 0:fill=pr([(501.6,436),(553,436),(553,554),(501.6,554)],640,723.4,5).cut(pr([(504,432),(550.6,432),(550.6,551.6),(504,551.6)],642.4,730,4))
    plate=pr([(503.9,432),(553,432),(553,550.6),(503.9,550.6)],721,723.4,3)
    k=low+man(many(rim))+man(many(deck))+man(many(plate))
    save(unman(k),'fuse-box',17500,40000)
    g=pr(off(O,2.8),752.3,756.8).cut(pr(off(O,5.4),740,760,4)).edges('>Z').fillet(.8);save(many(g),'fuse-box-gasket',6000,6000)
