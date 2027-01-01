import trimesh,os,shutil,json,sys
sys.path[:0]=['.','project/w/s2'];from notes51 import C
from sdfkit import decimate
N='work/n51/';D='project/w/d3/';B='project/w/d3_45/';K=json.load(open(D+'pieces.json'))
f=N+'stock-airbox-sensor-socket.stl';m=trimesh.load(f)
if len(m.faces)>=20000:
    for q in(18500,19000,19400):
        d=decimate(m,q);d.export(f);d=trimesh.load(f);print(d.is_watertight,len(d.faces),d.volume/m.volume)
        if d.is_watertight:break
for n in C:
    m=trimesh.load(N+n+'.stl');K[n]=m.body_count;assert m.is_watertight and len(m.faces)<20000 and trimesh.load(N+'light/'+n+'.stl').is_watertight,n
    for a,b,e in((N,'stl/','stl'),(N+'light/','light/','stl'),(N+'step/','step/','step')):
        os.makedirs(B+b,exist_ok=True)
        if not os.path.exists(B+b+n+'.'+e):shutil.copy(D+b+n+'.'+e,B+b+n+'.'+e)
        shutil.copy(a+n+'.'+e,D+b+n+'.'+e)
json.dump(K,open(D+'pieces.json','w'));print('in',len(C))
