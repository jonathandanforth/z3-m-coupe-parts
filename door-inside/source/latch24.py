# door latch of draft 2.4, drawn in the car's final coordinates; runs after move20.py. Mouth and claw from two photos (source/lt.py), pin and wedge from the car model's door-post files.
import sys;sys.path[:0]=['work/w/src'];import cadquery as cq,numpy as np,trimesh,json,math
V=cq.Vector; O='work/w/out/'
S=trimesh.load(O+'stl/door_shell.stl')
def wall(x,z): l,_,_=S.ray.intersects_location([[x,1876.,z]],[[0,1.,0]],multiple_hits=True); return l[l[:,1]>1893][:,1].min()
Q=[(x,z) for x in(684,696,708,720,730) for z in(533,540,546,592,598)]; W_=np.array([wall(*q) for q in Q]); A=np.c_[np.ones(len(Q)),[q[0]-704 for q in Q],[q[1]-570 for q in Q]]
c=np.linalg.lstsq(A,W_,rcond=None)[0]; c[0]+=(W_-A@c).min()-.05; print('plate plane',c.round(3),'gap to the wall up to',(W_-A@c).max().round(1))
Y0=lambda x,z:c[0]+c[1]*(x-704)+c[2]*(z-570)
n=V(-c[1],1,-c[2]).normalized(); PL=cq.Plane(origin=(704,c[0],570),xDir=(1,c[1],0),normal=n.toTuple())
ux=PL.xDir; uy=PL.yDir
loc=lambda x,z:(lambda d:(d.dot(ux),d.dot(uy)))(V(x,Y0(x,z),z)-V(704,c[0],570))
poly=lambda P,off,h:cq.Workplane(PL).workplane(offset=off).polyline([loc(*p) for p in P]).close().extrude(h)
cyl=lambda x,z,r,off,h:cq.Workplane(PL).workplane(offset=off).center(*loc(x,z)).circle(r).extrude(h)
def mouth(e,y0,y1):    # opening for wedge, boss and pin: floor climbs with the wedge, round end at the pin
    P=[(655,552.6-e),(679,552.6-e),(713,563.-e),(713,587.+e),(655,587.+e)]
    f=lambda w:cq.Workplane('XZ',origin=(0,y1,0))
    return f(0).polyline(P).close().extrude(y1-y0).union(f(0).center(711.5,575.4).circle(12.2+e).extrude(y1-y0))
M=mouth(0,1881.,1935)
plate=poly([(675,531),(733,531),(733,603),(675,603)],-3.,3.).edges('|Z' if False else '<X or >X').fillet(.6) if False else poly([(675,531),(733,531),(733,603),(675,603)],-3.,3.)
plate=plate.cut(mouth(.4,1880,1935))
SCR=[(703,534.5),(703,596.5),(683,597.5)]
for q in SCR: plate=plate.cut(cyl(*q,3.05,-5,8))
CT=-8.4; CB=-3.2                                   # the claw's slot, straight behind the plate
body=poly([(676.5,533),(731.5,533),(731.5,600.5),(676.5,600.5)],-35.,32.)
body=body.edges(cq.selectors.ParallelDirSelector(n)).fillet(3.).cut(M)
PV=(727.,588.2)
import shapely.geometry as sg
def arm(off,h,g,deg):
    R=math.radians(deg); pts=[(0,6.),(-20,3.3),(-43,3.1),(-48.5,5.2),(-49.6,2.),(-49.2,-3.1),(-44,-3.3),(-20,-3.1),(0,-6.)]
    s=sg.Polygon(pts).union(sg.Point(0,0).buffer(6.,64)).buffer(g,16); s=s.simplify(.02)
    P=[(PV[0]+x*math.cos(R)-z*math.sin(R),PV[1]+x*math.sin(R)+z*math.cos(R)) for x,z in list(s.exterior.coords)[:-1]]; return poly(P,off,h)
OPEN=33.5
body=body.cut(arm(CT-.3,CB-CT+.8,.5,0))
for d in(8,16,24,OPEN): body=body.cut(arm(CT-.3,CB-CT+.8,.5,d))
body=body.cut(cyl(*PV,3.1,-30,40))
for q in SCR: body=body.cut(cyl(*q,3.2,-14,14))
pivot=cyl(*PV,3.,-33,33.6).union(cyl(*PV,5.,0.,1.2)) ; pivot=cyl(*PV,3.,-33,32.9)
# levers and cover on the cabin side of the case: not seen in any photo, kept plain
cover=poly([(679,536),(729,536),(729,551),(679,551)],-37.,2.).union(poly([(690,589),(729,589),(729,598),(690,598)],-37.,2.))
claw=arm(CT,CB-CT-.3,0,0).cut(cyl(*PV,3.1,-30,40)).edges(cq.selectors.ParallelDirSelector(n)).fillet(.5) if False else arm(CT,CB-CT-.3,0,0).cut(cyl(*PV,3.1,-30,40))
L=[plate.val(),body.val(),cover.val(),pivot.val()]; 
solids=[k for p in L for k in p.Solids()]; lat=cq.Compound.makeCompound(solids); print('latch',len(solids),all(k.isValid() for k in solids),[round(k.Volume()/1e3,2) for k in solids],'claw',claw.val().isValid(),len(claw.val().Solids()),round(claw.val().Volume()/1e3,2))
for nm,sh in(('door_latch',lat),('door_latch_claw',claw.val())):
    cq.exporters.export(cq.Workplane(sh),O+f'step/{nm}.step'); P=[]
    for k in sh.Solids(): v,f=k.tessellate(.04,.15); P.append(trimesh.Trimesh([p.toTuple() for p in v],f))
    m=trimesh.util.concatenate(P); m.export(O+f'stl/{nm}.stl'); print(nm,m.is_watertight,len(m.faces),m.bounds.round(1).tolist())
pv=(PV[0],Y0(*PV),PV[1]); json.dump(dict(pivot=pv,axis=n.toTuple(),open=OPEN),open('work/w/out/claw.json','w')); print('claw pivot',np.round(pv,2),'axis',np.round(n.toTuple(),5))
