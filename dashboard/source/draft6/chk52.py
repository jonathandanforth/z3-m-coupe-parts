from t3 import *
import t3
def acts2(D,skip=()):
    A=[]
    for n in ('dash_body','driver_cover','passenger_cover','airbag_lid','defrost_strip_left','defrost_strip_center','defrost_strip_right','dash_screw_cap','window_outlet_left','window_outlet_right','instrument_cluster','cluster_face'):
        for i in range(man[n]['n']): s=trimesh.load(f'{D}/{n}.{i}.stl'); A.append(actor(s.vertices,s.faces,{'232528':'54585e','1b1c1f':'3a3d42','26282b':'5a5e64'}.get(man[n]['col'],man[n]['col'])))
    return A
a,b=acts2('out51bak'),acts2('out'); S=(1000,620); r=[]
ph=cv2.imread(PHOTO)[...,::-1]; h=lambda im:cv2.resize(im[430:850,80:1880],(2000,466),interpolation=cv2.INTER_AREA)
c=[((0,900,2300),(0,920,780),(0,-1,0)),((-1100,300,1500),(0,850,820)),((900,1900,1500),(0,850,820))]
r=[h(ph),h(shot(b))]+[np.hstack([shot(a,k,S,fov=36),shot(b,k,S,fov=36)]) for k in c]
cv2.imwrite('work/ph/c52.png',np.vstack(r)[...,::-1])
