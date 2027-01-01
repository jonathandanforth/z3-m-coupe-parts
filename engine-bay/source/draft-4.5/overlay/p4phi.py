import sys;sys.argv=['x'];sys.path.insert(0,'work')
from p4ov import *
H1=lambda p:1000+(np.array(p,float)-572)/1.95;H0=lambda p:970+np.array(p,float)/1.95
# lobe rows: cylinder, top and bottom in the photo
MS=dict(exhaust=[(0,H0(38),H0(289)),(5,H1(628),H1(877)),(1,H0(93),H0(292)),(3,H1(608),H1(808))],intake=[(2,H1(800),H1(1072)),(1,H1(873),H1(1106)),(0,H1(888),H1(1104)),(4,H0(311),H0(527))])
def ang(nm):
    D,sg,sd=(EX,1,-1) if nm=='exhaust' else (IN,-1,1);o,d,r=fit(D,sg);m=eng(f'work/n45/fine/camshaft-{nm}.stl');v=m.vertices-(0,sd*62,344);y=np.cross((0,0,1.),d);y/=np.linalg.norm(y);z=np.cross(d,y);best=[]
    for ph in np.radians(np.arange(-180,180,2.)):
        c,s=np.cos(ph),np.sin(ph);e=0
        for i,t,b in MS[nm]:
            k=abs(v[:,0]-BORE_[i])<26.4;w=v[k];q=w[:,1]*c-w[:,2]*s;h=w[:,1]*s+w[:,2]*c;p=P(o+np.outer(w[:,0],d)+np.outer(q,y)+np.outer(h,z));e+=(p[:,1].min()-t)**2+(p[:,1].max()-b)**2
        best.append((e/len(MS[nm])/2,np.degrees(ph)))
    best.sort();return [(round(a**.5,1),round(b)) for a,b in best[:4]]
BORE_=B
for n in('exhaust','intake'):print(n,'left over px, roll',ang(n))
