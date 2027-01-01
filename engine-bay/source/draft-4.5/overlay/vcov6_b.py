"""valve cover: two rounded lobes over the timing chains (photo 2, lip measured on the sealing face at h 352), kept under the plastic front cover. Joined to the scanned cover."""
import sys,os;sys.path[:0]=['project/w/cad3','project/w/cad3/sheets','work']
import numpy as np,trimesh
from sdfkit import *
from pan5 import tocar
B0=351.9
# outside outline across the engine (q,h), from the scanned cover's front part
CS=[(-127,300),(-127,384),(-124,395),(-115,405.5),(-100,414.5),(-84,421.5),(-67,428),(-50,433),(-36,435),(-20,436.3),(10,436.3),(38,434.3),(54,431.5),(84,421.5),(100,415.5),(113,409.5),(122,401),(129,387),(130.5,370),(130.5,300)]
EX=[(150,300),(294,300),(294.3,356),(292,371),(285,382.5),(275.5,393),(266,403.5),(256,413),(244,421),(230,425.5),(150,427)]        # exhaust lobe, side view (u,h)
IN=[(150,300),(322,300),(322.5,356),(321,372),(316.5,386),(309.5,399),(298.5,411),(285,420),(268,426.5),(240,430),(150,431)]     # intake lobe
PL=[(150,-1),(262,-1),(290,0),(306,6),(317,17),(323.5,30),(324.5,62),(321.5,78),(311,96),(300,109),(288,120),(275,128),(262,132),(150,132)]   # intake lobe in plan (u,q)
LIP=[(170,-133),(284,-133),(296,-131),(298,-125),(298,-24),(301,-15),(314,2),(324,16),(327.5,28),(328,62),(325,80),(316,99),(304,114),(290,127),(276,137),(262,140),(170,140)]
def lobes(h=1.):
    P,lo,n=grid((172,-140,B0-3),(332,146,440),h);u,q,z=P[...,0],P[...,1],P[...,2]
    cs=np.broadcast_to(inpoly(q[0],z[0],CS).astype('f4'),u.shape)
    ex=np.broadcast_to(inpoly(u[:,0],z[:,0],EX).astype('f4')[:,None],u.shape);en=np.broadcast_to(inpoly(u[:,0],z[:,0],IN).astype('f4')[:,None],u.shape);pl=np.broadcast_to(inpoly(u[:,:,0],q[:,:,0],PL).astype('f4')[...,None],u.shape)
    E=smax(cs,ex,14.);side=smax(np.broadcast_to(np.maximum(cs,-99),u.shape),en,14.);I=smax(side,pl-(z-352)*0,16.)
    # the intake lobe is a dome of its own: round its left flank too
    A=smin(E,I,7.)
    # bolt pillar low at the front corner beside the lobe
    A=smin(A,np.maximum(np.hypot(u-265.7,q-134)-10.5,z-368.6),5.)
    lip=np.maximum(np.broadcast_to(inpoly(u[:,:,0],q[:,:,0],LIP).astype('f4')[...,None],u.shape),z-(B0+9.5));A=smin(A,smax(lip,lip-1,1.),3.)
    inn=smax(A+3.6,(z-(B0+300)),1.);inn=np.maximum(smin(E,I,7.)+3.6,-(np.hypot(u-265.7,q-134)-9.5))
    A=smax(A,-inn,.8);A=np.maximum(A,B0-z);A=np.maximum(A,188.3-u)
    k=man(polish(mesh(A,lo,h,n),A,lo,h,n));k=k-M.Manifold.cylinder(40,3.4,3.4,32).translate((265.7,134,340))
    return unman(k)
if __name__=='__main__':
    h=float(sys.argv[1]);f='work/vc_old.stl'
    if not os.path.exists(f):import shutil;shutil.copyfile('work/lo_valve-cover.stl',f)
    t=lobes(h);print('lobes',t.is_watertight,len(t.split()),t.bounds.round(1).tolist());o=trimesh.load(f);o.vertices[:,0]=np.interp(o.vertices[:,0],[-326,-319.5,-318,400],[-380,-373.5,-318,400])
    k=man(o)+man(big(t));o0=man(trimesh.load(f))
    # the bolt places repeat along both sides (head's threads: u 167, -15, -196, -363 in photo 1)
    cut=lambda u,qa,qb:o0^M.Manifold.cube((29,qb-qa,80)).translate((u-14.5,qa,361))
    k=k+cut(-197.8,116,150).translate((-165.2,0,0))
    for u in(-13.8,-197.8,-363):k=k+cut(169.3,-150,-121).translate((u-169.3,0,0))
    k=k+M.Manifold.cube((4.6,222,26)).translate((-379.9,-110,351.9))
    if len(sys.argv)>2:
        import glob;bf='work/vcb_old.stl'
        if not os.path.exists(bf):import shutil;shutil.copyfile('work/lo_valve-cover-bolts.stl',bf)
        bs=sorted(trimesh.load(bf).split(),key=lambda b:(b.bounds.mean(0)[1]>0,b.bounds.mean(0)[0]));ex=bs[0];it=bs[1];L=list(bs)
        for u in(-13.8,-197.8,-363):c=ex.copy();c.apply_translation((u-169.3,0,0));L.append(c)
        c=it.copy();c.apply_translation((-165.2,0,0));L.append(c);b=trimesh.util.concatenate(L);print('bolts',len(L),len(b.faces),b.is_watertight);b.export('work/lo_valve-cover-bolts.stl');save(tocar(b),'valve-cover-bolts',16000,fine=40000) if 0 else (tocar(b).export('work/n45/valve-cover-bolts.stl'),tocar(b).export('work/n45/fine/valve-cover-bolts.stl'))
    m=big(unman(k));print('cover',m.is_watertight,len(m.faces),m.bounds.round(1).tolist(),round(m.volume/1e3,1));m.export('work/lo_valve-cover.stl')
    if len(sys.argv)>2:save(tocar(m),'valve-cover',19500,fine=110000)
