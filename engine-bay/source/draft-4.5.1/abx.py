import sys;sys.argv=['x'];sys.path[:0]=['work','project/w/s2'];sys.path.append('work/t2')
from baf2 import *
C={k:carcam(f) for k,f in dict(R='project/w/s2/camr2p.npy',T='work/camtdvp.npy').items()}
PP=dict(R=(471,467.5),T=(1200,700))
def pj(k,v):
    t,f,pp=C[k];q=t(np.atleast_2d(np.asarray(v,float)));return np.array(pp or PP[k])+f*q[:,:2]/q[:,2:]
def ray(k,p):
    c={'R':'project/w/s2/camr2p.npy','T':'work/camtdvp.npy'}[k];c=np.load(c);R=Ro.from_rotvec(c[1:4]).as_matrix();pp=np.array(C[k][2] or PP[k]);p=np.atleast_2d(p)
    d=np.c_[(p-pp)/c[0],np.ones(len(p))]@R;return c[4:7],d/np.linalg.norm(d,axis=1)[:,None]
SX=[248.5,268,303,402];SZ=[751.3,752.2,740.2,694.]
top=lambda x,y:np.interp(x,SX,SZ,left=751,right=694)-.04*(y+230)
def ontop(k,p,dz=0):
    o,d=ray(k,p);t=(np.full(len(d),740.)-o[2])/d[:,2]
    for _ in range(60):q=o+d*t[:,None];t=t-(q[:,2]-top(q[:,0],q[:,1])-dz)/d[:,2]*.6
    return o+d*t[:,None]
UR=np.array([(796.8,596),(801,621),(810,643.6),(820.2,666.4),(832.7,684.5),(846.4,691.8),(855.5,686.8),(860,675.5),(862.7,657.3),(865,630),(866,605)])
i2=lambda L:np.array([((x-842)/4+1600,y/4+840) for x,y in L])
UT=i2([(1150,240),(1175,340),(1215,460),(1245,560),(1280,630),(1330,690),(1385,725),(1430,700),(1455,610),(1480,480),(1520,350),(1535,250)])
if __name__=='__main__':
    for k,U in(('R',UR),('T',UT)):print(k);print(np.c_[U,ontop(k,U)].round(1))
    e=i2([(920,170),(935,340),(965,560),(985,740),(1005,870),(1060,950),(1150,1000),(1300,1008),(1500,1022),(1590,1070),(1660,1150),(1735,1270)]);print('front edge T');print(np.c_[e,ontop('T',e)].round(1))
    e=np.array([(75,250),(90,400),(110,560),(135,740),(165,810),(230,865),(290,875),(430,905),(560,945),(660,1010),(730,1100),(790,1220)],float)/4.4+(735,530);print('front edge R');print(np.c_[e,ontop('R',e)].round(1))
