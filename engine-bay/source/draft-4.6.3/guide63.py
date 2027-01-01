"""4.6.3: guide shield for the cables of the front oxygen sensors, BMW 11781744154, with its M6 x 12 bolt (07119904517). Shape after BMW's drawings 11_0899 and 11_1739 (link only), read in the drawing's own axes:
q runs (.675,.228) px/mm, height .70 px/mm, scale from the two M6 holes in the rear of the head (197 mm apart, measured in photo 2905) that carry the E36 bracket in the same drawing. Check: weight 43 g (shop page) = 1 mm steel sheet.
Flat strip on the head's rear plate, round the bell housing toward the exhaust side. Local axes -> work/p463"""
import sys;sys.path[:0]=['project/w/s3','project/w/cad3','project/w/cad3/sheets','work'];sys.argv=['x','p']
import numpy as np,manifold3d as M
import rear463 as R_
from outlet63 import put,solid,hexbolt
from sdfkit import unman
TH=1.;STEP=17.;U1=R_.UP-.03;Q0,H0=R_.LUG
f=lambda x,y:(Q0+(x-446)/.675,H0+((x-446)/.675*.228-(y-187))/.70)
C_=np.array([f(446,187),f(445.5,214),f(442.,249),f(407.,286),f(360.,324.5)])          # middle line of the strip
C_[4]=C_[3]+(C_[4]-C_[3])*.8                              # lower end 20 mm shorter than drawn: BMW's pipe would touch it there
def strip(w=7.9):
    c=M.CrossSection()
    for a,b in zip(C_[:-1],C_[1:]):c=c+M.CrossSection.hull(M.CrossSection.circle(w,64).translate(tuple(a))+M.CrossSection.circle(w,64).translate(tuple(b)))
    return c.offset(-5.,M.JoinType.Round,2.,64).offset(5.,M.JoinType.Round,2.,64).offset(8.,M.JoinType.Round,2.,64).offset(-8.,M.JoinType.Round,2.,64)
def E3(c,u0,t):return M.Manifold.extrude(c,t).transform(np.array([[0,0,1.,u0],[1,0,0,0],[0,1,0,0]],float))
def lip(a,b,side,l0,l1,hh,w=7.9,r=1.6):
    """edge turned to the rear: along the run a->b, from l0 to l1 (fractions), hh high"""
    a,b=np.array(a),np.array(b);d=(b-a)/np.linalg.norm(b-a);n=np.array((-d[1],d[0]))*side;L=np.linalg.norm(b-a);p0=a+d*l0*L;ln=(l1-l0)*L
    # profile: x along n (0 = edge of the strip), y = height to the rear from the strip's front face
    t=np.linspace(0,np.pi/2,10);o=[(-2.5,0)]+[((r+TH)*np.sin(s),(r+TH)*(1-np.cos(s))) for s in t]+[(r+TH,hh),(r,hh)]+[(r*np.sin(s),TH+r*(1-np.cos(s))) for s in t[::-1]]+[(-2.5,TH)]
    k=M.Manifold.extrude(M.CrossSection([np.array(o)]),ln);e=M.Manifold.extrude(M.CrossSection.square((8.,ln)).translate((-3,0)).offset(-2.5,M.JoinType.Round,2.,48).offset(2.5,M.JoinType.Round,2.,48)+M.CrossSection.square((3.5,ln)).translate((-3,0)),0.1) if 0 else None
    # corners of the lip rounded
    q=M.Manifold.extrude((M.CrossSection.square((ln,hh+2)).translate((0,-2))).offset(-2.4,M.JoinType.Round,2.,48).offset(2.4,M.JoinType.Round,2.,48)+M.CrossSection.square((ln,4.5)).translate((0,-2)),12.).transform(np.array([[0,0,1.,-4],[0,1,0,0],[1,0,0,0]],float))
    k=k^q;T=np.zeros((3,4));org=np.array((U1,*(p0+n*(w-.02))));T[:,0]=(0,*n);T[:,1]=(-1,0,0);T[:,2]=(0,*d);T[:,3]=org
    k=k.transform(T);return k
if __name__=='__main__':
    k=E3(strip(),U1-TH,TH)
    for a,b,s,l0,l1,h in((0,1,1,.35,.98,6.5),(0,1,-1,.35,.98,6.5),(2,3,-1,.72,.98,6.),(2,3,1,.35,.6,6.),(3,4,-1,.68,1.0,7.),(3,4,1,.68,1.0,7.)):
        x=lip(C_[a],C_[b],s,l0,l1,h);x=x if x.volume()>0 else None;k=k+x
    # the lower end steps to the rear, past the outlet of the rear manifold (place estimated: the drawing does not show depth)
    d_=(C_[4]-C_[3])/np.linalg.norm(C_[4]-C_[3])
    def w_(v):
        v=np.asarray(v).copy();x=np.clip(((v[:,1:]-C_[3])@d_+4.)/38.,0,1);v[:,0]-=STEP*x*x*(3-2*x);return v
    k=k.refine_to_length(5.).warp_batch(w_)
    k=k-M.Manifold.cylinder(20,3.3,3.3,48).rotate((0,90,0)).translate((-390,Q0,H0));d=k.decompose();print('pieces',len(d),'mass g',round(k.volume()*7.85e-3,1),'path',C_.round(0).tolist(),'radius from the crankshaft',np.hypot(*C_.T).round(0))
    put(max(d,key=lambda x:x.volume()),'oxygen-cable-shield',8000,20000)
    put(solid(hexbolt((U1-TH-.02,Q0,H0),(-1,0,0),12.,hh=5.6,fl=6.6)),'oxygen-cable-shield-bolt',3000,8000)
