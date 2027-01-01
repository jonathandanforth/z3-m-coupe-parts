from sv import *
Q=[p for p in P if not p[0].startswith('sh')]+[('cap oL',(352.8,3069.4,689.5),(461,842)),('cap oR',(-352.8,3069.4,689.5),(1575,868)),('cap mL',(137,3092.2,616),(846,973)),('cap mR',(-137,3092.2,616),(1200,980))]
def show(v,Q):
    e=pr(v,[p[1] for p in Q])-np.array([p[2] for p in Q]);print(' '.join(f'{p[0]}:{x[0]:.0f},{x[1]:.0f}' for p,x in zip(Q,e)));return e
if __name__=='__main__':
    for c,k in ((0,0),(0,1),(1,0),(1,1)):
        v,cost=fit(Q,c,k);R=Ro.from_rotvec(v[:3]).as_matrix();C=-R.T@v[3:6]
        print(c,k,'cost',round(cost,1),'f',round(v[6]*1000),v[7:].round(3),'C',C.round(0),'fwd',R[2].round(2));show(v,Q)
