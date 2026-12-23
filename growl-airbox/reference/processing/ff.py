import numpy as np
from scipy.spatial import ConvexHull
a=np.arctan(.2);A=np.array([[1,0,0],[0,np.cos(a),np.sin(a)],[0,-np.sin(a),np.cos(a)]])  # N->F
B=np.load('B.npy',allow_pickle=True).item()
w=B['mafw'];y=-np.array([w[0],0,w[2]]);y/=np.linalg.norm(y);u=np.array([0,1.,0]);M=A@np.array([np.cross(y,u),y,u]);o=B['dome']
n=lambda P:(np.asarray(P,float)-o)@M.T
if __name__=='__main__':
    for k in('dome','maf','fun','tab'):print(k,n(B[k]).round(1))
    for k in('mafw','funw','tabn'):print(k,(M@B[k]).round(3))
    print('up',(M@u).round(3))
    z=np.load('bayN.npz');P=(z['P']@A.T).astype(np.float32);np.savez('bayF.npz',P=P,C=z['C'],N=(z['N']@A.T).astype(np.float32))
    st=np.load('stN.npz')['v']@A.T;nv=np.load('nearv.npy')@A.T;np.savez('stF.npz',v=st)
    e=ConvexHull(nv).equations;e=e[e[:,2]>1e-6];np.save('hullF.npy',e)
    H=lambda x,y:np.min([-(q[0]*x+q[1]*y+q[3])/q[2] for q in e])
    def hm(P,x,y,g=10):
        k=(abs(P[:,0]-x)<g)&(abs(P[:,1]-y)<g);return P[k,2].max() if k.any() else np.nan
    for nm,F in(('hull',H),('stock',lambda x,y:hm(st,x,y))):
        print(nm,'X→',*[f'{x:4d}' for x in range(-140,161,20)])
        for yy in range(140,-121,-20):print(f'y{yy:5d}',*[f'{F(x,yy):4.0f}' for x in range(-140,161,20)])
    # fender surface: min x at each y,z
    for y0 in range(-110,111,20):
        r=[]
        for z0 in range(20,261,20):
            k=(abs(P[:,1]-y0)<9)&(abs(P[:,2]-z0)<9)&(P[:,0]>20)&(z['C'][:,0].astype(int)-z['C'][:,2]>25);r.append(np.percentile(P[k,0],1) if k.sum()>30 else np.nan)
        print('fender y',y0,*[f'{q:4.0f}' for q in r])
    print('z      ',*[f'{q:4d}' for q in range(20,261,20)])
    for y0 in range(-110,111,20):
        r=[]
        for x0 in range(-130,1,10):
            k=(abs(P[:,1]-y0)<9)&(abs(P[:,0]-x0)<5)&(P[:,2]<215);r.append(P[k,2].max() if k.any() else np.nan)
        print('below y',y0,*[f'{q:4.0f}' for q in r])
    print('x      ',*[f'{q:4d}' for q in range(-130,1,10)])
