import trimesh,numpy as np,manifold3d as m3,glob,sys
I='interior/draft13/stl/'; z=np.load('place58.npz'); T,KM,CM=z['T'],z['KM'],z['CM']
def mf(p,M=None):
    t=trimesh.load(p,process=False) if isinstance(p,str) else p.copy()
    t.merge_vertices()
    if M is not None: t.apply_transform(M)
    return m3.Manifold(m3.Mesh(np.asarray(t.vertices,'f4'),np.asarray(t.faces,'u4'))),t
cov={n:mf(f'cad/fine_{n}.stl',T)[0] for n in('upper','lower')}
print('each other',(cov['upper']^cov['lower']).volume())
import os
cur={n:mf(f'trim-parts/car/trim_steering_column_cover_{n}.stl')[0] for n in cov}
N='turn_signal_stalk wiper_stalk cruise_control_stalk stalk_window_plates stalk_markings ignition_lock ignition_lock_cylinder ignition_switch steering_lock_housing column_switch_carrier column_switches steering_column_tube steering_column_bracket column_cover_clips steering_contact_ring steering_wheel_rear_cover steering_wheel_spokes steering_wheel_rim'.split()
def vol(a,b):
    x=a^b
    if x.volume()<.5: return '-'
    bb=x.bounding_box(); return f'{x.volume():.0f} ({max(bb[3]-bb[0],bb[4]-bb[1],bb[5]-bb[2]):.0f}mm)'
for n in N:
    p=I+n+'.stl'
    if not os.path.exists(p): print(n,'none'); continue
    a,t=mf(p); b=mf(p,KM)[0]; c=mf(p,CM)[0]
    if a.status()!=m3.Error.NoError: print(n,a.status(),t.is_watertight); continue
    print(f'{n:26s} now(5.7 covers):',*[vol(cur[k],a) for k in cov],'| still:',*[vol(cov[k],a) for k in cov],'| as lock:',*[vol(cov[k],b) for k in cov],'| as covers:',*[vol(cov[k],c) for k in cov])
