"""lower timing case 4.6.3: exhaust side and top after photo 1918 (engine from the exhaust front corner) and photo 2 (bare front of the block), top outline and openings as on the head's deck (photos 2336 and 2884).
The screw plug of the chain tensioner is gone from here: it sits in the head. Everything else is case5.py."""
import sys,os;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','project/w/cad3','work']
import numpy as np,trimesh,case5,head463 as HD
from case5 import *
from scipy.ndimage import gaussian_filter
IN=[(-101,-80),(100,-80),(100,-46),(97,-20),(86,-2),(79,18),(74,40),(63,58),(45,70),(30,81),(21,98),(18.5,125),(18,150),(12,176),(4.5,192),(2.5,204),(2.5,240),(-97.2,240),(-97.2,208),(-93,200),(-82,190),(-72,181),(-68.5,168),(-67.5,150),(-62.5,128),(-60.5,106),(-58.5,84),(-62,64),(-78,46),(-83,30),(-90,16),(-98,-6),(-101,-34)]
LUG=[l if l[0]>-90 and l[:2]!=(-77,109) and l[:2]!=(-98,20) else l for l in case5.LUG if l[:2] not in((-94,168),(-89,74))];LUG=[(-77,109.5,212) if l[:2]==(-77,109) else (-98,23,212) if l[:2]==(-98,20) else l for l in LUG]
# top face: front half of the deck outline of the head, a round end behind the tensioner's tower (q, u)
TPO=[p for p in HD.DK if p[1]>197 and p[0]>-101 and p[1]<=264 and p[0]<134]
def top():
    d=HD.cs_(HD.DK)^HD.cs_([(-103.6,199.8),(133.6,199.8),(133.6,266),(-103.6,266)])
    r=HD.M.CrossSection.circle(26.6,128).translate((232.,-83.))^HD.cs_(HD.DK);c=(d-HD.cs_([(-140,190),(-83,190),(-83,270),(-140,270)]))+r+HD.cs_([(-102,199.8),(-83,199.8),(-83,222),(-106,222)]);return c^HD.cs_([(-140,199.8),(133.8,199.8),(133.8,266),(-140,266)])
TP=top()
def tpd(U,Q):                                                        # signed distance to the top outline
    P=sorted(TP.to_polygons(),key=lambda a:-abs(np.sum(a[:,0]*np.roll(a[:,1],-1)-np.roll(a[:,0],-1)*a[:,1])))[0];return inpoly(U,Q,[tuple(p) for p in P]).astype('f4')
src=open(case5.__file__).read();s=src[src.index('def case('):src.index('def gasket(')]
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rep("P,lo,n=grid((UR-3,-131,-64),(264,164,224),h)","P,lo,n=grid((UR-3,-131,-64),(267,164,224),h)")
rep("    A=smin(A,cyl(P,(231,-93,136),(0,-.98,-.2),18.5,-24,6.5,1.5),4.)\n","    A=topside(A,u,q,z,uf)\n")
rep("    for a in(0,1):k=k-man(trimesh.creation.cylinder(9.8,60,sections=64,transform=trimesh.geometry.align_vectors((0,0,1),(0,-.98,-.2))).apply_translation((231,-93-.0,136)))if a==0 else k\n","    k=topcuts(k)\n")
rep("    A=np.maximum(A,z-TOP) if 0 else np.where(np.hypot(q-112,z-201)<22,A,np.maximum(A,z-TOP))\n","    A=np.maximum(A,z-np.where((u<213.2)&(q>84),215.4,TOP))\n")
rep("(121,188),(121,240),(-103,240),(-103,204),(-92,176),(0,176)","(121,188),(121,240),(-102,240),(-102,207),(-97,199),(-84,188),(-76,178),(0,176)")
rep("I=smax(dI,u-(238.4+6.4*up),3.5)","I=smax(dI,u-(238.4+6.4*up*np.clip((q+45)/12,0,1)),3.5)")
def topside(A,u,q,z,uf):
    d=np.broadcast_to(tpd(u[:,:,0],q[:,:,0])[:,:,None],u.shape)
    # nothing above h 196 stands outside the flange; the flat block on the exhaust side with its front edge at u 243
    A=smax(A,np.minimum(d-np.clip(211.3-z,0,16)*.35,np.where(z>195.5,1e3,-1e3)),1.5)
    bl=smax(smax(np.maximum(-77.5-q,q+40),np.maximum(UR-u,u-243.6),2.5),np.maximum(128-z,z-190),2.5);A=smin(A,bl,3.)
    fl=smax(d,202.3-z,1.2);A=smin(A,fl,2.5)
    for a,b in((-64.5,254.),(112.5,253.5)):A=smin(A,np.maximum(np.hypot(u-b,q-a)-9.2,np.maximum(198.3-z,z-TOP)),2.)
    # room for the screw heads under the flange
    for a,b,w in((-64.5,255.,9.6),(112.5,255.,9.6)):
        r=np.maximum(np.hypot(u-b,q-a)-w,np.maximum(178-z,z-199.6));A=smax(A,-r,1.5)
    return A
def topcuts(k):
    Z=(0,0,1);k=k-HD.chainroom().translate((0,0,-16.5))^M.Manifold.cube((400,400,60)).translate((100,-200,198)) if 0 else k-(HD.chainroom().translate((0,0,-9.))^M.Manifold.cube((400,400,60)).translate((100,-200,199.5)))
    k=k-HD.rb(HD.CO,5.,203.,225.)-HD.rb([(74,225),(108,225),(108,245.5),(74,245.5)],5.,186.,206.)
    for a,b in((-64.5,254.),(32.7,230.),(112.5,253.5)):k=k-M.Manifold.cylinder(40,4.2,4.2,48).translate((b,a,185.))
    k=k-M.Manifold.cylinder(30,7.2,7.2,48).translate((232.5,34.5,169.6))
    for a,b,e in LUG:k=k-M.Manifold.cylinder(16,8.3,8.3,48).rotate((0,90,0)).translate((e+.02,a,b))
    for a,b in((-64.5,254.),(112.5,253.5)):k=k-M.Manifold.cylinder(18,8.,8.,48).translate((b,a,181.35))
    return k^M.Manifold.cube((300,400,400)).translate((199.79,-200,-100))
from sharp63 import crisp
rep('t=polish(mesh(A,lo,h,n),A,lo,h,n);','t=crisp(polish(mesh(A,lo,h,n),A,lo,h,n),h);')
G=dict(case5.__dict__);G.update(IN=IN,LUG=LUG,topside=topside,topcuts=topcuts,HD=HD,crisp=crisp);exec(s,G);case=G['case']
def gasket(t):
    k=man(t);z=k.transform(np.array([[0,1,0,0],[0,0,1,0],[1,0,0,0.]]));c=z.slice(UR+.25).offset(-.25,M.JoinType.Round);k2=M.Manifold.extrude(c,.38).translate((0,0,199.41)).transform(np.array([[0,0,1,0],[1,0,0,0],[0,1,0,0.]])).simplify(.01)
    return [x for x in k2.decompose() if x.volume()>12]
if __name__=='__main__':
    h=float(sys.argv[1]) if len(sys.argv)>1 else 1.;t=case(h);print('case',t.is_watertight,len(t.faces),t.bounds.round(1).tolist(),round(t.volume/1e3,1));t.export('work/p463/case_raw.stl')
    g=gasket(t);print('gasket',[round(x.volume()) for x in g]);k=g[0]
    for x in g[1:]:k=k+x
    unman(k).export('work/p463/case_gasket.stl')
