"""Cable and hose holders in eight usual forms. Local axes: x along the cable, z away from the sheet metal, cable centre at 0, sheet at z=-D."""
from lib import *
from hlp import *
def yz(w,x=None):return cq.Workplane(cq.Plane(origin=(-w/2 if x is None else x,0,0),xDir=(0,1,0),normal=(1,0,0)))
def bx(x,y,z,c=(0,0,0)):return cq.Workplane('XY').box(x,y,z).translate(c)
def pol(r,a):a=math.radians(a);return r*math.cos(a),r*math.sin(a)
def ringc(ri,t,w,gap=0,at=90,lip=1.35,c=(0,0)):
    """open ring; gap in degrees, centred at angle `at`"""
    r=yz(w).center(*c).circle(ri+t).circle(ri).extrude(w)
    if gap:
        k=ri+t+6;p=[(0,0)]+[pol(k*1.3,at+a) for a in np.linspace(-gap/2,gap/2,5)];r=r.cut(yz(w+2).center(*c).polyline(p).close().extrude(w+2));add=[]
        for s in(-1,1):
            e=pol(ri+t/2+.35,at+s*(gap/2));add.append(yz(w).center(c[0]+e[0],c[1]+e[1]).circle(t*.5*lip).extrude(w))
        r=r.union(add[0]).union(add[1])
    return r
def treepin(D,rb=7.2,pin=True,h=0):
    b=rev((0,0,-D),(0,0,1),[(0,h),(rb-1.4,h),(rb,0) if h else (rb,.0),(rb,.8),(rb-1.6,1.8),(2.6,2.6),(0,2.6)])
    if not pin:return b
    p=[(0,.4),(1.7,.4)]
    for i in range(5):z=-2.4-i*1.9;p+=[(1.7,z+.55),(3.35,z+.5),(3.35,z+.1),(1.7,z-.75)]
    p+=[(1.5,-12.6),(.7,-14),(0,-14)];return b.union(rev((0,0,-D),(0,0,1),p))
def screw(p,L=11,af=8,r=2.4,pin=True):
    s=cut(rev(p,(0,0,1),[(0,0),(5.6,0),(5.6,1.),(4.6,2.6),(3,3.3),(0,3.3)]),*[bx(5.4,1.1,3,(p[0],p[1],p[2]+3.2)),bx(1.1,5.4,3,(p[0],p[1],p[2]+3.2))]);return fuse(s,cyl((p[0],p[1],p[2]+.4),(0,0,-1),L,r-.35)) if pin else s
def post(D,top,w,k=0):
    h0,h1=-D+1.6,top
    if h1-h0<.6:return []
    c=(h0+h1)/2;h=h1-h0;a=bx(w*.82,2.2,h,(0,0,c));b=bx(2.2,min(8,w*.9),h,(0,0,c));o=[a,b]
    if h>16:o.append(bx(w*.82,7,1.6,(0,0,h0+h*.5)))
    return o
# ---- the forms
def c_tree(r,D,w=9,t=1.9,gap=78,pin=True,rb=7.2):
    b=fuse(ringc(r,t,w,gap),treepin(D,rb,pin),*post(D,-r-t*.5,w));return b
def strap(r,D,w=4.8,pin=True,rb=8,side=1):
    t=1.25;b=ringc(r,t,w);hy=side*(r+3.2);z0=-1;hd=bx(6.6,6.2,7.6,(0,hy,z0+1.5)).edges('|X').fillet(.9)
    n=9;tail=bx(w-.4,1.2,20,(0,hy+side*.5,z0+13));g=[bx(w+1,.5,.7,(0,hy+side*.95,z0+7+i*1.7)) for i in range(n)];tail=cut(tail,*g)
    s=bx(11,min(2*r*.9+3,17),D-r*.72-1.6,(0,0,(-D+1.6-r*.72)/2)).edges('|Z').fillet(1.6);s=cut(s,yz(20).circle(r+.02).extrude(20),yz(w+.5).circle(r+t-.1).circle(r).extrude(w+.5))
    return fuse(b,hd,tail,s,treepin(D,rb,pin))
def p_clip(r,D,w=12,pin=True,side=1):
    ru=ringc(r,1.6,w+1.6);e=[yz(1).circle(r+2.9).circle(r).extrude(1).translate((x,0,0)) for x in(-(w+1.6)/2+.5,(w+1.6)/2-.5)]
    bd=yz(w).circle(r+2.8).circle(r+1.5).extrude(w);y0=r+11.5;L=y0+8;ft=cq.Workplane('XY',origin=(0,side*(L-2)/2,-D)).rect(w,L+2).extrude(2.4).edges('|Z').fillet(3)
    leg=[] if D<r+3.4 else [bx(w,2.4,D-r-1.8,(0,0,(-D-r-1.8)/2))];b=fuse(ru,*e,bd,ft,*leg)
    b=cut(b,yz(w+6).circle(r).extrude(w+6),cyl((0,side*y0,-D-1),(0,0,1),5,3.3));bo=[hexb((0,side*y0,-D+2.35),(0,0,1),10,5.4,fl=13.4,flh=1.4)]
    if pin:bo.append(cyl((0,side*y0,-D+2.5),(0,0,-1),12,2.9))
    return fuse(b,*bo)
def omega(r,D,w=8,t=1.7,pin=True):
    ro=r+t;y1=ro+11;o=[(-y1,-D),(-y1,-D+t),(-ro,-D+t),(-ro,0)]+[pol(ro,a) for a in range(170,0,-10)]+[(ro,0),(ro,-D+t),(y1,-D+t),(y1,-D),(r,-D),(r,0)]+[pol(r,a) for a in range(10,180,10)]+[(-r,0),(-r,-D)]
    b=yz(w).polyline(o).close().extrude(w);b=cut(b,*[cq.Workplane('XY',origin=(a*w/2,s*y1,-D-1)).rect(3,3).extrude(t+2) if 0 else cq.Workplane('XY',origin=(0,0,-D-1)).polyline([(a*w/2+.1*a,s*(y1-2.4)),(a*w/2+.1*a,s*(y1+.1)),(a*(w/2-2.4),s*(y1+.1))]).close().extrude(t+2) for a in(-1,1) for s in(-1,1)],*[cyl((0,s*(ro+6),-D-1),(0,0,1),8,2.3) for s in(-1,1)])
    return fuse(b,*[bx(2,3.6,3.6,(0,s*(ro+1.2),-D+t+1.2)) for s in(-1,1)] if 0 else [],*[screw((0,s*(ro+6),-D+t-.05),10,pin=pin) for s in(-1,1)])
def double(r1,r2,sp,w=11,t=1.8,gap=84):
    """two cables side by side, no fixing to the body"""
    b=fuse(ringc(r1,t,w,gap,c=(0,0)),ringc(r2,t,w,gap,c=(sp,0)));a,c=r1+t*.5,sp-r2-t*.5
    return fuse(b,bx(w,c-a,2.4,(0,(a+c)/2,-1.5)),bx(2,c-a,6.4,(0,(a+c)/2,-2.4)),bx(w,2,5,(0,(a+c)/2,-2.2)))
def tandem(r1,r2,w=11,t=2.):
    """12 mm and 7 mm hose back to back"""
    sp=r1+r2+t*2+1.6;b=fuse(ringc(r1,t,w,74,at=160,c=(0,0)),ringc(r2,t,w,80,at=20,c=(sp,0)));m=(r1+t*.4+sp-r2-t*.4)/2;L=sp-r2-r1-t*.8
    return fuse(b,bx(w,L,min(r1,r2)*1.5,(0,m,0)),*[bx(1.8,L+3,min(r1,r2)*2.1,(x,m,0)) for x in(-w/2+.9,w/2-.9)])
def tubesup(r,D,w=12,pin=True,side=1):
    """split tubing support with a snap lid and one screw"""
    a=r+3.6;o=yz(w).rect(2*a,2*a).extrude(w).edges('|X').fillet(2.6);hg=yz(w).center(-side*(a+1.2),0).circle(2).circle(.8).extrude(w);la=bx(w*.55,2.2,9,(0,side*(a+.7),-.6))
    f=cq.Workplane('XY',origin=(0,side*4,-D)).rect(w+2,2*a+16).extrude(2.6).edges('|Z').fillet(4);y=side*(a+7.4)
    leg=[] if D<a+1 else [bx(w,2.6,D-a+1,(0,0,(-D-a+1)/2)),*[bx(2.4,2*a*.82,D-a+1,(x,0,(-D-a+1)/2)) for x in(-w/2+1.2,w/2-1.2)]]
    b=fuse(o,hg,la,f,*leg);b=cut(b,yz(w+4).circle(r).extrude(w+4),bx(w+4,a+4,.5,(0,side*(a+4)/2,0)),bx(w+4,2.6,.5,(0,-side*(a-1.2),0)),cyl((0,y,-D-1),(0,0,1),8,2.5))
    for x in(-w/2+.0,w/2):b=cut(b,yz(1.2,x-.6).circle(r+1.2).extrude(1.2))
    return fuse(b,screw((0,y,-D+2.55),11,pin=pin))
def pinclip(r,D,w=8,t=1.7,pin=True,rb=6.6):
    """closed ring with hinge and latch on a straight expanding pin"""
    b=ringc(r,t,w);h=yz(w).center(-(r+t+.6),1.4).circle(1.5).extrude(w);l=yz(w*.7).polyline([(r+t-.5,-3.2),(r+t+1.9,-2.2),(r+t+1.9,3),(r+t+.9,4.4),(r+t-.5,2.6)]).close().extrude(w*.7)
    b=fuse(b,h,l,*post(D,-r-t*.5,w));b=cut(b,bx(w+2,t+3.2,.5,(0,r+t/2+.4,.2)),bx(w+2,t*.6,.5,(0,-(r+t*.85),1.4)))
    q=rev((0,0,-D),(0,0,1),[(0,0),(rb,0),(rb,1.2),(rb-1,2.2),(0,2.6)]);b=fuse(b,q)
    if pin:
        g=rev((0,0,-D),(0,0,1),[(0,.5),(2.7,.5),(2.7,-2.2),(3.4,-3.4),(3.4,-4.4),(2.1,-9.5),(0,-9.5)]);b=fuse(b,cut(g,bx(1.1,9,8.4,(0,0,-D-6))))
    return b
