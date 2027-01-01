"""Draft 6.2: glove box lid and outer end piece reach 13 mm lower at the door side (two photos)."""
import numpy as np,trimesh,os
from scipy.interpolate import PchipInterpolator as I
sm=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1))
dx=I([-700,-654,-620,-571,-515,-470,-440,-200],[-11,-11,-12.5,-13,-8.5,-4.5,0,0])
def L(X):
    X=np.atleast_2d(np.asarray(X,float)).copy(); w=np.clip((650-X[:,2])/40,0,1.05)*sm((X[:,1]-945)/45); X[:,2]+=w*dx(np.clip(X[:,0],-700,-200)); return X
if __name__=='__main__':
    print('handle',trimesh.load('b9/glove_box_handle.stl').bounds.round().tolist())
    for n in('glove_box','dash_lower_end_outer','glove_box_buffers','glove_box_catch'):
        m=trimesh.load(f'b9/{n}.stl'); w=L(m.vertices); trimesh.Trimesh(w,m.faces,process=False).export(f'n7/{n}.stl'); print(n,'moved %.1f'%np.linalg.norm(w-m.vertices,axis=1).max(),trimesh.load(f'n7/{n}.stl').is_watertight)
