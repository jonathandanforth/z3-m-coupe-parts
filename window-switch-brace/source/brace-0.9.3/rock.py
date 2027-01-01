import sys;sys.path.insert(0,'project/work2/31bc1967/gen')
from toler import *
ang=np.degrees(np.arctan2(5.7-3.73,18));print('rocking angle %.1f deg each way, if 5.7 mm is the biggest gap at the raised end'%ang)
cap=box((-9.25,-18,-6),(9.25,18,0));body=box((-9.42,-17.4,-24.63),(9.42,17.4,-10.87))+box((-5.3,-18.45,-10.92),(5.3,18.45,-9.73))
P=trimesh.load(X+'v_brace_both.stl');both=br['brace_both']
for pz in(-2,-5,-8):
    g=[];h=[];b=[]
    for s in(-1,1):
        for f in np.linspace(.2,1,5):
            c=cap.translate([0,0,-pz]).rotate([s*f*ang,0,0]).translate([0,0,pz]);g.append(c.min_gap(both,8));h.append(c.min_gap(T,8));b.append(c.min_gap(body,8))
    print('pivot',pz,'cap to new walls %.2f'%min(g),'cap to trim hole %.2f'%min(h),'cap to lip %.2f'%min(b))
# 0.9, the version the owner was told not to print, through the same check
o=trimesh.load('work/w/pr10/out/brace-passenger-new-rear-wall.stl');v=o.vertices;c=np.c_[v[:,2],v[:,0],v[:,1]];c+=np.array([-19.1,-27.1,-35.7])-c.min(0);O=mf(trimesh.Trimesh(c,o.faces,process=False));print('0.9 new rear wall',O.status(),[(n,round(seat(switch(**k),O,0,0),2)) for n,k in(('as measured',{}),('lip 0.5 lower',dict(h=11.42)),('base 0.5 deeper',dict(H=25.13)),('all +0.5',dict(L=35.3,W=19.34,lip=37.4,h=11.42,H=25.13)))])
