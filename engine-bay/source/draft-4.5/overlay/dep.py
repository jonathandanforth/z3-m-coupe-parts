"""3D places on the model seen at given pixels of a solved photo"""
import sys;sys.path.insert(0,'work')
from vq import *
def places(camf,photo,px,s=1.,M=None):
    v=np.load(camf) if isinstance(camf,str) else camf;W,H=Image.open(photo).size;v=np.r_[v[:8],W/2,H/2] if len(v)==8 else v;M=M or allm();I,E,Z=both(M,v,W,H,(0,0,W,H),s)
    f,rx,ry,rz,tx,ty,tz=v[:7];R=Ro.from_rotvec((rx,ry,rz)).as_matrix();o=[]
    for x,y in px:
        z=np.median(Z[int(y*s)-1:int(y*s)+2,int(x*s)-1:int(x*s)+2]);o.append(np.array((tx,ty,tz))+R.T@(np.array(((x-W/2)/f,(y-H/2)/f,1.))*z))
    return np.array(o)
if __name__=='__main__':
    q=lambda X,Y:(660+X*1.53/1.45,640+Y*1.53/1.45)
    print(places('work/camrd.npy','private/4e10117f-image.png',[q(427,429),q(470,487),q(398,392),q(330,270),q(272,267),q(240,222)]).round(1))
