"""model point behind each pixel of the bare-dash photo, old camera"""
import geo,trimesh,numpy as np,glob,sys
T=None
def mesh():
    global T
    if T is None:
        L=[]
        for n in('driver_cover','passenger_cover','body','airbag_lid','airbag_lid_frame','side_vent_left','side_vent_right','window_outlet_left','window_outlet_right','center_vent'):
            L+=[trimesh.load(f,process=False) for f in glob.glob(f'fin/{n}.*.stl')+glob.glob(f'fin/dash_{n}.*.stl')]
        T=trimesh.util.concatenate(L)
    return T
def at(uv):
    uv=np.atleast_2d(np.array(uv,float)); d=geo.ray(uv); m=mesh(); o=np.repeat(geo.C[None],len(d),0)
    P,i,_=m.ray.intersects_location(o,d,multiple_hits=False); r=np.full((len(d),3),np.nan); r[i]=P; return r
if __name__=='__main__':
    import ba,pickle
    C,X,R=pickle.load(open('work/ov/ba.pkl','rb')); print(mesh().bounds.round())
    for n,u in ba.O['bd'].items(): print(n,at(u)[0].round(1).tolist(),X[n].round(1).tolist())
