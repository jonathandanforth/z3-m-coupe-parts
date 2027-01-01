"""Picture of the parts behind and under the dash, with the engine bay's blower."""
from gshot import *
from view import *
import glob
def A_(names=None,skip=('radio_blank_cover',),op={}): return [actor(s.vertices,s.faces,col(q['col']),**({'op':op[n]} if n in op else {})) for n,q in man.items() if n not in skip and(not names or n in names) for i in range(q['n']) for s in [trimesh.load(f'gout/{n}.{i}.stl')]]
bl=[actor(s.vertices-[0,0,10],s.faces,'5a5f66') for f in glob.glob('engine-bay/stl/blower-*.stl') for s in [trimesh.load(f)]]
fm=json.load(open('fin/parts.json')); b=[actor(s.vertices,s.faces,'8d949c',op=.16) for n in('dash_body','driver_cover','passenger_cover') for i in range(fm[n]['n']) for s in [trimesh.load(f'fin/{n}.{i}.stl')]]
S=(1100,760); r=[shot(A_()+bl+b,((-900,2100,900),(-60,860,660)),S,fov=34),shot(A_()+bl+b,((800,-350,1200),(0,830,660)),S,fov=38)]
q=[shot(A_(op={'heater_housing':.18}),((-900,250,900),(-90,740,600)),S,fov=30),shot(A_()+bl,((-650,1900,350),(-40,900,650)),S,fov=36)]
cv2.imwrite('dashboard/preview-behind-dash.png',np.vstack([np.hstack(r),np.hstack(q)])[...,::-1])
