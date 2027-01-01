"""1:5 display wheels as glue-together pieces that print flat, without supports. Uses the same spoke face, tread and sizes as wheels.py."""
import sys; from wheels import *
import wheels
S=.2; OUT='project/pk/'
def slab(a,b): return box(a,-500,-500,b,500,500)
def pr(s,name,up,z0):
    # axle to vertical: up=1 keeps the outer side up
    s=s.rotate(V(0,0,0),V(0,1,0),-90 if up else 90); s=s.scale(S); b=s.BoundingBox(); s=s.translate(V(0,0,-b.zmin))
    cq.exporters.export(cq.Workplane(obj=s),OUT+name+'.stl',tolerance=.02,angularTolerance=.12); print(name,s.isValid(),len(s.Solids()),[round(x,1) for x in(b.xlen,b.ylen,b.zlen)])
for k in SZ:
    q=SZ[k]; h=q['rw']/2; o=h+12.7; m=q['et']; pad=m+38; t=min(min(o-24,pad+34),h-22); c=max(m,t-34); rb=218.4; J=235.5
    zero=lambda s:s.translate(V(-q['cx'],-q['y'],-q['z']))
    bar=lathe([(J,-o),(J,-h-8),(rb,-h+9.1),(rb-1.5,-h+20),(198,-h+40),(198,h-58),(rb-3,h-24),(rb,h-9.1),(J,h+8),(J,o),(J-7,o+1.5),(223,o-3),(212,h-3),(209,h-26),(191,h-62),(191,-h+42),(209,-h+16),(212,-h-4),(226,-o)])
    core=lathe([(0,c-20),(193,c-20),(193,h-62),(211,h-26),(214,h-3),(214,o+30),(0,o+30)])           # the spoke face without the old barrel
    w=zero(wheel(k,.78)).intersect(core); face=fuse(w,bar,zero(cap(k))).intersect(slab(c,500))
    face=max(face.Solids(),key=lambda s:s.Volume()); face=fuse(face,cyl((c,0,0),(max(pad-6,c+2.5),0,0),40)) # solid hub behind the cap
    pr(face,f'wheel_{k}_face',1,0); pr(max(bar.intersect(slab(-500,c)).Solids(),key=lambda s:s.Volume()),f'wheel_{k}_barrel',1,0)
    R=q['od']/2; ht=q['tw']/2; s1=R-(R-218)*.45
    T=lathe([(219,-h+9),(236.1,-h-8.1),(236.5,-o+6),(240,-ht+4),(s1,-ht),(R-20,-ht+7),(R-5,-ht+22),(R,-ht+42),(R,ht-42),(R-5,ht-22),(R-20,ht-7),(s1,ht),(240,ht-4),(236.5,o-6),(236.1,h+8.1),(219,h-9)])
    g=[ring((x-5,0,0),(x+5,0,0),R+6,R-4.9) for x in(-ht*.52,-ht*.18,ht*.18,ht*.52)]
    b=box(ht-34,-2.2,R-7,ht+4,2.2,R+8).rotate(V(0,0,0),V(0,0,1),14); n=36
    b2=box(-ht-4,-2.2,R-7,-ht+34,2.2,R+8).rotate(V(0,0,0),V(0,0,1),14)
    T=T.cut(*g); T=T.cut(*[rotx(x,360/n*i,0,0) for i in range(n) for x in(b,b2)])
    pr(T.intersect(slab(0,500)),f'tire_{k}_outer',1,0); pr(T.intersect(slab(-500,0)),f'tire_{k}_inner',0,0)
    D,th,H=(315,28,53) if k=='front' else (312,20,61)
    d=fuse(cyl((m-H,0,0),(m-H+th,0,0),D/2),cyl((m-H,0,0),(m,0,0),85),cyl((m-1,0,0),(c,0,0),50)); pr(d.cut(ring((m-H+th-2.5,0,0),(m-H+th+1,0,0),D/2+1-5,D/2-7)) if 0 else d,f'disc_{k}',1,0)
