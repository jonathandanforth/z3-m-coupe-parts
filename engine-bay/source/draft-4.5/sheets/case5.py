"""lower timing case of the S52 after the photo of the bare casting (seen from behind, camera solved on the block's bolt holes and the pan flange holes)
and the head gasket, which shows its top face. Engine coordinates. Also: gasket behind it, bolts, front crankshaft seal."""
import sys,os;sys.path[:0]=['project/w/cad3','project/w/cad3/sheets','work']
import numpy as np,trimesh
from sdfkit import *
from pan5 import tocar
UR=199.8;TOP=211.3;PQ,PH=79.,139.
IN=[(-101,-80),(100,-80),(100,-46),(97,-20),(86,-2),(79,18),(74,40),(63,58),(45,70),(30,81),(21,98),(18.5,125),(18,150),(12,176),(4.5,192),(2.5,204),(2.5,240),(-98,240),(-98,206),(-90,180),(-84,150),(-70,124),(-70,100),(-80,74),(-84,46),(-88,18),(-98,-6),(-101,-34)]
LUG=[(107,-50,228),(88,15,226),(107,77,226),(136,122,250),(137,139,222),(125,169,226),(56,192,258.6),(16,201,258.6),(-98,20,228),(-107,-50,228),(-89,74,226),(-77,109,226),(-94,168,226)]
SEAL=(241.5,250.5,35.05)
def case(h=.9):
    P,lo,n=grid((UR-3,-131,-64),(264,164,224),h);u,q,z=P[...,0],P[...,1],P[...,2];Q2,Z2=q[0],z[0]
    dI=np.broadcast_to(inpoly(Q2,Z2,IN).astype('f4'),u.shape);rp=np.hypot(q-PQ,z-PH)
    up=np.clip((z-168)/30,0,1);up=up*up*(3-2*up);uf=242.6+16.*up                                         # front plane: further forward under the head
    dr=(u-UR)*.035
    w=dI-6.+dr;ring=rp-55.5+dr*.6
    pl=smin(w,ring,7.)
    # block between the pump ring and the head: water duct, outline of the gasket at the top
    tp=np.broadcast_to(inpoly(Q2,Z2,[(28,150),(104,150),(118,172),(121,188),(121,240),(-103,240),(-103,204),(-92,176),(0,176)]).astype('f4'),u.shape)
    back=UR+13.5*np.clip((q-8)/10,0,1);tpu=smax(tp,(back-u)-np.clip(203-z,0,60)*-.45*np.clip((q-8)/10,0,1),3.);tpu=smax(tpu,(np.hypot(np.maximum(q-101,0),np.maximum(u-(uf-20),0))-20),3.);web=smax(np.broadcast_to(inpoly(Q2,Z2,[(20,108),(30,120),(74,98),(96,92),(98,80),(84,62),(62,58),(40,74)]).astype('f4'),u.shape),212-u,2.);pl=smin(smin(pl,web,5.),tpu,8.)
    A=smax(smax(pl,u-uf,4.5),UR-u,.6);A=np.maximum(A,z-TOP)
    A=smin(A,smax(rp-57.,np.maximum(u-249.,UR-u),2.),3.)                                              # pump seat stands 3 mm proud
    A=np.maximum(A,z-TOP)
    for a,b,e in LUG:A=smin(A,np.maximum(np.hypot(q-a,z-b)-9.4,np.maximum(UR-u,u-e)),3.)
    for an in np.radians((-52,38,128,218)):A=smin(A,np.maximum(np.hypot(q-PQ-52.5*np.cos(an),z-PH-52.5*np.sin(an))-8.6,np.maximum(206-u,u-249.)),3.)
    A=smin(A,np.maximum(np.hypot(np.maximum(np.abs((q-102)*.45-(z-86)*-.89)*0+np.hypot(q-np.clip(q,99,107),z-(77+(107-np.clip(q,99,107))*1.9))-8.,-9),0)+np.minimum(np.hypot(q-np.clip(q,99,107),z-(77+(107-np.clip(q,99,107))*1.9))-8.,0),np.maximum(UR+1-u,u-226)),3.)
    # flange to the oil pan
    fl=np.maximum(np.broadcast_to(inpoly(Q2,Z2,[(-119,-70),(119,-70),(119,-52),(-119,-52)]).astype('f4'),u.shape),np.maximum(UR-u,u-243.5));aq=np.abs(q);fl=np.maximum(fl,np.where((aq>104)&(u>228.5),np.hypot(aq-104,u-228.5)-15.,-1e3));A=smin(A,fl,4.)
    # seal boss with its ribs, ribs under it, chain bulge pad with two threads, tensioner boss, bosses for the pan screws
    rs=np.hypot(q,z);A=smin(A,smax(rs-45.,np.maximum(u-257.5,236-u),2.5),4.)
    for a in np.radians((200,232,264,296,328)):
        c,s=np.cos(a),np.sin(a);t=q*c+z*s;e=np.abs(-q*s+z*c);A=smin(A,np.maximum(np.maximum(e-1.8,np.maximum(38-t,t-57)),np.maximum(u-249-(57-t)*.4,238-u)),2.)
    pad=np.maximum(np.broadcast_to(inpoly(Q2,Z2,[(-62,86),(-26,104),(-22,122),(-38,134),(-66,122),(-70,100)]).astype('f4'),u.shape)-1.5,np.maximum(u-250,238-u));A=smin(A,pad,3.)
    A=smin(A,cyl(P,(231,-93,136),(0,-.98,-.2),18.5,-24,6.5,1.5),4.)
    # hollow: chain room, pump bore, water duct
    I=np.maximum(dI,u-238.4-np.where(z>168,1,0)*0-6.3*up);I=smax(dI,u-(238.4+6.4*up),3.5);I=np.maximum(I,-(z+52-np.where(u<221.5,40,0)) if 0 else -1e3)
    A=smax(A,-np.maximum(I,-z-51.8),1.)
    op=np.maximum(np.maximum(np.abs(q)-99,u-221.5),z+45);A=np.maximum(A,-op)                                   # open to the pan behind the flange
    duct=smin(np.broadcast_to(inpoly(Q2,Z2,[(70,240),(113,240),(113,206),(110,186),(104,168),(98,150),(72,158),(69,190)]).astype('f4'),u.shape),rp-44.,4.);duct=smax(duct,np.maximum(217.-u-np.clip(196-z,0,30)*.5,u-246.5),4.);duct=np.maximum(duct,150-z);A=smax(A,-duct,1.)
    # socket of the coolant pipe
    s=smin(seg(P,(207.5+18,112,201),(236,110,198),18.5,17.5),seg(P,(236,110,198),(232,100,176),15.),5.);s=np.maximum(smin(s,np.maximum(np.hypot(q-112,z-201)-18.6,np.maximum(207-u,u-232)),3.),207-u);s=np.maximum(s,z-(TOP+1e3));sk=np.maximum(s,z-TOP) if 0 else s
    A=smin(A,sk,4.);A=np.maximum(A,-np.maximum(np.hypot(q-112,z-201)-15.15,u-229.));A=np.maximum(A,-seg(P,(226,112,200),(230,96,172),11.5))
    A=np.maximum(A,-(rp-49.))
    # posts for the front pan screws, seen inside
    for b in(-83,-21,41,104):A=smin(A,np.maximum(np.hypot(u-234,q-b)-7.6,np.maximum(-60.4-z,z+36)),3.)
    A=np.maximum(A,-(z+60.2))
    A=np.maximum(A,z-TOP) if 0 else np.where(np.hypot(q-112,z-201)<22,A,np.maximum(A,z-TOP))
    t=polish(mesh(A,lo,h,n),A,lo,h,n);k=man(t);C=lambda a,b,c,r,L:M.Manifold.cylinder(L,r,r,48).rotate((0,90,0)).translate((a,b,c))
    for a,b,e in LUG:
        if (a,b)!=(137,139):k=k-C(190,a,b,3.4,80)
    k=k-C(190,137,139,4.,26)-C(SEAL[0],0,0,SEAL[2],30)-C(230,0,0,29.,40)
    for an in np.radians((-52,38,128,218)):k=k-C(229,PQ+52.5*np.cos(an),PH+52.5*np.sin(an),3.3,40)
    for b in(-83,-21,41,104):k=k-M.Manifold.cylinder(19,2.6,2.6,32).translate((234,b,-61))
    for a,b in((-34,122),(-56,102)):k=k-C(241,a,b,3.,12)
    for a in(0,1):k=k-man(trimesh.creation.cylinder(9.8,60,sections=64,transform=trimesh.geometry.align_vectors((0,0,1),(0,-.98,-.2))).apply_translation((231,-93-.0,136)))if a==0 else k
    return big(unman(k))
def gasket(t):
    """thin gasket behind the case, cut from the case's own rear face"""
    R=np.array([[0,0,1.,0],[1,0,0,0],[0,1,0,0]]).T[:3,:3]
    k=man(t);rot=np.array([[0,1,0,0],[0,0,1,0],[1,0,0,0.]]);z=k.transform(rot);c=z.slice(UR+.25);c=c.offset(-.25,M.JoinType.Round);k2=M.Manifold.extrude(c,.38).translate((0,0,199.41));inv=np.array([[0,0,1,0],[1,0,0,0],[0,1,0,0.]]);return big(unman(k2.transform(inv).simplify(.01)))
if __name__=='__main__':
    from pump5 import hexbolt,many
    t=case(float(sys.argv[1]) if len(sys.argv)>1 else .9);print('case',t.is_watertight,len(t.faces),t.bounds.round(1).tolist(),round(t.volume/1e3,1));t.export('work/lo_lower-timing-case.stl')
    if len(sys.argv)>2:
        save(tocar(t),'lower-timing-case',19400,fine=90000);g=gasket(t);print('gasket',g.is_watertight,round(g.volume/1e3,2));g.export('work/lo_lower-timing-case-gasket.stl');save(tocar(g),'lower-timing-case-gasket',12000,fine=20000)
        many([hexbolt((e+.05,a,b),(1,0,0),e-199.4+17) for a,b,e in LUG if (a,b)!=(137,139)],'lower-timing-case-bolts',16000)
        import cadquery as cq
        # seal moved to its seat; hub shortened behind and bored for the crankshaft's nose; pump flange moved to the pump seat
        def lo(n):
            import os;f=f'project/w/d3/stl/{n}.stl';m=trimesh.load(f);from ef2 import W,Fw,Q,H;m.vertices=(m.vertices-W(0.,0,0))@np.c_[Fw,Q,H];m.invert() if m.volume<0 else None;return m
        m=lo('crank-seal-front');m.vertices[:,0]+=241.7-m.bounds[0][0];m.export('work/lo_crank-seal-front.stl');save(tocar(m),'crank-seal-front',12000,fine=30000)
        C=lambda u0,r,L:M.Manifold.cylinder(L,r,r,96).rotate((0,90,0)).translate((u0,0,0))
        k=man(lo('crank-hub'))-C(200,60,45.4)-C(200,18.6,72.6);m=big(unman(k));m.export('work/lo_crank-hub.stl');save(tocar(m),'crank-hub',12000,fine=30000)
        m=lo('water-pump');Cw=lambda u0,r_,L,a=PQ,b=PH:M.Manifold.cylinder(L,r_,r_,96).rotate((0,90,0)).translate((u0,a,b));m.vertices[:,0]=np.interp(m.vertices[:,0],[160,234.4,243.6,270,340],[174.9,249.3,258.,270.2,340.2]);kk=man(m)+(Cw(249.35,56.,7.)-Cw(249,43.,8.))+(Cw(236,48.6,14)-Cw(230,44.6,21));
        for an in np.radians((-52,38,128,218)):kk=kk+Cw(249.35,8.6,7.,PQ+52.5*np.cos(an),PH+52.5*np.sin(an))-Cw(240,3.4,40,PQ+52.5*np.cos(an),PH+52.5*np.sin(an))
        m=big(unman(kk));m.export('work/lo_water-pump.stl');save(tocar(m),'water-pump',16000,fine=40000)
        m=lo('water-pump-nuts');P=[]
        for b in m.split():
            c=b.bounds.mean(0);d=c[1:]-(79,139);an=np.radians(min((-52,38,128,218),key=lambda q:abs((np.degrees(np.arctan2(d[1],d[0]))-47-q+180)%360-180)));b.apply_translation(np.r_[14.8,np.array((np.cos(an),np.sin(an)))*52.5-d]);P.append(b)
        m=trimesh.util.concatenate(P);m.export('work/lo_water-pump-nuts.stl');save(tocar(m),'water-pump-nuts',12000,fine=20000) if 0 else tocar(m).export('work/n45/water-pump-nuts.stl');tocar(m).export('work/n45/fine/water-pump-nuts.stl')
