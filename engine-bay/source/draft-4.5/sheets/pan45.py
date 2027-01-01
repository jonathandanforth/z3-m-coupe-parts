"""oil pan of the S52 after two photos from below (cameras solved on the axle carrier, X-brace and control arm brackets, 3 and 2 mm):
the deep part is not under the middle of the engine but reaches 14 cm past the block on the car's left, its cooling fins run lengthwise."""
import sys;sys.path[:0]=['project/w/cad3','project/w/cad3/sheets','project/w/s2','work']
import numpy as np,trimesh,os
OUT='work/n45/'
def shallow():
    import p3_zc,cadquery as cq
    s=open('project/w/cad3/p3_zc.py').read();i=s.index("@part('oil-pan','Oil pan'");i=s.index('def _():',i);j=s.index("\n@part('oil-drain-plug'",i);s=s[i:j].replace('def _():','def pan():',1)
    a=s.index('    d=sec(deep');b=s.index('    ad=[]');s=s[:a]+s[b:]
    a=s.index('    for i in range(20):u=-284');b=s.index('    for i in range(6):u=-20');s=s[:a]+s[b:]
    a=s.index('    for a,z in(((92,-534)');b=s.index('    ad.append(bpr([(10,-118)');s=s[:a]+s[b:]
    a=s.index(',sec([(p[0]+(4.5 if p[0]<150');b=s.index(']\n    ct.append(bpr([(-95,-70)');s=s[:a]+s[b:]
    a=s.index('    ct.append(cyl(np.array(EP(-240,150,rear-8))');b=s.index('    b=scut(b,*ct');s=s[:a]+s[b:]
    # FRONT45: front part after the photo from below of the dark red car: no ribs across, two lengthwise steps, a wide round left corner, a cast boss
    a=s.index('    def shape(f,o=0):');b=s.index('    fr_=-519.');s=s[:a]+'''    def shape(f,o=0):
        a=np.array(R0);l=np.array(Lf);X=lambda x:x+140.;W_=lambda z:z-764.6+o*(1 if o<=5 else 1)
        return ([tuple(a)] if o==0 else [(X(-34)+o*2,W_(259)+.0)])+[tuple(l-(o,0)),(X(119)-o,W_(296)),(X(119)-o,W_(268)),(X(113)-o*.8,W_(254)),(X(101)-o*.4,W_(246.5)),(X(88),W_(244)),(X(48),W_(244)),(X(42)-o*.2,W_(252)),(X(9),W_(253)),(X(4)-o*.2,W_(259))]+([(X(-16),W_(258.6)),v(-70,-74),v(-103.5,-69)] if o==0 else [])
'''+s[b:]
    a=s.index('    for i in range(6):u=-20');b=s.index('    # flange to the gearbox');s=s[:a]+s[b:]
    s=s.replace('    ad.append(bpr([(10,-118),(14,-137)','    ad.append(None) if 0 else ad.append(bpr([(10,-118),(14,-137)')
    a=s.index("    ad.append(None) if 0 else");b=s.index('\n',a);s=s[:a]+'''    bz=lambda x,y,r,z0,z1:cq.Workplane('XY').circle(r).extrude(z1-z0).translate((x,y,z0))
    bs=cq.Workplane('XY').box(40,40,60,centered=False).translate((-13.5,-180,200));bo=cut(bz(-29,-163,17.5,241,275),bs);bo=bo.edges('<Z').fillet(3.);blk=cq.Workplane('XY').box(20,21,22,centered=False).translate((-15.5,-168,252)).edges('|Z').fillet(2.)
    ad+=[untilt(bo),untilt(blk)]'''+s[b:]
    a=s.index('    ct.append(bpr([(-95,-70)');b=s.index('\n',a);L=s[a:b];s=s[:a]+L.split(';ct.append(bpr([(16,-132)')[0].replace('(-95,-70)','(-60,-70)').replace('(-95,-55)','(-60,-55)')+s[b:]
    def untilt(w):
        k=np.degrees(np.radians(4-2.27));return w.translate((0,3.,.7)).translate((0,-75.,-690.)).rotate((0,0,0),(1,0,0),-k).translate((0,75.,690.))
    p3_zc.untilt=untilt
    g=vars(p3_zc).copy();exec(s,g);w=g['pan']();cq.exporters.export(w,'work/pan_shallow.stl',tolerance=.06,angularTolerance=.12);m=trimesh.load('work/pan_shallow.stl');print('shallow',m.bounds.round(0).tolist(),len(m.faces),w.val().isValid(),round(w.val().Volume()/1e3,1))
from sdfkit import *
Z0=184.;SK=float(__import__('os').environ.get('SK','0'))
def u(X,Y,z=Z0):
    from tri2 import ray
    U=np.load('work/camun.npy');d=ray(U,(440+X/3,80+Y/3),1466,1100);t=(z-U[6])/d[2];return tuple((U[4:7]+t*d)[:2])
def tilt(m):
    from p3_zu import VPT
    m.vertices=np.array([VPT(q) for q in m.vertices]);return m
def main(h=1.15):
    FL=[u(*p) for p in((1029,1123),(1003,1187),(1001,1256),(1011,1324),(985,1376),(1008,1418),(1157,1424),(1401,1427),(1404,1384),(1496,1363),(1489,1244),(1603,1239),(1612,1160),(1624,1076),(1500,1072),(1166,1078))]
    FR=[u(*p) for p in((1624,1076),(1622,1041),(1569,966),(1380,966),(1100,966),(1166,1078),(1500,1072))]
    for n,p in(('floor',FL),('front face',FR)):print(n,[(round(a),round(b)) for a,b in p])
    np.save('work/panfloor.npy',np.array(FL))
    P,lo,n=grid((-92,96,172),(272,408,338),h);x,y,z=P[...,0],P[...,1],P[...,2];X,Y=x[...,0],y[...,0]
    e=inpoly(X,Y,FL);yf=u(1300,1075)[1]
    # lowest surface over the plan: floor, sloping face in front of it, sloping side toward the engine's right flange
    front=np.clip(yf-Y,0,None)*.42;right=np.clip(-4-X,0,None)*.52
    zl=Z0+3+np.hypot(front,right)
    # outline of the whole deep part
    W=[(-70,100),(110,100),(180,118),FR[2],FR[1],FL[-4],FL[-5],(262,FL[11][1]+2),(232,FL[10][1]+10),(232,FL[9][1]+4),(200,FL[8][1]+6),(196,FL[7][1]+2),(100,FL[6][1]+3),(-2,FL[5][1]+3),(-46,398),(-70,398)]
    o=inpoly(X,Y,W);top=np.where(X<108,400,322-(X-108)*.50)
    # flank: 6 degrees of draft
    body=smax(o[...,None]+(z-Z0)*-.07+.0,(zl[...,None]-z),7.);body=smax(body,(z-top[...,None]),6.)
    rf=(z-(222+(X[...,None]+70)*.62));body=smax(body,rf,3.)                                               # stays below the flange, which leans with the engine
    # cooling fins: lengthwise, 10.6 mm apart, on the floor and round its front edge
    fe=inpoly(X,Y,FL);pit=10.6;ph=np.abs(((X-(Y-240)*SK+3)%pit)-pit/2);fm=np.clip((-fe-3.)/5.,0,1);ys=np.clip((Y-yf+2)/7,0,1);dr=np.hypot(X-u(1415,1290)[0],Y-u(1415,1290)[1]);flat=np.clip((dr-15)/4,0,1);rr=(X>u(1487,1300)[0]-14)&(Y>u(1487,1250)[1]-2)&(X>178);fm=np.where(rr,0,fm)*flat*ys
    prof=np.clip((ph-1.6)/2.2,0,1);prof=prof*prof*(3-2*prof);rear=(Y>u(1300,1352)[1])&(X>88);w2=np.abs(((X-(Y-240)*SK+3)%(2*pit))-pit);prof2=np.clip((w2-3.4)/2.4,0,1);prof=np.where(rear,prof2,prof)
    body=np.maximum(body,(Z0-3.+9.*(prof*fm)[...,None]+np.where(fm>.0,0,3.)[...,None]*0)-z+np.hypot(front,right)[...,None]*1.0) if 0 else np.minimum(body,1e3)
    # fins stand 5 mm below the floor
    fin=np.maximum(np.maximum((fe+3.)[...,None],(Z0-3.+8.*prof+(1-ys)*8.)[...,None]-z),z-(Z0+9));fin=np.maximum(fin,np.where(fm>0,-1e3,1e3)[...,None]);body=smin(body,fin,.8)
    side=np.maximum(np.maximum((np.abs(((Y-yf)%14.)-7.)-2.)[...,None],np.abs(x-258)-9),np.maximum(z-(top-9)[...,None],(Z0+6)-z));side=np.maximum(side,np.where((Y>yf+4)&(Y<FL[11][1]-4),-1e3,1e3)[...,None]) # no fins on the outer flank: smooth in the photo
    # drain plug boss and a lug on the engine's right side
    dx,dy=u(1415,1290);bo=np.maximum(np.hypot(x-dx,y-dy)-14.,np.maximum(Z0-3.5-z,z-Z0-12));body=smin(body,bo,2.)
    lx,ly=u(978,1185);bo=np.maximum(np.hypot(x-lx,y-ly)-11.,np.maximum((Z0+4)-z,z-Z0-30));body=smin(body,bo,3.)
    for a,b in(((-72,205),(-8,262)),((-72,300),(-6,352)),((-70,360),(-20,392))):                                                    # stiffening ribs up to the flange
        t=np.clip(((X-a[0])*(b[0]-a[0])+(Y-a[1])*(b[1]-a[1]))/((b[0]-a[0])**2+(b[1]-a[1])**2),0,1);r=np.hypot(X-a[0]-t*(b[0]-a[0]),Y-a[1]-t*(b[1]-a[1]));rb=smax(np.broadcast_to((r-3.6)[...,None],z.shape),zl[...,None]-8.5-z,3.);rb=np.maximum(np.maximum(rb,z-zl[...,None]-10),np.maximum(rf+2,o[...,None]-2));body=smin(body,rb,3.)
    outer=man(polish(mesh(body,lo,h,n),body,lo,h,n))
    inn=smax(smax(o[...,None]-(z-Z0)*.07+5.2,(zl[...,None]+7.2-z),6.),z-(top-5.2)[...,None],5.);inn=np.maximum(inn,rf*0+(z-(216+(X[...,None]+70)*.62)) if 0 else z-(226+(X[...,None]+70)*.62))
    dr_=np.maximum(np.hypot(x-dx,y-dy)-5.6,170-z);
    inner=man(mesh(inn,lo,h,n));S=man(tilt(trimesh.load('work/pan_shallow.stl')))-M.Manifold.cube((400,60,60)).translate((-200,380,132.))
    k=(S+outer)-inner;k=k-M.Manifold.cylinder(40,5.6,5.6,48).translate((dx,dy,165.));k=k-M.Manifold.cylinder(6,9.8,9.8,48).translate((dx,dy,Z0-3.5-6+1.2))
    D='project/w/d3/stl/'
    for n in('engine-block','oil-deflector','crank-seal-cover-bolts'):
        q=man(trimesh.load(D+n+'.stl'))
        if q.volume()>0:k=k-q
        else:print('no cut',n)
    t=big(unman(k));print('pan',t.is_watertight,t.bounds.round(0).tolist(),len(t.faces),round(t.volume/1e3,1),'drain',round(dx,1),round(dy,1));t.export('work/pan_raw.stl');save(t,'oil-pan',19000,fine=90000);np.save('work/drain.npy',np.array((dx,dy,Z0-3.5+1.2)))
if __name__=='__main__':
    if not os.path.exists('work/pan_shallow.stl') or 's' in sys.argv[1:]:shallow()
    main(float(sys.argv[2]) if len(sys.argv)>2 else 1.15)
