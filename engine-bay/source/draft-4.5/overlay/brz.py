import sys;sys.path.insert(0,'work')
from tri2 import *
f=lambda p:(p[0]/6+1200,p[1]/6+1010);g=lambda p:((p[0]-1208)/7+730,p[1]/7+150)
fb=lambda x,y:(x/6+1330,y/6+1000);gb=lambda x,y:((x-1208)/6+840,y/6+130)
def two(a,b,off=(12.,3.)):
    z=np.arange(600,860,.5);A=np.array([onz(H,a,q)[:2] for q in z]);B=np.array([onz(R,b,q)[:2] for q in z])+off;i=np.argmin(abs(A[:,1]-B[:,1]));return z[i],A[i],A[i]-B[i]
if __name__=='__main__':
    print('fuse block FL',two(fb(555,605),gb(1605,815)),'notch',two(fb(515,335),gb(1700,480)),'blk',two(fb(345,345),gb(1490,495)),'flange',two(fb(555,692),gb(1575,885)))
    P={'cap top':((463,125),(1480,205)),'rear right top corner':((755,200),(1858,280)),'front right flange C':((828,600),(1808,790)),'front tip flange':((800,612),(1755,828)),'front left flange D':((425,495),(1300,620)),'left flange E':((350,275),(1275,350)),'ring front bottom':((468,292),(1460,410)),'ring L':((362,225),(1330,300)),'ring R':((570,215),(1600,280)),'mc end':((740,805),(1600,1030)),'bracket bolt':((487,800),(1305,890)),'body bottom tip':((790,658),(1745,862)),'level line L':((432,365),(1340,480)),'body bottom left':((440,540),(1310,700))}
    for n,(a,b) in P.items():
        z,p,d=two(f(a),g(b));print('%-22s Z %.0f  X %.0f Y %.0f   x-mismatch %.1f'%(n,z,*p,d[0]))
T=cam('work/camtdvp.npy');ft=lambda p:(p[0]/4+1480,p[1]/4+180)
def multi(ps,off=((0,0,0),(12.,3.,0),(0,0,0))):
    A=np.zeros((3,3));b=np.zeros(3);r=[]
    for C,p,o in zip((H,R,T),ps,off):
        if p is None:continue
        e,d=ray(C,p);e=e+np.array(o);M=np.eye(3)-np.outer(d,d);w=1.;A+=w*M;b+=w*M@e;r.append((e,d))
    x=np.linalg.solve(A,b);return x,[np.linalg.norm((np.eye(3)-np.outer(d,d))@(x-e)) for e,d in r]
