import sys; sys.path.insert(0,'work/w')
from lib import M,T; import trimesh,shutil,glob
S='work/m-coupe-master/for-other-threads-2027-01-01/taillight/'
for f in glob.glob('out/*.stl'): shutil.copy(f,'full/')
for n in ('lens_red','lens_clear_turn','lens_clear_reverse','gasket_strip'): shutil.copy(S+f'taillight_{n}.stl','full/')
b=M(trimesh.load(S+'rear_bumper.stl')); g=M(trimesh.load(S+'taillight_gasket.stl')); v=g.volume(); print('gasket in bumper',(g^b).volume())
for d in ((0,0,0),(0,.15,0),(0,0,.15),(0,0,-.15),(-.15,0,0)): g=g-b.translate(d)
P=T(g).split(only_watertight=False); P=sorted(P,key=lambda p:-p.volume); print('before',round(v),'after',[round(p.volume,1) for p in P][:8]); 
import trimesh as t; k=t.util.concatenate([p for p in P if p.volume>20]); k.export('full/taillight_gasket.stl'); print(k.is_watertight,(M(k)^b).volume())
