"""4.5, lower right front of the engine: cast compressor bracket, base plates with drop arm and hydraulic belt tensioners.
Bracket and arm measured on a photo of the loose parts (scale from the 70 mm roller), placed with a photo from below of the same type of car."""
import sys;sys.path.insert(0,'project/w/cad3/sheets')
from low45 import *
F2=np.array((0,-1,.0396));F2/=np.linalg.norm(F2);U2=np.array((0,.0396,1));U2/=np.linalg.norm(U2);X2=np.array((1.,0,0))
def Q(x,z,h=0.):return np.array((x,-253.5+(z-346)*.0396,z))+F2*h       # finished car: x, z on the belt plane, h along the crankshaft to the front
def pl2(h):return cq.Plane(origin=tuple(Q(0,346,h)),xDir=(1,0,0),normal=tuple(F2))
def pz(poly,h0,h1,r=0):
    p=[(float(x),float(z)-346) for x,z in poly];p=rnd(p,r) if r else p
    return cq.Workplane(pl2(h0)).polyline(p).close().extrude(h1-h0)
def cz(x,z,h0,h1,r):return cq.Workplane(pl2(h0)).center(x,z-346).circle(r).extrude(h1-h0)
def strip(a,b,t):
    a,b=np.array(a,float),np.array(b,float);d=(b-a)/np.linalg.norm(b-a);n=np.array((-d[1],d[0]))*t/2;return [tuple(a-n-d*t*.5),tuple(b-n+d*t*.5),tuple(b+n+d*t*.5),tuple(a+n-d*t*.5)]
def hexz(x,z,h,af,t,r,l,fl=0):
    b=fuse(cq.Workplane(pl2(h)).center(x,z-346).polygon(6,af/math.cos(math.pi/6)).extrude(t),cz(x,z,h-l,h+.5,r));return fuse(b,cz(x,z,h,h+1.9,fl/2)) if fl else b
def rvz(x,z,pr):
    """turned part about an axis along the crankshaft, profile (radius, h)"""
    return rev(Q(x,z,0),F2,pr)
# ---- places
ROL=(-120.2,339.1);PIV=(-150.,298.)                       # roller and pivot of the drop arm, air conditioning belt
def setroll():
    global ROL
    R0=math.dist((0,0),(16,51))
    def L_(a):return blen(acb(old(PIV[0]+R0*math.cos(a),PIV[1]+R0*math.sin(a),24.6)))-906
    a=brentq(L_,math.radians(35),math.radians(70)) if L_(math.radians(35))*L_(math.radians(70))<0 else None
    return a,R0
RL=53.4;EA=31.3;ED=math.radians(80.8)
PIV=(-153.,295.);PSI=brentq(lambda a:blen(acb(old(PIV[0]+RL*math.cos(a),PIV[1]+RL*math.sin(a),24.6)))-906,math.radians(36),math.radians(47))
ROL=(PIV[0]+RL*math.cos(PSI),PIV[1]+RL*math.sin(PSI));EAR=(PIV[0]+EA*math.cos(PSI-ED),PIV[1]+EA*math.sin(PSI-ED));BOS=(-143.,212.)
A.AT=AT=B.AT=old(*ROL,24.6);A.ACB=acb(AT);R['ac-belt']
# main belt: same kind of arm, roller where BMW's photo and the belt length put it
_t=oldz(A.TE);MR=(float(_t[0]),float(_t[2]));_p=oldz(A.TP);_d=np.array((_p[0]-MR[0],_p[2]-MR[1]));_d/=np.linalg.norm(_d);MP=(MR[0]+RL*_d[0],MR[1]+RL*_d[1]);MA=math.atan2(MR[1]-MP[1],MR[0]-MP[0])
ME=(MP[0]+29.6,MP[1]+11.);MB=(107.6,548.7)      # upper eye read off the photo from above: 99-110, beside the alternator's arm, behind the bracket
def seg(a,b,ra,rb):
    a,b=np.array(a,float),np.array(b,float);D=np.linalg.norm(b-a);u=(b-a)/D;n=np.array((-u[1],u[0]));k=(ra-rb)/D;c,s=k,math.sqrt(1-k*k);return [tuple(a+ra*(c*u+s*n)),tuple(b+rb*(c*u+s*n)),tuple(b+rb*(c*u-s*n)),tuple(a+ra*(c*u-s*n))]
def armz(a,b,ra,rb,h0,h1):return fuse(pz(seg(a,b,ra,rb),h0,h1),cz(*a,h0,h1,ra),cz(*b,h0,h1,rb))
def droparm(P,E_,Rr,web,dh=0):
    """arm on its base plate: tube with the bolt in a rubber bush, ear for the strut, seat for the roller; web = front face it is bolted to"""
    a=math.degrees(math.atan2(Rr[1]-P[1],Rr[0]-P[0]))
    t=rvz(*P,[(0,-4+dh),(16.5,-4+dh),(17,-3+dh),(17,8+dh),(15.4,10+dh),(14.6,55+dh),(13.6,56.4+dh),(0,56.4+dh)])
    ribs=[pz(strip((P[0]+12*math.cos(k),P[1]+12*math.sin(k)),(P[0]+16.6*math.cos(k),P[1]+16.6*math.sin(k)),3.2),0+dh,50+dh) for k in np.radians(np.array((a+90,a-90,a+180)))]
    ear=armz(P,E_,16,10.5,8+dh-0,20+dh);seat=armz(P,Rr,16,14,-7+dh,3+dh);hub=rvz(*Rr,[(0,-7+dh),(14,-7+dh),(13,10+dh),(0,10+dh)])
    g=pz(strip(P,tuple(np.array(P)*.38+np.array(E_)*.62),5),20+dh,25+dh)
    base=rvz(*P,[(0,web),(21,web),(21,web+5),(15,web+7),(14,-4.4+dh),(0,-4.4+dh)])
    b=fuse(t,*ribs,ear,seat,hub,g);b=cut(b,rvz(*P,[(0,49+dh),(11.2,49+dh),(11.2,70+dh),(0,70+dh)]),cz(*E_,0+dh,40+dh,4.2),cz(*Rr,-20+dh,40+dh,4.9),cz(*Rr,-20+dh,-1.5+dh,8.5))
    b=fuse(b,base);return big(cut(b,cz(*P,web-5,60+dh,4.4)))
def strut(a,b,h,Rb=12.,re=9.6):
    """hydraulic belt tensioner: a = eye on the arm, b = eye on the engine"""
    a3,b3=Q(*a,h),Q(*b,h);D=np.linalg.norm(a3-b3);u=(a3-b3)/D;L_=D
    body=rev(b3,u,[(0,3),(5.6,3),(5.6,9.8),(Rb-1.6,10.6),(Rb-.4,11.6),(Rb-.4,L_*.36),(Rb-1.4,L_*.36+.8),(Rb-1.4,L_*.36+2),(Rb,L_*.36+2.8),(Rb,L_*.6),(Rb-1,L_*.6+1),(0,L_*.6+1)])
    n=5;pb=[(0,L_*.6+.6),(Rb-2,L_*.6+.6)];l0=L_*.6+1.6;l1=L_-10.5
    for i in range(n):
        p=(l1-l0)/n;pb+=[(Rb+.7,l0+p*(i+.35)),(Rb+.7,l0+p*(i+.6)),(Rb-2.4,l0+p*(i+.95))]
    pb+=[(Rb-3,l1),(0,l1+1.2)];bel=rev(b3,u,pb)
    ey=[cz(*a,h-6,h+6,re),cz(*b,h-6,h+6,re)];nk=rev(b3,u,[(0,L_-14),(5.4,L_-14),(5.4,L_-3),(0,L_-3)])
    r=fuse(body,bel,*ey,nk);return big(cut(r,cz(*a,h-20,h+20,4.2),cz(*b,h-20,h+20,4.2)))
HE=26.6;HM=-51.6              # middle of the struts, just in front of the ears
def ac_tensioner():return droparm(PIV,EAR,ROL,-30+.05)
def belt_tensioner():
    """main belt: the arm swings behind the belt, on needle sleeves over a short post of the base plate"""
    P,E_,Rr=MP,ME,MR
    LG=(50.,482.);base=rvz(*P,[(0,-52),(20.4,-52),(20.4,-47),(17,-45.4),(0,-45.4)]);ear2=armz(P,LG,15,9.5,-52,-46.4)
    # upper half of the base plate: a ribbed casting that carries the upper eye of the strut, seen from above
    out=[(40.6,474),(40.6,503),(50,521),(94,556.5),(107,558),(117,548),(110,538.6),(97,534),(70,506),(61,490),(61,474)]
    inn=[(45,480),(45,501),(53.4,517.4),(93,549.4),(97.6,540.6),(94,536),(66.4,508.6),(56.6,492),(56.6,480)]
    up=cut(pz(out,-52,-16,3.),pz(inn,-60,-24,2.),pz(inn,-19.6,0,2.));rib=pz(strip((58,505),(66,524),3.4),-46,-19);up=fuse(up,rib,cz(*MB,-45.55,-16,8.6),cz(*LG,-52,-40,9.5))
    up=cut(up,cz(*MB,-60,-45.6,11.5));_u=(np.array(ME)-np.array(MB))/math.dist(ME,MB);up=cut(up,pz(strip(tuple(np.array(MB)+_u*11.5),tuple(np.array(ME)),27.5),-70,-38.6))
    base=fuse(base,up)
    t=rvz(*P,[(0,-45.6),(17.4,-45.6),(18,-44.8),(18,-20.4),(17,-19.2),(0,-19.2)])
    ear=armz(P,E_,16,10.5,-45,-36.4);seat=armz(P,Rr,16.6,15,-41,-24);hub=rvz(*Rr,[(0,-41),(15,-41),(15,-20),(12.6,-14.2),(0,-14.2)])
    rb=[pz(strip(tuple(np.array(P)*.72+np.array(Rr)*.28),tuple(np.array(P)*.3+np.array(Rr)*.7),4),-24.4,-20.4)]
    b=fuse(base,ear2,t,ear,seat,hub,*rb);return big(cut(b,cz(*P,-60,0,4.3),rvz(*P,[(8.7,-21),(11.3,-21),(11.3,-10),(8.7,-10)]),cz(*E_,-60,0,4.2),cz(*Rr,-60,0,4.9),cz(*LG,-60,0,4.2),cz(*MB,-60,0,4.2)))
def tens_struts():return cq.Workplane(obj=cq.Compound.makeCompound([strut(EAR,BOS,HE).val(),strut(ME,MB,HM).val()]))
def splash():
    p=[(10.2,0),(14,0),(16,.9),(29,.9),(31.5,-.4),(33,-.4),(33,.4),(31.7,.4),(29.3,1.7),(15.7,1.7),(13.7,.8),(10.2,.8)];return big(rvz(*MR,[(r,-14.4+h) for r,h in p]))
def caps():
    p=[(9.0,-1.6),(11,-1.6),(11,5.4),(10,7.4),(6,8.4),(0,8.6),(0,7),(5.6,6.8),(8.3,5.8),(9.0,4.4)];return cq.Workplane(obj=cq.Compound.makeCompound([big(rvz(*c,[(r,h+hh) for r,h in p])).val() for c,hh in((PIV,52.6),(MP,-19.))]))
def tens_bolts():
    o=[hexz(*PIV,49.05,16,5.4,3.9,49.05+58),hexz(*MP,-19.15,13,5.4,3.9,46)]
    for r,h in((ROL,24.6),(MR,0)):o.append(hexz(*r,h+4.9,13,5,4.7,24,fl=17))
    o.append(hexz(*EAR,HE+6.05,13,6,4.,26,fl=16.5));o.append(hexz(*ME,-36.35,13,6,4.,24,fl=16.5))
    o.append(hexz(*BOS,HE+6.05,13,6,4.,34,fl=16.5));o.append(fuse(cz(*MB,-59.6,-57.65,8.2),cq.Workplane(pl2(-65.6)).center(MB[0],MB[1]-346).polygon(6,13/math.cos(math.pi/6)).extrude(6.2),cz(*MB,-60,-14,4.)));o.append(hexz(50.,482.,-39.95,13,6,4.,28,fl=16.5));o.append(hexz(-190,231,-6.95,13,7,3.9,28,fl=16));return compound(o)
H0,H1=-30.,-62.
WEB=[(-160,420),(-143,370),(-135,338),(-118,305),(-101,254),(-122,199),(-133,192),(-193,222),(-205,250),(-188,297),(-170,318),(-163,347),(-170,378),(-184,404),(-184,420)]
LOW=[(-111,283),(-122,200),(-132,192),(-190,221),(-190,234),(-180,263)]
def bracket():
    web=pz(WEB,H0-6,H0,3)
    lip=[pz(strip(WEB[i],WEB[i+1],3.2),H0-1,H0+1.6) for i in range(0,5)]
    wall=[pz(strip(WEB[i],WEB[i+1],4.6),-60,H0-1) for i in range(0,3)]+[pz(strip(LOW[i],LOW[i+1],4.8),H1,H0-1) for i in(1,2,3,4)]
    top=pz(strip((-107,283.7),(-182,262),5.4),-86,H0-1);back=pz(LOW,H1,H1+5,2)
    # wing beside the box: open side of the casting toward the engine
    P=[np.array(Q(x,z,h)) for x,z,h in((-111,284,-60),(-123,199,-60),(-122,202,-66),(-97,258,-88),(-103,278,-90))]
    def slab(P,t):
        n=np.cross(P[1]-P[0],P[3]-P[0]);n/=np.linalg.norm(n);xd=(P[1]-P[0])/np.linalg.norm(P[1]-P[0]);yd=np.cross(n,xd);return cq.Workplane(cq.Plane(origin=tuple(P[0]-n*t/2),xDir=tuple(xd),normal=tuple(n))).polyline([(float((q-P[0])@xd),float((q-P[0])@yd)) for q in P]).close().extrude(t)
    wing=slab(P,4.8)
    ch=[pz(strip(a,b,4.2),H0-1,H0+9) for a,b in(((-157,270),(-150,223)),((-139,268),(-133,222)))]
    bos=[rvz(*BOS,[(0,-50),(13.4,-50),(13.4,-9),(12.4,-8),(10.6,-8),(10.6,HE-7.2),(9.8,HE-6.2),(0,HE-6.2)]),rvz(-190,231,[(0,-40),(9.4,-40),(9.4,-8.4),(8.4,-7),(0,-7)]),rvz(*PIV,[(0,-44),(14,-44),(14,H0),(0,H0)])]
    # arm and lug toward the compressor
    lug=[cz(-210,247,-69,-49,8.8),pz([(-186,262),(-186,228),(-206,238),(-216,254),(-200,262)],-52,-46,2),pz([(-184,264),(-182,258),(-212,240),(-217,251)],-68,-50,1),pz([(-188,253),(-188,221),(-193,220),(-220,258),(-214,262)],-41,-36,1),slab([Q(-179,264,-84),Q(-182,262,-62),Q(-212,254,-62),Q(-210,256,-69)],4.6)]
    # engine side: foot plate below, tube with ribs above
    foot=[pz([(-86,278),(-67,276),(-61,266),(-70,256),(-110,212),(-124,198),(-126,204),(-108,262)],-68,-61.5,4),rvz(-72,266,[(0,-72),(11.4,-72),(11.4,-60),(10.4,-59),(0,-59)]),pz(strip((-104,262),(-80,274),4.2),-62,-40),pz(strip((-124,202),(-92,240),4.2),-64,-46)]
    up=[rvz(-122,373,[(0,-100),(12.2,-100),(12.2,-61),(11,-60),(0,-60)]),pz(strip((-156,412),(-124,376),4),-62,-34),pz(strip((-122,372),(-116,322),4),-72,-34),pz(strip((-137,345),(-122,372),4),-66,-34),pz(strip((-156,414),(-137,345),4.6),-60,-34)]
    b=fuse(web,*lip,*wall,top,back,wing,*ch,*bos,*lug,*foot,*up)
    ct=[cz(*BOS,-46,40,4.2),cz(-190,231,-37,20,4.2),cz(*PIV,-60,0,4.2),cz(-210,247,-80,-20,4.3),cz(-72,266,-90,-40,4.4),cz(-122,373,-120,-40,4.4)]
    ea=[oldz(q,-42) for q in rot(AC,EAR_[1:2]+EAR_[3:],PA)]
    ct+=[cz(float(q[0]),float(q[2]),-55,-28,12.6) for q in ea]+[cz(-228,347,-140,-30,62.6)]
    return big(cut(b,*ct))
from p3_zb import EAR as EAR_,PA,rot
FN.update({'ac-tensioner':ac_tensioner,'belt-tensioner':belt_tensioner,'tensioner-struts':tens_struts,'tensioner-splash-disc':splash,'tensioner-bolt-cap':caps,'tensioner-bolts':tens_bolts,'ac-compressor-bracket':bracket})
def block_boss():
    """mounting boss at the front right of the block, its threaded hole open to the rear"""
    c=cq.Workplane(pl2(-66)).center(-86,320-346).polyline([(-9,18),(9,20),(17,12),(18,-6),(9,-16),(-6,-17),(-13,-8),(-13,8)]).close().extrude(22).edges('<Y').edges().chamfer(1.2) if 0 else cq.Workplane(pl2(-66)).center(-86,320-346).polyline([(-9,18),(9,20),(17,12),(18,-6),(9,-16),(-6,-17),(-13,-8),(-13,8)]).close().extrude(22)
    return cut(c,cz(-82,322,-80,-50,6.),cz(-82,322,-67,-64.6,7.4))
FN['block-front-boss']=block_boss
DONE={'block-front-boss','ac-tensioner','belt-tensioner','tensioner-struts','tensioner-splash-disc','tensioner-bolt-cap','tensioner-bolts','ac-compressor-bracket'}
if __name__=='__main__':
    print('roller',np.round(ROL,1),'ear',np.round(EAR,1),'main',np.round(MR,1),np.round(MP,1),np.round(ME,1),'lengths',round(blen(A.MAIN),1),round(blen(A.ACB),1))
    for n in sys.argv[1:]:
        f=FN.get(n) or R[n]['fn'];w=f();w=w if hasattr(w,'vals') else cq.Workplane(obj=w);out(n,w if n in DONE else tocar(w))
