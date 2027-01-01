"""Which holder sits on which cable; clipfit.py picks the place along the cable that touches nothing."""
import json,os
from clipgen import *
P=json.load(open('/home/user/w/s2/clips.json'))
B='61138362786 61131267476 61131370742 61138362787 61138374478 61131387626 61138380213 61131393378 61131387089 61138378037 61138368029 61131387066 61102492990 61138355070 61138352970 61108236270 61136916943 64111364073 34521164653 17112228439 61131371074 33181181310 61131379084 61131369668 13311717075 61139224418 61136914025 11787547202'.split()
F={1:lambda r,D,**k:strap(r,D,**k),2:lambda r,D,**k:c_tree(max(6.4,r),D,w=10,t=2,**k),3:lambda r,D,**k:c_tree(r,D,w=8,t=1.6,rb=6,**k),4:lambda r,D,**k:pinclip(r,D,w=7,**k),
 5:lambda r,D,**k:c_tree(r,D,w=6,t=1.5,rb=5.6,gap=70,**k),6:lambda r,D,**k:p_clip(r,D,w=12,**k),8:lambda r,D,**k:omega(r,D,w=14,t=2.2,**k),9:lambda r,D,**k:strap(r,D,rb=9,**k),10:lambda r,D,**k:pinclip(r,D,w=6,t=1.5,rb=5.4,**k),
 11:lambda r,D,**k:c_tree(r,D,w=7,t=1.8,gap=90,**k),12:lambda r,D,**k:c_tree(r,D,w=9,t=2,**k),13:lambda r,D,**k:omega(r,D,w=7,t=1.5,**k),14:lambda r,D,**k:c_tree(r,D,w=5.5,t=1.4,rb=5.2,**k),15:lambda r,D,**k:c_tree(r,D,w=12,t=2.2,gap=86,rb=8.4,**k),16:lambda r,D,**k:p_clip(r,D,w=10,**k),
 17:lambda r,D,**k:tubesup(r,D,w=12,**k),18:lambda r,D,**k:c_tree(5.4,D,w=9,t=1.8,**k),19:lambda r,D,**k:tubesup(r,D,w=10,**k),20:lambda r,D,**k:tubesup(r,D,w=13,**k),21:lambda r,D,**k:omega(r,D,w=9,t=1.6,**k),22:lambda r,D,**k:strap(r,D,rb=6,**k),
 23:lambda r,D,**k:strap(r,D,rb=9.5,**k),24:lambda r,D,**k:c_tree(8.35,D,w=11,t=2.1,rb=8,**k),26:lambda r,D,**k:pinclip(r,D,w=8,**k),27:lambda r,D,**k:pinclip(r,D,w=9,t=1.9,**k),28:lambda r,D,**k:c_tree(r,D,w=7,t=1.6,rb=6,**k)}
def frm(c,flip):
    d=np.array(c['d']);p=np.array(c['p']);z=p-np.array(c['q']);z-=d*(z@d);z/=np.linalg.norm(z);n=np.array(c['n']);n=n*np.sign(n@z) if abs(n@z)>.2 else z
    D=float((p-np.array(c['q']))@n/(z@n)) if c['w']>5 else c['w'];return p,d*(-1 if flip else 1),z,D,float(abs(z@n))
def put(w,p,x,z):
    L=cq.Plane(origin=tuple(map(float,p)),xDir=tuple(map(float,x)),normal=tuple(map(float,z))).location;return cq.Workplane(obj=cq.Compound.makeCompound([v.moved(L) for v in w.vals()]) if len(w.vals())>1 else w.val().moved(L))
def one(k,i,flip,pin=True,lift=0.):
    c=P[f'{k:02d}']['at'][i];p,x,z,D,cs=frm(c,flip);r=min(max(c['r']+.3,c['rmax']+.05),c['r']+1.);return put(F[k](r,max(D-lift,r+.6),pin=pin),p,x,z),cs,D
