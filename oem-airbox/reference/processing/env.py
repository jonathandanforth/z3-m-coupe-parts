import numpy as np
T=np.load('Tb.npz');R,t=T['R'],T['t']
b=np.load('car.npz')['v'];X=np.stack([-b[:,1],b[:,0],b[:,2]],-1)+[0,0,183]
B=(X-t)@R   # stock box in bay frame: x, y up, z forward
v=np.load('bscan.npz')['v']
g=20;xs=np.arange(-240,300,g);zs=np.arange(-160,280,g)
def hm(P):
    H=np.full((len(zs),len(xs)),np.nan)
    i=((P[:,2]-zs[0])//g).astype(int);j=((P[:,0]-xs[0])//g).astype(int);k=(i>=0)&(i<len(zs))&(j>=0)&(j<len(xs))
    for a,b_,y in zip(i[k],j[k],P[k,1]):
        if not H[a,b_]>=y:H[a,b_]=y
    return H
def corner(x0,x1,y0,y1,z):
    a=np.stack(np.meshgrid(np.linspace(x0,x1,60),np.linspace(y0,y1,60)),-1).reshape(-1,2);return (np.c_[a,np.full(len(a),z)]-t)@R
hs=hm(B);hl=hm(corner(-135,110,-61,111,297));hb=hm(v)
pr=lambda H,n:(print(n,'x→',*[f'{x:4d}' for x in xs]),[print(f'z{z:5d}   ',*['   .' if np.isnan(q) else f'{q:4.0f}' for q in r]) for z,r in zip(zs,H)])
pr(hs,'stock');pr(hl,'lid');pr(hl-hs,'diff');pr(hb,'bay')
