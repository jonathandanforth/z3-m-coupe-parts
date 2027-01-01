import numpy as np,trimesh,cv2,calib,sys
import ovt
CAM={}
def cam(k):
    if k not in CAM:
        o=calib.fit(k); im=cv2.imread(f'ovl/{k}.jpg'); CAM[k]=(o['f'],o['R'],o['t']*310,im.shape[1],im.shape[0])
    return CAM[k]
def run(name,k,stl,uv,X,mode='iso',crop=None,scale=3,col=(0,1,.2),alpha=0,fcam=None):
    m=trimesh.load(stl); f,Rf,tf,w,h=fcam or cam(k)
    s,(R,t,c),res,x=ovt.loose(f,Rf,tf,uv,X,m.vertices,w,h,mode)
    # mm per px at the part
    d=np.linalg.norm(Rf@t+tf); mmpx=d/f
    print(f'{name}: scale {np.round(s,4)}  rms {np.sqrt((res**2).sum(1).mean()):.1f} px = {np.sqrt((res**2).sum(1).mean())*mmpx:.1f} mm'); 
    for a,b in zip(X,res): print('   ',np.round(a,1),(b*mmpx).round(1))
    # draw: transform mesh into floor frame
    v=((m.vertices-c)*s)@R.T+t; q=trimesh.Trimesh(v,m.faces,process=False); fn=f'ovl/_{name}.stl'
    if np.linalg.det(R)<0: q.invert()
    q.export(fn); r=cv2.Rodrigues(Rf)[0].ravel()
    ovt.draw(f'ovl/{k}.jpg',(f,r,tf),[(fn,col)],f'ovl/o_{name}.png',crop=crop,scale=scale,alpha=alpha,side=True)
    return s,R,t,c
