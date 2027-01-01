"""camshaft carriers of the S52 after the straightened photo of their soles (p4rec.py, 5 px per mm, 91 mm cylinder spacing), with caps, studs, nuts and head bolts.
Carrier frame: u forward, a across (+ to the spark plugs), b from the sole up to the camshaft; the frame leans 19 degrees with the valves."""
import sys;sys.path[:0]=['project/w/cad3/sheets','work']
from block45 import *
from block45 import C
VT=np.radians(19);CQ,CH=61.5,342.3;SB=40.;UF_=217.8;UB=-348.6;JF=208.8
Sn,Cs=np.sin(VT),np.cos(VT)
def toloc(sd):
    """carrier frame -> engine coordinates"""
    T=np.zeros((3,4));T[0]=(1,0,0,0);T[1]=(0,-sd*Cs,sd*Sn,sd*(CQ-SB*Sn));T[2]=(0,Sn,Cs,CH-SB*Cs);return T
def mv(k,sd):
    T=toloc(sd);return k.transform(T)
def pr(pts,b0,b1,r=1.5,n=5):return prism(sm(pts,r,n),2,b0,b1)
WINS=[97.9-91*i for i in range(5)]
def win(uc,out=-26.8):
    h=[(9.1,26.4),(9.1,17),(8.0,11),(9.0,7.6),(9.3,5.2),(8.6,2.4),(5.4,-.6),(6.6,-5),(9.1,-13)];h=h+[(9.1,out)];return [(uc+x,a) for x,a in h]+[(uc-x,a) for x,a in h[::-1]]
def field(sd,h=.8):
    P,lo,n=grid((UB-8,-41,-3),(UF_+4,33,SB+8),h);u,a,b=P[...,0],P[...,1],P[...,2]
    U=u[:,:,0];A=a[:,:,0]
    # sole plate; rear end follows the last bore
    o=[(UF_,-29.7),(UF_,29.7),(UB+13,29.7),(UB+1,24.6),(UB,23.5),(UB,-20),(UB+10,-29.7)];s=inpoly(U,A,sm(o,2.4)).astype('f4')
    s=smin(s,(np.hypot(U-(BORE[5]-18.5),A)-20.4).astype('f4'),2.)
    f=np.maximum(np.broadcast_to(s[...,None],u.shape),np.maximum(-b,b-6.4))
    # towers of the lifters
    for c in BORE:
        for d in(-18.5,18.5):f=smin(f,np.maximum(np.hypot(u-c-d,a)-20.2,np.maximum(1-b,b-23.)),2.)
        f=smin(f,np.maximum(np.maximum(np.abs(u-c)-19,np.abs(a)-24.),np.maximum(2-b,b-22.)),2.)
        # saddle of the camshaft with its two stud columns
        w=np.maximum(np.maximum(np.abs(u-c)-10.4,np.abs(a)-27.4),np.maximum(4-b,b-SB-2));f=smin(f,w,2.4)
        for e in(22.4,-22.5):f=smin(f,np.maximum(np.hypot(u-c,a-e)-(7.4+.05*(b-20)),np.maximum(1-b,b-SB-2)),2.2)
        # outer wall: two smooth pads beside the stud, leaning out a little
        for d in(-18.6,18.6):
            y=a+31.+.055*(b-6);p=np.maximum(np.abs(u-c-d*1.06)-12.6,np.maximum(6.2-b,b-SB-5));f=smin(f,smax(p,np.maximum(-y,y-4.6),1.6),1.2)
        f=smin(f,np.maximum(np.maximum(np.abs(u-c)-30,np.abs(a+29.4)-1.6),np.maximum(2-b,b-SB-5)),1.6)
        f=smin(f,np.maximum(np.maximum(np.abs(u-c)-30,np.abs(a-26.6)-2.),np.maximum(2-b,b-(SB-9))),1.6)
        # rough boss under the outer stud, fanning out
        f=smin(f,np.maximum(np.hypot(u-c,(a+24)*1.)-(4.+.24*np.clip(b-14,0,30)),np.maximum(14-b,b-SB-2)),2.)
    # frames of the windows
    for i,c in enumerate(WINS):
        f=smin(f,np.maximum(np.maximum(np.abs(u-c)-17,np.abs(a+29.2)-1.7),np.maximum(2-b,b-SB-5)),1.5)
        f=smin(f,np.maximum(np.maximum(np.abs(u-c)-17,np.abs(a-27.6)-1.6),np.maximum(2-b,b-(SB-9))),1.5)
        for e in(10.8,-10.8):f=smin(f,np.maximum(np.maximum(np.abs(u-c-e)-1.7,np.abs(a)-27.5),np.maximum(2-b,b-(SB-12))),1.5)
    # front bridge: first bearing and the frame round the front window
    f=smin(f,np.maximum(np.maximum(np.abs(u-JF)-9.,np.abs(a)-29.2),np.maximum(1-b,b-SB-2)),2.)
    for e,q1 in((-29.2,SB+5),(27.6,SB-9)):f=smin(f,np.maximum(np.maximum(np.abs(u-190)-24,np.abs(a-e)-1.9),np.maximum(2-b,b-q1)),1.5)
    f=smin(f,np.maximum(np.maximum(np.abs(u-179.)-1.9,np.abs(a)-27.5),np.maximum(2-b,b-(SB-12))),1.5)
    # rear end wall
    f=smin(f,np.maximum(np.maximum(np.abs(u-(UB+2.2))-2.2,np.abs(a)-22),np.maximum(2-b,b-(SB-9))),2.)
    # lugs at the front window and beside windows 2, 3 and 5: two small pockets above, an oval one below
    for c in(190.,WINS[1],WINS[2],WINS[4]):
        g=np.maximum(np.maximum(np.abs(u-c)-13.4,np.maximum(-34.6-a,a+27)),np.maximum(5.8-b,b-SB-5))
        g=smin(g,np.maximum(np.maximum(np.abs(u-c)-14.4,np.maximum(-36.2-a,a+27)),np.maximum(20.2-b,b-SB-5)),1.2)
        g=smax(g,-np.maximum(np.maximum(np.abs(np.abs(u-c)-6.2)-4.6,a+31.6),np.maximum(8.6-b,b-18.6)),1.4)
        g=smax(g,-np.maximum(np.hypot(np.maximum(np.abs(u-c)-6.2,0),(b-32.))-5.2,a+30.),1.6);f=smin(f,g,1.4)
    if sd>0:                                                                        # intake side: two notches in the outer edge for the head
        for c in(WINS[0]-1.5,WINS[3]-1.5):
            k=np.hypot(np.maximum(np.abs(u-c)-3,0),a+38.)-(15.2-.36*b);w_=np.maximum(np.maximum(np.abs(u-c)-15,np.abs(a+24.5+.12*b)-3.),np.maximum(-b,b-26));f=smin(f,w_,2.);f=smax(f,-np.maximum(k,b-26),1.5)
    return f.astype('f4'),P,lo,h,n
def cuts(sd):
    c=[M.Manifold.cube((700,200,20)).translate((-420,-100,-20)),M.Manifold.cube((700,128.4,20)).translate((-420,-28.4,SB)),M.Manifold.cube((700,200,20)).translate((-420,-100,SB+5))];Z=(0,0,1);F=(1,0,0)
    for x in BORE:
        for d in(-18.5,18.5):c+=[C((x+d,0,-1),Z,SB+4,16.56,n=96),C((x+d,0,-.01),Z,.55,17.1,16.55,n=96)]
        for d in(-19.2,19.2):c.append(pr([(x+d-8.6,-26.),(x+d+8.6,-26.),(x+d+8.6,24.6),(x+d-8.6,24.6)],22.4,SB+5,2.))
        c.append(pr([(x-10,14.05),(x+10,14.05),(x+10,-14.05),(x-10,-14.05)],SB-.4,SB+5,.3) if 0 else C((x-40,0,SB),F,80,14.05,n=96))
        # as in the photo: long slot from the inner stud, pockets round the bores
        r=1.3;c.append(pr([(x+.6,24.6),(x+.6,20.4),(x-20.2,20.4),(x-20.2,26.),(x+.6,26.)],-1,4.2,1.6))
        pk=lambda P_,z=8.5:c.append(pr(P_,-1,z,1.3))
        pk([(x-30.8,18.7),(x-30.8,26.2),(x-25.9,26.2),(x-25.9,20.6)]);pk([(x+32,19.4),(x+32,26.3),(x+13,26.3),(x+13,21.2),(x+20,20.8),(x+27,20.4)])
        pk([(x+32,-18.7),(x+32,-26.3),(x+13,-26.3),(x+13,-21.),(x+20,-20.8),(x+27,-20.4)]);pk([(x-30.4,-18.9),(x-30.4,-26.3),(x-11.2,-26.3),(x-11.2,-21.),(x-18,-20.8),(x-25,-20.5)])
        c+=[C((x,22.4,-2),Z,60,3.65),C((x,-22.5,-2),Z,60,3.65)]
    for i in(0,3,5):c+=[C((BORE[i],-22.5,-1),Z,13,4.55),C((BORE[i],-22.5,-.01),Z,1.6,5.4,4.5)]
    x=BORE[2];c.append(pr([(x-18,21.6),(x-44.,21.6),(x-44.,25.4),(x-18,25.4)],-1,4.2,1.8))                          # the slot of cylinder 3 runs on past the window
    for i,uc in enumerate(WINS):
        w=win(uc,-22.8 if sd>0 and i in(0,3) else -26.6)
        if i==2:w=[(p,q) for p,q in w if not(q>20)]+[(uc+9.1,19.4),(uc-9.1,19.4)];w=sorted(w,key=lambda p:np.arctan2(p[1]+3,p[0]-uc));w=w[::-1]
        c.append(pr(w,-1,SB+4,1.4))
        dv=np.array((0,Sn,Cs));p=np.array((uc,(18.-SB*Sn)/Cs,0.));c.append(C(p-dv*4,dv,60,9.2,n=64))                    # upright clearance for the head bolt and its socket
    # front window and bridge
    fw=[(197.6,18.8),(191.,18.8),(188.6,20.6),(187.4,24.3),(180.4,24.3),(180.4,14),(181.8,10.5),(180.7,6),(181.8,2),(184.4,-1),(182.6,-6),(180.8,-13),(180.8,-24),(198.2,-24),(198.2,2),(198.4,9)];c.append(pr(fw,-1,SB+4,1.2))
    dv=np.array((0,Sn,Cs));p=np.array((188.9,(18.-SB*Sn)/Cs,0.));c.append(C(p-dv*4,dv,60,9.2,n=64))
    c+=[C((JF,22.6,-2),Z,60,3.65),C((JF,-22.4,-2),Z,60,3.65)]
    c.append(pr([(JF,20.6),(JF,25.2),(191.4,25.2),(191.4,20.8)],-1,4.2,1.8))
    if sd>0:c+=[pr([(202.2,16),(214.8,15.6),(214.8,2.),(202.6,2.)],-1,10,1.6),pr([(202.8,-1.6),(214.8,-1.6),(214.8,-15.4),(202.8,-15.8)],-1,10,1.6)]
    else:c.append(pr([(205.,22),(209.4,22),(209.2,-8.6),(205.,-8.6)],-1,4.2,1.8))
    c+=[C((UB-10,0,SB),F,600,13.6,n=96),C((JF-12,0,SB),F,30,14.05,n=96),C((180.,0,SB),F,19.6,19.,n=96),C((-95,0,SB),F,18,16.6,n=64)]
    return c
def cap(u,front=False):
    """bearing cap with ribs and flat seats for the nuts, carrier frame"""
    w=8.4 if front else 9.4;p=[(-27.4,.08),(27.4,.08),(27.4,10.4),(15.6,10.4),(13.4,12.4),(9.6,17.6),(4.4,19.8),(-4.4,19.8),(-9.6,17.6),(-13.4,12.4),(-15.6,10.4),(-27.4,10.4)]
    k=prism(sm([(a,b) for a,b in p],1.2,5),0,-w,w);z=[]
    for s in(1,-1):k=k-prism(sm([(s*x,y) for x,y in((-9.,15.4),(-6,17.),(6,17.),(9.,15.4),(11.4,11.6),(-11.4,11.6))][::1],1.,4),0,*( (w-2.2,w+3) if s>0 else (-w-3,-w+2.2)))
    for e in(22.4,-22.5):k=k+C((0,e,0.08),(0,0,1),10.4,6.9,n=48)
    k=k-C((-20,0,0),(1,0,0),40,14.05,n=96)
    for e in(22.4,-22.5):k=k-C((0,e,-2),(0,0,1),20,3.7,n=40)-C((0,e,10.),(0,0,1),4,6.6,n=48)
    return (k-C((0,0,14),(0,0,1),8,1.6,n=24)).translate((u,0,SB))
def nut(u,e):
    """flanged nut on its stud"""
    hx=M.CrossSection([[(6.35*np.cos(t),6.35*np.sin(t)) for t in np.arange(6)*np.pi/3+.26]]);k=M.Manifold.extrude(hx,6.4).translate((0,0,1.2))^M.Manifold.revolve(M.CrossSection([[(0,0),(7,0),(7,7),(5.4,7.6),(0,7.6)]]),48)
    k=k+M.Manifold.revolve(M.CrossSection([[(0,0),(7.,0),(7.,.7),(5.8,1.7),(0,1.7)]]),48)+M.Manifold.revolve(M.CrossSection([[(0,-50.),(2.9,-50.),(3.35,-49.4),(3.35,9.6),(2.9,10.4),(0,10.4)]]),40);return k.translate((u,e,SB+10.05))
JU=BORE+[JF]
def bolt(u,q,h):
    """head bolt M10 with outside six-lobe head and washer, engine coordinates, seat at h"""
    t=np.linspace(0,2*np.pi,96,endpoint=False);r=6.6*(.925+.075*np.cos(6*t));st=M.Manifold.extrude(M.CrossSection([np.c_[r*np.cos(t),r*np.sin(t)]]),6.6).translate((0,0,4.2))
    k=M.Manifold.revolve(M.CrossSection([[(0,-108.),(4.2,-108.),(4.95,-107.),(4.95,-72),(4.4,-70),(4.4,2),(6.9,2.45),(6.9,4.3),(6.,4.6),(0,4.6)]]),48)+st-C((0,0,8.2),(0,0,1),5,3.4,n=32);w=C((0,0,0),(0,0,1),2.4,8.6,n=56)-C((0,0,-1),(0,0,1),6,5.3,n=48);return [k.translate((u,q,h)),w.translate((u,q,h))]
if __name__=='__main__':
    hh=float(sys.argv[1]) if len(sys.argv)>1 else 1.;what=sys.argv[2:] or ['carr','small']
    if 'carr' in what:
        for sd,nm in((1,'intake'),(-1,'exhaust')):
            f,P,lo,h,n=field(sd,hh);m=mesh(f,lo,h,n);m=polish(m,f,lo,h,n);del P
            if hh<.85:m=decimate(m,240000)
            k=man(m)
            for x in cuts(sd):
                k=k-x
                if k.status()!=M.Error.NoError:print('bad cut');break
            d=sorted(k.decompose(),key=lambda x:-x.volume());print([round(x.volume()/1e3,2) for x in d[:5]]);t=unman(d[0]);t.export(f'work/carr_{nm}_own.stl');t=unman(mv(d[0],sd));t.invert() if t.volume<0 else None;t.export(f'work/carr_{nm}_loc.stl');print(nm,t.is_watertight,len(t.faces),t.bounds.round(1).tolist(),round(t.volume/1e3),flush=True)
            save(tocar(t),f'bearing-ledge-{nm}',19400,fine=90000)
    if 'small' in what:
        J=[M.Manifold(),M.Manifold(),M.Manifold()]
        for sd in(1,-1):
            for u in JU:
                J[0]+=mv(cap(u,u==JF),sd)
                for e in(22.4,-22.5):J[1]+=mv(nut(u,e),sd)
        for u in BP:
            for q in(43.5,-43.5):
                for k in bolt(u,q,290.):J[2]+=k
        for k,n in zip(J,('camshaft-bearing-caps','camshaft-cap-nuts','cylinder-head-bolts')):
            t=unman(k);t.export(f'work/{n}_loc.stl');print(n,t.is_watertight,len(t.faces),t.body_count,t.bounds.round(1).tolist());save(tocar(t),n,19400,fine=60000)
