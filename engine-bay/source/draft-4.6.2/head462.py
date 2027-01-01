"""cylinder head 4.6.2: the exhaust side after photos of two bare heads (cameras solved on 91 mm bore spacing, valve seats, head bolts and stud holes, about 0.4 mm) and the flattened picture of its wall.
Everything else is head45.py. Coordinates u forward, q to the intake side, h up the bores."""
import sys;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import head45 as H
from head45 import *
from block45 import C
import export_port as XP
EF,EP=XP.EF,XP.EP;TQ,TZ=-np.sin(np.radians(28.5)),np.cos(np.radians(28.5))          # the wall leans out 28.5 degrees from the top edge of the flat face (q -81.6, h 280)
sn=lambda s,n:(EF+s*TQ-n*TZ,280+s*TZ+n*TQ)                                           # s up along the wall, n off it
H.SE[:]=[(-118,353),(-118,342.5),sn(70,-.9),sn(.6,-.9),(EF,279.9),(EF,HB)]
STX,STZ=32.,17.                                                                      # studs about every port: 64 x 34 mm
RB=[((8,150.),(48,166.),(78,166.6)),((8,-33.),(50,-15.6),(78,-15.5)),((8,-217.),(48,-198.),(78,-197.5)),((5,-366.),(50,-358.5),(78,-360.))]   # ribs: middle at heights s
BS=[(145.,144.8),(-312.5,-315.)];PD=[(120.4,154.4),(-322.6,-289.)]                   # drilled bosses, clamping lugs under the rail
src=open(H.__file__).read();f0=src.index('def field(');f1=src.index('def ribs(');F=src[f0:f1]
a="        for c in BU:\n            b=smin(b,seg(P,(c,sg*107,346),(c-1.5,sg*90,300),13.,6.),5.);";assert a in F
F=F.replace(a,"        for c in BU:\n            if sg>0:b=smin(b,seg(P,(c,sg*107,346),(c-1.5,sg*90,300),13.,6.),5.)\n            ")
k=F.index("    for uc in BORE:");F=F[:k]+"    b=exhaust(b,u,q,z)\n"+F[F.index("    return b,P,lo,h,n"):]
def box2(u,c,w,d,r):return smax(np.abs(u-c)-w,d,r)
def exhaust(b,u,q,z):
    dq,dz=q-EF,z-280.;s=dq*TQ+dz*TZ;n=-dq*TZ+dz*TQ;cut=np.maximum(-(q-EF),z-280.2)                 # the milling cutter took everything in front of the flat face
    for r in RB:
        a=np.array(r,float);uc=np.interp(s,a[:,0],a[:,1]).astype('f4');k=smax(smax(np.abs(u-uc)-(9.6-.5*np.clip(n,-2,7)),n-5.4,2.4),np.maximum(-s-3,np.maximum(s-80,-n-8)),1.5);k=np.where(z<280.2,np.maximum(k,EF-q),k);b=smin(b,k,3.)
    Q,Z=q[0],z[0]
    pf=inpoly(Q,Z,[(-108.4,331.),(-108.4,299.6),(-98.2,295.3),(-82.6,280.6),(-76,283),(-98,331)]).astype('f4')[None]
    for c,_ in BS:b=smin(b,box2(u,c,11.9,pf,1.8),1.6)
    pf=inpoly(Q,Z,[(-108.6,330.),(-120.6,337.),(-120.6,345.4),(-115,350),(-106,346)]).astype('f4')[None]
    for x0,x1 in PD:b=smin(b,box2(u,(x0+x1)/2,(x1-x0)/2,pf,1.4),1.)
    w=11.9-1.1*np.sin(np.pi*np.clip(s/57,0,1));k=smax(smax(np.abs(u+150.7)-w,n-2.6,1.2),np.maximum(s-57,np.maximum(-s-3,-n-6)),1.2);k=np.where(z<280.2,np.maximum(k,EF-q),k);return smin(b,k,1.4)
a="rear=-361.-np.clip(z-287,0,None)*.33";assert a in F                                   # rear end: 368.7 at deck and exhaust face (photo); round the heater outlet it stays where the intake side photo had it
F=F.replace(a,"wp=np.clip(1-np.maximum(np.maximum(np.maximum(12-q,q-68),np.maximum(232-z,z-298)),0)/3.,0,1);rear=np.minimum(-361.-7.7*(1-wp),-361.-np.clip(z-287,0,None)*.33)")
G=dict(H.__dict__);G.update(exhaust=exhaust,EF=EF,EP=EP);exec(F,G);field=G['field']
def lattice_ex():
    P2=lambda p:np.array(p if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))>0 else p[::-1],float)
    Z=[P2(p) for p in([(-356,4),(-327,4),(-327,69.5),(-348.5,69.5),(-347.5,50)],[(-298,2),(-228.5,2),(-208.8,49),(-208.8,69.5),(-288,69.5),(-288,58.5),(-298,58.5)],[(-205.5,2),(-44.5,2),(-26.4,50),(-26.4,69.5),(-186.8,69.5),(-186.8,48)],[(-21.5,2),(132,2),(132,58.5),(119.5,58.5),(119.5,69.5),(-4.8,69.5),(-4.8,50)])]
    D_=P2([(-164.2,-1),(-137.2,-1),(-138.4,30),(-137.4,58.5),(-164,58.5),(-163,30)])
    return ribs((0,*sn(0,-.9)),(1,0,0),(0,TQ,TZ),(Z,[M.CrossSection([D_])]),61.,35.6,11.,1.51,2.1,1.15)
def cuts():
    G2=dict(H.__dict__);pe=XP.solid(9000);s=src[src.index('def headcuts('):src.index('HOR=[(38.')]
    a="        c+=[C((uc+a,EF-2,EP+b),Qp,26,3.6) for a,b in((-31,21),(31,-21))]\n";assert a in s;s=s.replace(a,"        c+=[C((uc+a,EF-2,EP+b),Qp,17.,3.55,n=40) for a in(-STX,STX) for b in(-STZ,STZ)]\n")
    a="g=[PS_(s,30.4,0)";assert a in s;k=s.index(a);e=s.index("c.append(prism(sm(g,1.6)",k);g=s[k:e]
    s=s[:k]+g+"\n        if s<0:g=[PS_(s,30.4,0),PS_(s,30.4,3),(s*19.4,HT+6),(s*109,HT+6),(s*106,338),(s*92.6,312.5),(s*85.4,298.5),(s*82.4,292.6),(s*78.5,290.2),PS_(s,-28.4,-2.4),PS_(s,-28.4,0)]\n        "+s[e:]
    a="pi,pe=port(True),port(False)";assert a in s;s=s.replace(a,"pi,pe=port(True),PE")
    G2.update(PE=man(pe),EF=EF,EP=EP,STX=STX,STZ=STZ);exec(s,G2);c=G2['headcuts']()
    Qp=(0,1,0)
    for i in(0,3,5):c.append(C((BORE[i],EF-2,225.3),Qp,13.,6.75,n=64))                                                  # round holes under ports 1, 4 and 6
    for _,x in BS:c+=[C((x,-112,308.1),Qp,16.6,7.,n=64),C((x,-112,308.1),Qp,4.2,10.9,n=64),C((x,-107.8,308.1),Qp,1.4,8.3,7.,n=64)]
    for i,x in enumerate(c):                                                                                              # the coolant passage at the rear exhaust corner keeps 4 mm of wall to port 6
        b=x.bounding_box()
        if b[0]>-350 and b[3]<-318 and b[4]<-45 and b[5]>295:
            p=G2['PE'].translate((BORE[5],0,0));g=p
            for d in((4,0,0),(-4,0,0),(0,4,0),(0,-4,0),(0,0,4),(0,0,-4),(-2.9,0,-2.9),(-2.9,0,2.9),(-2.9,-2.9,0),(-2.9,2.9,0)):g=g+p.translate(d)
            c[i]=x-g;print('passage',round(x.volume()),round(c[i].volume()))
    return c
if __name__=='__main__':
    import time;t0=time.time();hh=float(sys.argv[1]) if len(sys.argv)>1 else 1.8
    b,P,lo,h,n=field(hh);print('field',round(time.time()-t0),n,flush=True);m=mesh(b,lo,h,n);m=polish(m,b,lo,h,n);del P;print('mesh',len(m.faces),round(time.time()-t0),flush=True)
    if hh<1.5:m=decimate(m,300000)
    k=man(m)+lattice()+lattice_ex();cc=cuts();print('tools',len(cc),round(time.time()-t0),flush=True)
    for c in cc:
        k=k-c
        if k.status()!=M.Error.NoError:print('bad cut');break
    d=sorted(k.decompose(),key=lambda x:-x.volume());print([round(x.volume()/1e3,2) for x in d[:6]]);t=unman(d[0]);t.export('work/h462_raw.stl');print('head',t.is_watertight,len(t.faces),t.bounds.round(1).tolist(),round(t.volume/1e3),round(time.time()-t0),flush=True)
