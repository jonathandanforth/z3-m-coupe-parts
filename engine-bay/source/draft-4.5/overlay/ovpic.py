"""photo with the model's edges drawn on it: both() renders once and gives picture, edges and depth"""
import sys;sys.path.insert(0,'project/w/s2')
from rcam import *
from scipy.ndimage import gaussian_filter as gf
import pickle,os
_C={}
def meshes(T,fa=30):
    """all parts in one mesh, split at sharp edges, so that a render takes seconds"""
    V=[];F=[];C=[];k=0
    for m,c,n in T:
        q=m.compute_normals(cell_normals=False,point_normals=True,split_vertices=True,feature_angle=fa,auto_orient_normals=False,consistent_normals=False)
        V.append(np.c_[q.points,np.asarray(q.point_data['Normals'])]);f=q.regular_faces;F.append(f+k);k+=len(q.points);C.append(np.tile([int(c[i:i+2],16) for i in(1,3,5)],(len(q.points),1)))
    V=np.vstack(V);M=pv.PolyData.from_regular_faces(V[:,:3].astype('f4'),np.vstack(F));M.point_data['Normals']=V[:,3:].astype('f4');M.point_data.active_normals_name='Normals';M.point_data['rgb']=np.vstack(C).astype('u1');return M
def both(M,v,W,H,box,s,light=((-300,-900,2400,.75),(900,600,2000,.35),(-1200,300,1500,.25)),F=(0,0,650.),bg='#1c1e22',gain=1.):
    P=pv.Plotter(off_screen=True,window_size=(int((box[2]-box[0])*s),int((box[3]-box[1])*s)),lighting='none')
    P.add_mesh(M,scalars='rgb',rgb=True,smooth_shading=False,interpolation='Phong',specular=.35,specular_power=18,ambient=.28*gain,diffuse=.85*gain)
    for x,y,z,i in light:P.add_light(pv.Light(position=(x,y,z),focal_point=F,intensity=i,light_type='scene light'))
    P.set_background(bg);cam(P,W,H,v,box,s);I=P.screenshot(return_img=True)[...,:3].copy();Z=-np.nan_to_num(P.get_image_depth(fill_value=np.nan),nan=-5000);P.close()
    P=pv.Plotter(off_screen=True,window_size=(I.shape[1],I.shape[0]),lighting='none');N=M.copy(deep=False);N.point_data['nn']=((np.asarray(M.point_data['Normals'])*.5+.5)*255).clip(0,255).astype('u1');P.add_mesh(N,scalars='nn',rgb=True,lighting=False);P.set_background('black');cam(P,W,H,v,box,s);J=P.screenshot(return_img=True)[...,:3].astype(float).copy();P.close()
    E=np.zeros(Z.shape,bool)
    for a in(0,1):
        k=(np.abs(np.diff(J,axis=a)).sum(-1)>85)|(np.abs(np.diff(Z,axis=a))>10)
        if a==0:E[1:]|=k
        else:E[:,1:]|=k
    return I,E,Z
def over(photo,E,col=(255,120,0),a=.9,dim=.92):
    o=np.asarray(photo,float)*dim;w=np.clip(gf(E.astype(float),.6)*1.7,0,1)[...,None]*a;return (o*(1-w)+np.array(col)*w).clip(0,255).astype('u1')
