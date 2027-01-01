from od2 import cam,pr,Ro
import numpy as np
import pickle; _d=pickle.load(open('m-coupe-master/for-other-threads-2027-01-01/roof-side-edge/h0442.pkl','rb')); c=np.r_[_d['p'],_d['k']]
def rays(q):
    q=np.atleast_2d(q).astype(float); u0=(q-c[7:9])/c[6]; u=u0.copy()
    for _ in range(8): u=u0/(1+c[9]*(u**2).sum(1,keepdims=True))
    return np.c_[u,np.ones(len(u))]@Ro.from_rotvec(c[:3]).as_matrix()
def onx(q,fx):        # hit the far side where |X| = fx(y,z)
    d=rays(q); o=[]
    for v in d:
        x=540.
        for _ in range(30): P=c[3:6]+v*((-x-c[3])/v[0]); x=float(fx(P[1],P[2]))
        o.append([-P[0],P[1],P[2]])
    return np.array(o)
XL=lambda y,z=0:np.interp(y,[1320,1450,1540,1630,1720,1810,1900,1990,2080,2170,2260,2350,2440,2594],[584,571,562,555,550,546.5,544,542,540.5,539,537,534.5,531.5,526])
LOW=np.array([(1040,121.5),(1070,112),(1100,104),(1160,97.5),(1220,94),(1300,89.5),(1340,86),(1380,83.5),(1440,81.5),(1500,81),(1530,81.5),(1607,82.5),(1640,84.3),(1680,87),(1720,90.5),(1760,94),(1800,98),(1840,102.5),(1880,108),(1900,112)])
if __name__=='__main__':
    print('camera',c.round(2)); P=onx(LOW,XL); print('lower edge of the trim'); print(P.round(1).tolist())
    import trimesh
    s=trimesh.load('work/w/c13/all/headliner_side_edge.stl')
    for y in P[:,1]:
        v=s.section(plane_origin=[0,y,0],plane_normal=[0,1,0]); v=v.vertices if v is not None else np.zeros((1,3)); i=v[:,2].argmin(); print(round(y),v[i][[0,2]].round(1),end=' ')
    print(); print('knob',onx([(1679,66),(1671,66),(1687,66),(1679,74)],lambda y,z:525).round(1).tolist()); print('plate',onx([(1690,50),(1720,48.5),(1740,51),(1744,56),(1737,77),(1730,82),(1700,82),(1680,81)],lambda y,z:522).round(1).tolist()); print('recess',onx([(1704,57),(1736,56),(1732,78),(1694,77)],lambda y,z:520).round(1).tolist())
    print('pillar head',onx([(1540,92),(1545,80),(1552,66),(1562,58),(1575,54.5),(1590,54),(1603,57),(1609,61),(1609,72),(1602,93)],lambda y,z:np.interp(z,[1150,1180,1200],[535,525,510])).round(1).tolist())
