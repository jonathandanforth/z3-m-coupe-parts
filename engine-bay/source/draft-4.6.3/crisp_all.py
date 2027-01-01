"""sharpen the raw voxel meshes of valve cover, timing case, intake manifold and head field (sharp63.py)"""
import sys,os;sys.path[:0]=['project/w/s3','project/w/cad3/sheets']
import trimesh
from sharp63 import crisp
n,h=sys.argv[1],float(sys.argv[2]);p='work/p463/'+n
if not os.path.exists(p+'.before'):os.rename(p,p+'.before')
t=trimesh.load(p+'.before',file_type='stl');q=crisp(t,h);q.export(p);print(n,len(q.faces),round(t.volume-q.volume,1))
