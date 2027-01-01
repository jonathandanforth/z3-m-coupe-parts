"""intake side of the head 4.6.3: flange leaning 27.5 degrees. Photos 1913, 1917 (both on the engine, two cameras), 1915 and 2905 of Brentford Racing's S52: corners of ports and windows triangulated with 0.1 to 0.8 mm misses, studs point up 28 degrees, face from (q 75, h 285.5) to (q 98, h 241.8).
Local axes u forward, q to the intake side, h up the bores."""
import sys;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import numpy as np,manifold3d as M
from sdfkit import *
from block45 import C
AN=np.radians(27.5);CA,SA=float(np.cos(AN)),float(np.sin(AN));FQ,FH=83.6,269.3    # middle of the ports on the face
DIR=(0.,CA,SA)                                                                 # out of the head
BORE=[143.4-91*i for i in range(6)]
pt=lambda u,s,n=0.:(u,FQ-s*SA+n*CA,FH+s*CA+n*SA)                                 # s up along the face, n off it
ST_=[(188.9,5.8),(97.9,-8.4),(6.9,13.),(-84.1,-8.4),(-175.1,13.),(-266.1,-8.4),(-357.1,6.)]
S0,S1=-31.,18.3
SIB=[(88.6,212.8),(88.8,230.),(80,240),(75.,250),(74.2,287.5),(77,290.8),(87,294.7),(96,299),(115.5,337),(118,341),(118,353)]
GUT=dict(old="(s*90,297),(s*87,291.5),(s*80,290.2)")
def frame(u0=0.):
    """section axes: x = u, y = s, z = n"""
    return np.array([[1,0,0,u0],[0,-SA,CA,FQ],[0,CA,SA,FH]],float)
def wedge(u,q,z,h=0):
    """leaning flange with its flank down to the deck"""
    s=-(q-FQ)*SA+(z-FH)*CA;n=(q-FQ)*CA+(z-FH)*SA;sm_=(S0+S1)/2;hw=(S1-S0)/2
    a=np.hypot(np.maximum(u-183.,0),np.maximum(np.abs(s-sm_)-(hw-20.),0))-20.;a=np.where(u>183.,a,np.abs(s-sm_)-hw)
    low=((q-98.3)*.956-(z-240.8)*.293)                                           # flank from the lower edge in to the deck
    return smax(smax(n,np.maximum(low,np.where(u>183.,u-203.,-9.)),1.2),np.maximum(60-q,np.where(z>241.,np.maximum(a,-60.),-9.)),1.2)
def port2(h=.9):
    """intake port: straight down from the leaning mouth, fork, two throats"""
    from head45 import VQ,VH,VT
    P,lo,n=grid((-34,-6,206),(34,112,300),h);u,q,z=P[...,0],P[...,1],P[...,2];a=(q-FQ)*CA+(z-FH)*SA;m_=-(q-FQ)*SA+(z-FH)*CA
    d=np.hypot(np.maximum(np.abs(u)-15.8,0),m_)-12.25;b=np.maximum(d,-a-36.)
    for sg in(1,-1):
        A_=np.array((sg*16.6,52.,252.8));v=np.array((sg*18.6,VQ,VH));dv=np.array((0,np.sin(VT),np.cos(VT)));mm=v+dv*17;e=smin(seg(P,A_,mm,12.),seg(P,mm,v+dv*3,12.6,14.4),6.);b=smin(b,e,6.)
    m=mesh(b,lo,h,n);return man(decimate(polish(m,b,lo,h,n),8000))
def rcs(u0,u1,s0,s1,r):
    return M.CrossSection.square((u1-u0-2*r,s1-s0-2*r)).translate((u0+r,s0+r)).offset(r,M.JoinType.Round,2.,48)
def cuts():
    c=[M.Manifold.extrude(rcs(-10.3,10.3,.8,40.,3.2),18.).translate((0,0,-12.)).transform(frame(uc)) for uc in(97.9,-84.1,-266.1)]      # windows between ports 1-2, 3-4, 5-6, open at the top
    for i,x in enumerate(c):c[i]=x^M.Manifold.cube((900,200,285.9-200)).translate((-450,0,200))
    c+=[C(pt(u,s,-24.),DIR,40.,3.42,n=40) for u,s in ST_]
    # rear edge of the wall beside the first stud: u 190 at h 326, 195 at h 296 (photo 1913), and room for its nut
    bx=lambda u1,q0,h:np.array([(174.,q0,h),(u1,q0,h),(u1,q0+45,h),(174.,q0+45,h)])
    c.append(M.Manifold.hull_points(np.vstack([bx(190.,111.,326.),bx(195.,97.4,296.),bx(189.,118.,334.)]).astype('f4')))
    k=C(pt(188.9,5.8,.15),DIR,70.,11.6,n=96);c.append(M.Manifold.batch_hull([k,k.translate((-16.,0,0))]));return c
