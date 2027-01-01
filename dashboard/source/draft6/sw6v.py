from view import *
import trimesh
C0={'switch_row':'2b2c2e','switch_symbols':'e6e4d6','switch_housings':'3b3e40','switch_rear_housings':'e8bb12','switch_bulbs':'eceae4','switch_bulb_sockets':'6d6656','switch_plugs':'b8407a','switch_springs':'b0a48c'}
def A(spec=.15): return [actor(*(lambda m:(m.vertices,m.faces))(trimesh.load(f'sw6/{n}.stl')),c,smooth=35,spec=spec) for n,c in C0.items()]
c=np.array([-25.4,1188,522.6]); n=np.array([.019,.642,.767]); y=np.array([-.017,-.767,.642]); x=np.cross(y,n)
a=shot(A(),cam=(c+n*330,c-x*8,y),fov=15,size=(1500,560)); a2=shot(A(),cam=(c+x*200+n*60-0*y,c-n*12,n),fov=26,size=(750,560)); a3=shot(A(),cam=(c-n*220+x*110+y*80,c-n*12,-y),fov=36,size=(750,560))
cv2.imwrite('work/ov/sw6.png',np.vstack([a,np.hstack([a2,a3])])[...,::-1])
