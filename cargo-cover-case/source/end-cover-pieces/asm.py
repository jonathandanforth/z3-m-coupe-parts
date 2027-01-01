import numpy as np
from sf import F,lift,px,C
from ed import rs,E_
from mt import fit,rsm
def L(k,z=None,n=60):
    P=rs(E_[k],n)
    return lift(k[0],P)
def inward(n,Q,cen):
    t=np.gradient(Q,axis=0);out=[]
    for q,tt in zip(Q,t):
        m=np.array([-tt[1],tt[0]]);m/=np.linalg.norm(m)
        if (np.array(cen)-q[:2])@m<0:m=-m
        g=(F[n]((q[:2]+m*7)[None])[0]-F[n]((q[:2]+m*2)[None])[0]);v=np.r_[m*5,g];out.append(v/np.linalg.norm(v))
    return np.array(out)
cen={'A':(65,45),'B':(82,125),'C':(145,38),'D':(200,42),'E':(170,120)}
e={}
for k in E_: Q=L(k);e[k]=(Q,inward(k[0],Q,cen[k[0]]))
# A's left edge: steep end from the photo's ray and the scan's height
P=rs(E_['A_l'],91);z=np.interp(P[:,1],[0,70,76,80,84,87,91,95],[1.5,1.5,2,3,6.5,11,17,23]);Q=np.c_[px(P,z),z]
I=np.tile([1,0,0.],(len(Q),1));I=np.array([v-(v@(t/np.linalg.norm(t)))*(t/np.linalg.norm(t)) for v,t in zip(I,np.gradient(Q,axis=0))]);I/=np.linalg.norm(I,axis=1)[:,None];e['A_l']=(Q,I)
def cat(*k):return np.vstack([e[i][0] for i in k]),np.vstack([e[i][1] for i in k])
def slide(X,Y,w=6,lo=-8,hi=None,minlen=.8,show=5):
    a,ia=rsm(*X);b,ib=rsm(*Y);b=b[::-1];ib=ib[::-1];r=[]
    for o in range(lo if hi is not None else -len(b)//5,(hi if hi is not None else len(a)-len(b)+len(b)//5)+1):
        i0,i1=max(o,0),min(o+len(b),len(a))
        if i1-i0<minlen*min(len(a),len(b)): continue
        R,t,er,an=fit(a[i0:i1],ia[i0:i1],b[i0-o:i1-o],ib[i0-o:i1-o],w);r.append((er+an*.03,er,an,o,i1-i0,R,t))
    r.sort(key=lambda q:q[0]);
    for q in r[:show]: print('   rms %.2f ang %.1f off %d n %d up %.2f'%(q[1],q[2],q[3],q[4],q[5][2,2]))
    return r[0]
def ap(r,X):return (r[5]@X[0].T).T+r[6],(r[5]@X[1].T).T
if __name__=='__main__':
    print('len',{k:round(float(np.linalg.norm(np.diff(v[0],axis=0),axis=1).sum()),1) for k,v in e.items()})
    print('E_low-C_e');rc=slide(e['E_low'],e['C_e'],lo=-4,hi=4)
    co=ap(rc,e['C_o'])
    EC=np.vstack([co[0],e['E_up'][0]]),np.vstack([co[1],e['E_up'][1]])
    print('EC-A');ra=slide(EC,e['A_l'],lo=-10,hi=10)
    print('EC-B (control)');slide(EC,cat('B_t','B_s'),lo=-10,hi=10)
    print('E_rear-B');rb=slide(e['E_rear'],cat('B_t','B_s'),lo=-10,hi=12)
    print('E_rear-A (control)');slide(e['E_rear'],e['A_l'],lo=-10,hi=14)
    print('A_r-D');slide(e['A_r'],e['D_l'],lo=-8,hi=8)
    print('B_s-D');slide(e['B_s'],e['D_l'],lo=-8,hi=8)
