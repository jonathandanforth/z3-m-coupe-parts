"""overlaps in mm3 of named parts in out/ with the working set"""
import sys,trimesh,os,json
import clipfit as cf
if os.path.exists('/tmp/boxes.json'):os.remove('/tmp/boxes.json')
cf.BB=cf.boxes();S=set(sys.argv[1:])
for n in sys.argv[1:]:
    m=trimesh.load(f'out/{n}.stl');print(n,{k:v for k,v in cf.ov(m,skip=(n,)).items() if v>40})
