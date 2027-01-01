"""After the first clash check: blends, turns and cuts."""
from wcad import *
import ffd; sys.modules['__main__'].Lat=ffd.Lat
import trimesh,manifold3d as m3
from scipy.spatial.transform import Rotation as Ro
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
from seal import one
from clashlib import mf
L=pickle.load(open('ffd.pkl','rb')); WH=np.array([12.,-16,-30]); S=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))[:,None]
zb=lambda a,b:(lambda P:P+(L(P)-P)*S((P[:,2]-a)/(b-a)))
def ped(P): Q=L(P); w=S((95-np.hypot(P[:,0]-306,(P[:,1]-925)))/55); return Q*(1-w)+(P+WH)*w
kn=trimesh.load('n6/light_switch.stl').bounds.mean(0); old=trimesh.load('dashboard/stl/light_switch.stl').bounds.mean(0); R=Ro.align_vectors([[.225,.935,.274]],[[.41,.91,.03]])[0].as_matrix(); lsb=lambda P:(P-old)@R.T+kn
for n,fn in(('airbag_box',zb(745,790)),('airbag_box_brackets',zb(745,790)),('center_duct',zb(742,778)),('pedal_area_trim',ped),('light_switch_body',lsb)):
    f=next(f for f in(f'dashboard/step/{p}{n}.step' for p in('dash_','')) if os.path.exists(f)); r=warp(rd(f),fn); r,ok=fixed(r); w=STEPControl_Writer(); w.Transfer(r,STEPControl_AsIs); w.Write(f'h7/{n}.step'); M=[one(x) for x in smap(r,TopAbs_SOLID)]; m=trimesh.util.concatenate([a for a,_ in M]); m.export(f'n6/{n}.stl'); print('PART',n,ok,[k for _,k in M if k is not True],m.bounds.round(0).tolist(),flush=True)
