import sys,time;sys.path[:0]=['work','project/w/cad3/sheets'];from astar import *;from astar import field,way;import pickle
from ef2 import W,Fw
t=time.time();SK=('expansion-tank-return-hose','expansion-tank-return-hose-clamps')
F=field((-345,-345,190),(235,120,700),6.,SK);lo,h,n,D=F;pickle.dump(F,open('work/free2.pkl','wb'));print('field',round(time.time()-t),flush=True)
g=[lo[i]+h*np.arange(n[i]) for i in range(3)];X,Y,Z=np.meshgrid(*g,indexing='ij')
C=np.ravel(W(162.,114.,201.));u=np.array((30,-108,526.))-C;u/=np.linalg.norm(u);u=u-Fw*(u@Fw);u/=np.linalg.norm(u);E=C+u*50
D2=D.copy();D2[(Z<350)&(X>-215)]=0
for r in(20,17.5,16,14.5):
    P,c=way((lo,h,n,D2),(-296,-282.5,430.),E,r,70)
    if P is None:print(r,'no way, got to',c);continue
    print(r,'way',len(P),'least',min(c[10:-10]) if len(c)>20 else min(c));print(P[::8].round().tolist());np.save('work/way2.npy',P);break
print(round(time.time()-t))
