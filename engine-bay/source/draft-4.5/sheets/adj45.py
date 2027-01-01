"""Cam adjuster at the front left of the head after two photos of the same part (from above and from the left front):
casting with ramp, flange with two bolts, lifting eye as a stepped plate with hook, hexagon and barrel of the solenoid."""
import sys
from sdfkit import *
Y0=-285.7
def loc(P):
    a=P[...,1]-Y0;return P[...,0]+27,a,P[...,2]-(708-.0396*(a-1.7))
def W(x,a,z):return np.array((x-27,Y0+a,z+708-.0396*(a-1.7)))
def G(lo,hi,h):
    a=W(*lo);b=W(*hi);return grid(np.minimum(a,b)-(0,0,5),np.maximum(a,b)+(0,0,5),h)
def pr(n,t):print(n,[q.round(1).tolist() for q in t.bounds],len(t.faces),t.is_watertight,flush=True)
def fin(n,f,lo,h,k,cap=9000,fine=26000):t=polish(mesh(f,lo,h,k),f,lo,h,k);pr(n,t);return save(t,n,cap,fine=fine)
st=lambda q,w:(lambda a:a*a*(3-2*a))(np.clip(.5-q/w,0,1))
BA_=(20.,47.)
def casting(h=.5):
    P,lo,n=G((-64,-2,-62),(44,73,28),h);x,a,z=loc(P);r=np.hypot(x,z)
    m=smax(r-13.6,-a,2.2);m=smax(m,a-53.5,.6)
    web=inpoly(x,a,[(-37,56),(-37,31),(-30,27),(-12.6,3.4),(0,3.4),(0,56)]);w=smax(web,abs(z+1)-10.2,2.4)
    pk=inpoly(x,a,[(-31.5,51),(-31.5,34),(-28,31),(-15.8,14.5),(-15.8,51)]);w=smax(w,-smax(pk,6.6-(z+1),1.2),1.4)
    f=smin(m,w,3.)
    fl=smax(inpoly(x,z,[(-61,-30),(-52,-45),(-8,-45),(9,-33),(9,14),(-14,24),(-50,24),(-61,14)]),np.maximum(54.-a,a-68.),2.5);f=smin(f,fl,3.5)
    bk=smax(smax(abs(a-33.5)-24,abs(z+1)-11.8,4.),np.maximum(-x,x-22.5),1.4);f=smin(f,bk,4.)
    for q in BA_:f=smin(f,cyl(P,W(0,q,0),(1,0,0),8.4,8,24.2,.8),1.6)
    f=np.maximum(f,-cyl(P,W(0,33.5,14.5),(1,0,0),6.5,12,40)) if 0 else f
    b0=W(12,34,-8);ax=np.array((.63,0,-.777));c=np.array((1.9,-250.5,671.5));L=float((c-b0)@ax);b0=c-ax*L;f=smin(f,seg(P,c-ax*30,c-ax*13.8,11.,8.6),3.);f=np.maximum(f,((P-c.astype('f4'))@ax.astype('f4'))+7.8)
    f=np.maximum(f,-cyl(P,c,ax,5.1,-40,20))
    for q in BA_:f=np.maximum(f,-cyl(P,W(0,q,0),(1,0,0),3.4,2,40))
    f=np.maximum(f,-cyl(P,W(0,0,0),(0,1,-.0396),10.6,30,90));f=np.maximum(f,-cyl(P,W(-32,60,18),(0,1,-.0396),4.3,-40,40))
    fin('cam-adjuster',f,lo,h,n,16000,60000)
OUT=[(-41.5,-2),(-42,17),(-38.5,22.5),(-27,24),(-20.6,28),(-16.6,36),(-10.6,42.5),(-3.6,46),(4,46.8),(11.6,43),(16.8,35),(21,24.4),(24,21.6),(25.4,24),(26,34),(28,37.6),(32,35),(35.8,24),(36.2,8),(34,-3),(29.4,-8),(24.4,-11),(21,-17),(0,-20.5),(-18,-14),(-24,-5)]
def plate(h=.42):
    P,lo,n=G((-45,36,-24),(40,63,50),h);x,a,z=loc(P);off=43.+st(-(x+16),13)*13.5
    f=smax(inpoly(x,z,OUT)-.2,(abs(a-off)-2.2)*.8,1.1);f=np.maximum(f,-(np.hypot(x-4.4,z-28)-7.6));f=smax(f,-(np.hypot(x,z)-13.9),.6);f=np.maximum(f,-(np.hypot(x+32,z-12)-4.4));fin('lifting-eye',f,lo,h,n,9000,30000)
def sol(h=.42):
    P,lo,n=G((-22,55,-22),(22,131,22),h);x,a,z=loc(P);r=np.hypot(x,z);hx=np.max([x*np.cos(k*np.pi/3+.26)+z*np.sin(k*np.pi/3+.26) for k in range(6)],0)-17.6
    f=smax(r-14.6,np.maximum(58.9-a,a-68),.6);f=smin(f,smax(r-17.4,np.maximum(65.-a,a-67.6),.6),.6);f=np.minimum(f,smax(smax(hx,r-19.6,.6),np.maximum(67.4-a,a-75.),.9))
    f=np.minimum(f,smax(r-15.4,np.maximum(74.-a,a-78),.4));f=np.minimum(f,smax(r-16.1,np.maximum(76.6-a,a-122.8),2.2));f=np.minimum(f,smax(r-14.9,np.maximum(120.-a,a-124.),.8))
    f=np.minimum(f,cyl(P,W(0,0,0),(0,1,-.0396),10.4,34,62));fin('cam-adjuster-solenoid',f,lo,h,n,9000,30000)
def bolts(h=.26):
    R=[]
    for q in BA_:
        c=W(24.3,q,0);P,lo,n=grid(c-(3,8,8),c+(11,8,8),h);d=P-c.astype('f4');s=d[...,0];r=np.hypot(d[...,1],d[...,2]);t=np.arctan2(d[...,2],d[...,1])
        f=smax(r-7.3,np.maximum(-s,s-1.2),.4);f=np.minimum(f,smax(r-6.4,np.maximum(.8-s,s-8.4),.9));tx=r-(3.35+.55*np.cos(6*t));f=np.maximum(f,-smax(tx,4.6-s,.3));R.append(decimate(polish(mesh(f,lo,h,n),f,lo,h,n),6000))
        k=trimesh.creation.cylinder(3.1,20,32,transform=trimesh.transformations.rotation_matrix(np.pi/2,(0,1,0)));k.apply_translation(c-(9.5,0,0));R[-1]=unman(man(R[-1])+man(k))
    t=trimesh.util.concatenate(R);pr('cam-adjuster-bolts',t);t.export('work/n45/cam-adjuster-bolts.stl');t.export('work/n45/fine/cam-adjuster-bolts.stl')
def lug(h=.3):
    P,lo,n=G((-42,28,2),(-22,94,30),h);x,a,z=loc(P);x=x+32;z=z-12;r=np.hypot(x,z);hx=np.max([x*np.cos(k*np.pi/3)+z*np.sin(k*np.pi/3) for k in range(6)],0)-6.5
    f=smax(smax(hx,r-7.3,.5),np.maximum(31.6-a,a-38.6),.6);f=smin(f,smax(r-8.7,np.maximum(38.-a,a-40.6),.5),.4);f=np.minimum(f,smax(r-4.1,np.maximum(38-a,a-90),.4));f=np.minimum(f,smax(r-7.9,np.maximum(45.6-a,a-53.6),.6));f=np.maximum(f,-smax(hx+3,34-a if 0 else a-32.4,.4)) if 0 else f;fin('lifting-eye-bolt',f,lo,h,n,7000,16000)
if __name__=='__main__':
    for k in(sys.argv[1] if len(sys.argv)>1 else 'cpsbl'):dict(c=casting,p=plate,s=sol,b=bolts,l=lug)[k]()
