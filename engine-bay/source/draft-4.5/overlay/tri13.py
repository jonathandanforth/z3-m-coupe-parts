import sys;sys.path.insert(0,'work')
from fr12 import *
import cam3
p3=np.load('work/cam3.npy')[:7]
def px3(E,U0=143.4,H0=212.8):E=np.atleast_2d(np.asarray(E,float));return cam3.proj(np.c_[E[:,0]-U0,E[:,1],E[:,2]-H0],p3)
if __name__=='__main__':
    # boss centers read off the flat views at q=88
    for n,(u,h,r) in {'b1':(55.5,174,12.5),'g200':(-198.5,198.5,10),'g300':(-297.5,196.5,10),'b257':(-257,158.5,12)}.items():
        uv=px([[u,88,h]],v1)
        for q in(80,88,96,104):
            c=onpl(uv,[0,q,0],[0,1,0])[0];t=np.linspace(0,2*np.pi,90);w=px3(np.c_[c[0]+r*np.cos(t),0*t+q,c[2]+r*np.sin(t)]);print(n,q,c.round(1),'photo3 top y %.1f at x %.1f  x %.1f..%.1f'%(w[:,1].min(),w[w[:,1].argmin(),0],w[:,0].min(),w[:,0].max()))
