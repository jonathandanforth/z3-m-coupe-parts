import numpy as np,trimesh
from gbpnp2 import proj,P,L
C=trimesh.load('dashboard/stl/passenger_cover.stl')
xs=np.arange(-650,-245,10); G=[]
for x in xs:
    q=np.array(C.section([1,0,0],[x,0,0]).vertices); q=q[q[:,1]>900]; G.append(q[q[:,2].argmin(),1:])
G=np.array(G); py=np.polyfit(xs,G[:,0],2); pz=np.polyfit(xs,G[:,1],2)
E_=lambda x:(float(np.polyval(py,x)),float(np.polyval(pz,x)))
def prof(t):   # t: extra lean
    return t
if __name__=='__main__':
    print('fit',np.abs(np.polyval(py,xs)-G[:,0]).max(),np.abs(np.polyval(pz,xs)-G[:,1]).max(),[tuple(np.round(E_(x))) for x in(-655,-571,-405,-256,-200,-140)])
    for name,F in(('old',[(3,4),(9,34),(19,72),(33,104),(52,122),(78,130)]),('A',[(3,6),(12,28),(36,62),(66,96),(88,112),(112,118)]),('B',[(3,6),(14,24),(46,56),(82,86),(104,100),(128,104)]),('C',[(3,6),(10,28),(30,62),(56,94),(76,110),(102,117)])):
        for x in(-256,-405,-571):
            y,z=E_(x); u=proj(P,np.array([(x,y-a,z-b) for a,b in F])); t=proj(P,np.array([(x,y,z)]))[0]; print(name,x,'x',u[0,0].round(),'drop to bottom px',(u[:,1].max()-t[1]).round(),'each',(u[:,1]-t[1]).round().tolist())
