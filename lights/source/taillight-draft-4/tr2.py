from pj import *
L={'yellow':[('0952',998,705),('0953',1857,948)],'brown':[('0952',1061,912),('0953',1930,1059)],'purple':[('0952',1056,847),('0953',1922,1025)],'tongue_tip':[('0952',1085,955),('0953',1969,1091)],'topL':[('0952',975,615),('0953',1819,860)],'topR':[('0952',1162,627),('0953',1990,897)]}
for k,o in L.items(): print(k,*tri(o))
def at(n,u,v,y):
    C,r=ray(n,u,v); return (C+r*(y-C[1])/r[1]).round(1)
c=lambda x,y:(820+x/2.222,460+y/2.222)
for nm,x,y in [('cavL1',375,590),('cavR1',490,600),('cavL2',370,725),('cavR2',490,735),('cavR3',495,890),('cavR4',500,1010),('frameTL',345,345),('frameTR',760,370),('frameBR',750,1090),('arcTL',300,500),('arcTR',540,480),('bottomledgeL',90,1100),('ledgeR',830,1200),('rtab1',860,600),('rtab2',860,720)]: print(nm,at('0952',*c(x,y),3000),at('0952',*c(x,y),3010))
c=lambda x,y:(1340+x/2.5,840+y/2.5)
for nm,x,y in [('ctr',715,470),('L',300,430),('R',1120,470),('bot',760,880),('bend1',700,385),('bend2',775,505),('rib0a',330,495),('rib0b',390,625),('rib1a',880,150),('rib1b',1020,230),('screw',225,755),('screwr',300,755),('ringBR',1190,540),('lip',600,1030)]: print(nm,at('0952',*c(x,y),3012),at('0952',*c(x,y),3022))
print('disc rev',at('0952',1676,504,3012),at('0952',1676,504,3018),at('0952',1816,520,3015))
g=json.load(open('work/m-coupe-master/for-other-threads-2027-01-01/taillight/tail-panel.json'))['face_grid']; y=np.array([[np.nan if q is None else q for q in r] for r in g['y']],float); print(y.shape,len(g['x']),len(g['z'])); print(np.array(g['x'])[::4]); 
for i in range(0,len(g['z']),3): print(g['z'][i],y[i][::4])
import trimesh
from scipy.interpolate import RBFInterpolator
a=trimesh.load('work/lights/car/taillight_housing_left.stl',process=False); b=trimesh.load('work/m-coupe-master/for-other-threads-2027-01-01/taillight/taillight_housing.stl',process=False)
A=a.triangles.reshape(-1,3); D=b.triangles.reshape(-1,3)-A; A,i=np.unique(A.round(3),axis=0,return_index=True); D=D[i]
T=np.c_[np.ones(len(A)),A[:,0]-550,A[:,2]-660,A[:,1]-3020,(A[:,0]-550)**2,(A[:,2]-660)**2,(A[:,0]-550)*(A[:,2]-660)]
w,*_=np.linalg.lstsq(T,D,rcond=None); print(w.round(4)); print('rms',np.sqrt(((T@w-D)**2).mean(0)),len(A))
T2=np.delete(T,3,1); w2,*_=np.linalg.lstsq(T2,D,rcond=None); print('no y rms',np.sqrt(((T2@w2-D)**2).mean(0)))
np.savez('work/w/t4/disp.npz',A=A,D=D)
