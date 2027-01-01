import sys; sys.path[:0]=['work/w/d12','work/w/d11']; sys.argv=['x']; import numpy as np,trimesh,cam
from camd import P,U,F
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
S=trimesh.load('m-coupe-master/stl/Door_left.stl') if __import__('os').path.exists('m-coupe-master/stl/Door_left.stl') else trimesh.load('m-coupe-master/body-update-2026-12-27/door.stl')
print('skin',S.bounds.round().tolist())
def sec(n,v,pick):
    o=[]
    for t in v:
        s=S.section(n,[0,t,0] if n[1] else [0,0,t]); 
        if s is None: continue
        q=np.array(s.vertices); q=q[q[:,0]>500]; o.append(pick(q))
    return np.array(o)
def far(q): e=q[q[:,1]>q[:,1].max()-1.5]; return e[e[:,0]<=np.median(e[:,0])+20].mean(0)
def fro(q): e=q[q[:,1]<q[:,1].min()+1.5]; return e.mean(0)
rear=sec([0,0,1],np.linspace(303,790,50),far); bot=sec([0,1,0],np.linspace(828,1845,60),lambda q:q[q[:,2]<q[:,2].min()+1.5].mean(0)); front=sec([0,0,1],np.linspace(303,480,20),fro)
print('rear edge',rear[::8].round().tolist()); print('front',front[::6].round().tolist(),'bottom',bot[::12].round().tolist())
dense=lambda L:np.vstack([L[:-1]+(L[1:]-L[:-1])*k for k in np.linspace(0,1,8)])
rD,bD=dense(rear),dense(bot)
rO=np.array([(57,235),(62,285),(76,370),(88,430),(104,505),(115,555),(126,600),(143,655),(163,712),(180,765)],float)    # skin's rear edge in the photo
bO=np.array([(200,770),(300,765),(400,759.5),(520,753),(640,748),(800,740),(1000,733.5),(1100,731.5)],float)
def cv(p,C,o): return cKDTree(cam.proj(p,C)).query(o)[0]
W=np.array([1,1,.5,1,.5,.4,1,.4,.6,.6,0,.8,.8,1,1])[:,None]
def res(q,W=W): return np.r_[cv(q,rD,rO),cv(q,bD,bO),((cam.proj(q,P)-U)*W).ravel(),(q[6]-1064)/150]
if __name__=='__main__':
    b=None
    for x0 in ([.134,-.215,.033,-168,1670,729,993],[-.016,-.109,-.022,-779,1572,594,1448],[.0,-.3,0,-400,1800,650,1200],[0,0,0,-500,1400,600,1100]):
        o=least_squares(res,x0,x_scale=[.1]*3+[100]*4,loss='soft_l1',f_scale=4,max_nfev=300)
        if b is None or o.cost<b.cost: b=o
        print(round(o.cost,1),o.x.round(3).tolist())
    q=b.x; np.save('work/w/d12/camE.npy',q); print('rear',cv(q,rD,rO).round(1),'bottom',cv(q,bD,bO).round(1)); e=cam.proj(q,P)-U
    [print('  ',n,k.round(1).tolist()) for (n,*_),k in zip(F,e)]
    g=lambda u,x:tuple(int(round(float(np.ravel(a)[0]))) for a in cam.back(q,u,x))
    print('card front v600',g((1116,600),672),'v480',g((1132,480),672),'v380',g((1141,380),672),'rear v320',g((133,320),672),'v420',g((160,420),672),'v602',g((248,602),672),'bottom',g((600,700),672),g((1000,686),672),'bezel',g((610,400),668),g((717,400),668),g((660,363),668),g((660,440),668))
    print('strap at',g((1140,440),740),'boot',g((1133,545),742))
