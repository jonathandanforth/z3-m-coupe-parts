from solve import *
import trimesh
D='project/w/d3/stl/'
S=trimesh.load(D+'cowl-cover.stl')
def zt(x,y):
    k,_,_=S.ray.intersects_location([[x,y,1200.]],[[0,0,-1.]],multiple_hits=True);return float(k[:,2].max()) if len(k) else np.nan
C={}
for n in('right-outer','right-2','right-3','right-inner','left-inner','left-3','left-2','left-outer'):
    b=trimesh.load(D+f'cowl-clip-{n}.stl').bounds;C[n]=b.mean(0);C[n][2]=b[1,2]-3
if __name__=='__main__':
    for n in C:print(n,C[n].round(1))
    U5=dict(zip(C,[(151.5,126.5),(331.5,257),(530,345),(796,420),(1024,461),(1321.5,479),(1579,461),(1847,392)]))
    P=[(n,*U5[n],*C[n],1,1) for n in C]+[('wiper hole L',1777,556,601,656,776,1,0)]
    for f0 in(1700,1500):p=solve(P,(1024,593.5),f0,(100,-300,1500),(50,640,800),sig=2,fs=.15);print()
    np.save('cam5.npy',p)
