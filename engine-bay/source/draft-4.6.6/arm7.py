"""both mount arms of 4.6.6: the modeled shapes of 4.6.5 moved point by point onto the corrected photo cameras, then bosses, holes, seat and flange cut fresh at true size"""
import sys,time
side_=sys.argv[1];h_=float(sys.argv[2]) if len(sys.argv)>2 else 1.
import numpy as np,trimesh,manifold3d as M
from armR import *           # brings armL2 too
import armL3 as armL2,armR as AR
def wm(k,g,ln=3.):
    k=k.refine_to_length(ln);m=k.to_mesh();v=g(np.asarray(m.vert_properties)[:,:3]);t=trimesh.Trimesh(v,np.asarray(m.tri_verts),process=False)
    if t.volume<0:t.invert()
    return man(t)
def frame_cut(SEAT,fx,ox,N,f0,f1,o0,o1,n0,n1):
    b=M.Manifold.cube([f1-f0,o1-o0,n1-n0]).translate([f0,o0,n0]);return b.transform(np.c_[fx,ox,N,SEAT])
def cyl(SEAT,fx,ox,N,f,o,n0,n1,r,r2=None,ns=64): return M.Manifold.cylinder(n1-n0,r,r2 or r,ns).translate([f,o,n0]).transform(np.c_[fx,ox,N,SEAT])
def slot(SEAT,fx,ox,N,half,r,n0,n1,along): 
    a=[cyl(SEAT,fx,ox,N,*( (s*half,0) if along=='f' else (0,s*half)),n0,n1,r) for s in(-1,1)];return M.Manifold.batch_hull(a)
def pick(k,lab=''): d=sorted(k.decompose(),key=lambda q:-q.volume());print(lab,'pieces',[round(q.volume()) for q in d][:5]);return d[0]
t0=time.time()
if side_=='L':
    import mapL as mp;f=mp.build();g=lambda F:mp.mapL(F,f);S=(mp.SEAT,mp.fx,mp.ox,mp.N);K=mp.K;B1=mp.B1;PP=mp.P
    b,inn=armL2.rough();b=wm(pick(b),g);IN=wm(pick(inn),g)
    for (u,h) in B1[1:3]: b=b+(tm(cy(PP(u,3,h),Qd,70,16.,21.))^IN)     # the pockets for the bolt heads keep a closed wall toward the hollow
    LB=[(13.5,11.4,12.5),(9.4,10.9,12.),(9.4,11.4,12.5),(10.2,12.2,13.2),(12.,9.8,10.8)]
    for (u,h),(l,r,r2) in zip(B1,LB): b=b+tm(cy(PP(u,-4,h),Qd,l+4,r2,r))
    t=cast(unman(pick(b)),2.6,1.2,h_);k=man(t)
    for p in armL2.pins(): k=k+wm(tm(p),g,2.)
    H=[cy(PP(u,-8,h),Qd,80,4.5) for u,h in B1[:4]]+[cy(PP(*[B1[4][0],-8,B1[4][1]]),Qd,40,3.4)]
    H+=[cy(PP(u,L_,h),Qd,42,11.2,17) for (u,h),L_ in((B1[1],9.4),(B1[2],9.4))]+[cy(PP(u,L_,h),Qd,42,10.8) for (u,h),L_ in((B1[0],13.5),(B1[3],10.2))]
    for a in('T1','T2'): p=mp.F_(a);q=mp.F_(a+'x');d=(p-q)/np.linalg.norm(p-q);H.append(cy(p-d*25,d,45,3.9))
    a=g(np.array([[44.5,39.5,ZP],[44.5,39.5,ZP+5]]));d=(a[1]-a[0])/np.linalg.norm(a[1]-a[0]);H.append(cy(a[0]-d*10,d,22,4.9))
    k=k-U_(*H)-tm(cy(PP(0,-60,0),Qd,60,300))-frame_cut(*S,-60,60,-45,45,-45,0)-slot(*S,2.6,5.6,-10,30,'f')-cyl(*S,0,0,7.,13,11.8)-cyl(*S,0,4,7.,30,10.)
    k=k+man(unman(M.Manifold()+wm(M.Manifold.batch_boolean([x for x in armL2.letters(0)],M.OpType.Add),g,2.))) if False else k
    LET=wm(M.Manifold.batch_boolean(armL2.letters(0),M.OpType.Add).translate([0,0,-.6]),g,1.5)
else:
    import mapR as mp;f=mp.build();g=lambda F:mp.mapR(F,f);S=(mp.SEAT,mp.fx,mp.ox,mp.N);K=mp.K;PP=AR.P;W,HH=mp.W,mp.H
    b=wm(pick(AR.rough()),g)
    for u in(0,W):
        for h in(0,HH): b=b+tm(cy(PP(u,-13.,h),Qd,13,10.9,10.5))
    t=cast(unman(pick(b)),2.6,1.2,h_);k=man(t)
    H=[cy(PP(u,-60,h),Qd,90,4.6) for u in(0,W) for h in(0,HH)]+[cy(PP(u,-13.,h),-Qd,48,10.1) for u in(0,W) for h in(0,HH)]
    H+=[cy(mp.TAB-[0,0,20],(0,0,1),45,3.8)]
    for f_,o_,z_ in((27,-53,59.3),(54,-53,59.3),(55.5,-101,39.9)):
        a=g(np.array([[f_,o_*KO,z_-4],[f_,o_*KO,z_]]));d=(a[1]-a[0])/np.linalg.norm(a[1]-a[0]);H.append(cy(a[1],d,30,5.))
    k=k-U_(*H)-tm(cy(PP(0,0,0),Qd,70,400))-frame_cut(*S,-24,44,-34,34,-45,1.2)-slot(*S,2.4,5.6,-10,30,'o')-cyl(*S,0,0,7.,30,11.2);LET=None
k=pick(k,'final');t=unman(k);print(t.is_watertight,len(t.faces),round(t.volume),round(time.time()-t0));t.export(f'work/a7{side_}_raw.stl')
t=even(t)
if LET is not None: unman(LET).export('work/a7L_let.stl');k=pick(man(t)+LET);t=unman(k)
print('even',len(t.faces),t.is_watertight,'genus',(2-t.euler_number)//2);t.export(f'work/a7{side_}.stl')
mp_over=('ovL' if side_=='L' else 'ovR')
if side_=='L': mp.over(t.vertices,t.faces,'work/refm/ovL.png')
else:
    from ovphR import over;over(t.vertices,t.faces,np.load('xR.npy'),'work/refm/ovR1.png')
