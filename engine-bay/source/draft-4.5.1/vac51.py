import sys;sys.path[:0]=['work','project/w/cad3/sheets'];from route51 import *
import trimesh,pickle,time
from hose51 import pipe
t0=time.time();lo,hi=(-352,-312,560),(24,-60,672);h=3.
ax,F,T,L=field(lo,hi,h,('vacuum-pipe',));print(F.shape,time.time()-t0)
D='project/w/d3/stl/';m=trimesh.load(D+'vacuum-pipe.stl')
A=np.array((-344.6,-71.,615.5));B=np.array((0.,-158.,602.));E=[A,B]
A,B=E[0],E[-1]
W=[(-58,-262,664),(-76,-280,661),(-92,-287.5,658),(-120,-289.5,654),(-141,-290,649),(-152,-289.5,645),(-166,-287,640),(-182,-284,633),(-205,-279,625)]
B2=np.array((-4.,-178.,603.));A2=np.array((-343.4,-92.,611.5))
for w in W:print(w,round(float(T.query(w)[0]),1),L[T.query(w)[1]])
r1=astar(ax,F,B2,W[0],h);r2=astar(ax,F,W[-1],A2,h);print(None if r1 is None else r1[::4].round().tolist(),'\n',None if r2 is None else r2[::4].round().tolist())
pickle.dump((B,r1,W,r2,A),open('work/vac.pkl','wb'))
if r1 is None or r2 is None:sys.exit()
P1=smooth(np.vstack([[B],[B+(-1,-6,.4)],[B+(-4,-13,.4)],r1]),T,it=300,fix=5);P3=smooth(np.vstack([r2,[A+(1,-10,-2)],[A]]),T,it=300,fix=5);P=np.vstack([P1[:-3],W,P3[3:]]);Q=smooth(P,T,it=14,fix=3);d,i=T.query(Q);print('closest',d[4:-4].min().round(2),[(Q[k].round().tolist(),d[k].round(1),L[i[k]]) for k in range(4,len(Q)-4) if d[k]<2.8])
np.save('work/vacQ.npy',Q);print(Q[::6].round().tolist());a=pipe(Q,2.3,1.5,20)
g=np.diff(Q,axis=0);g/=np.linalg.norm(g,axis=1)[:,None];r=3/np.maximum(np.linalg.norm(np.diff(g,axis=0),axis=1),1e-6);print('bend',r.min().round(1),Q[r.argmin()+1].round())
for q in('work/n51/fine/','work/n51/'):a.export(q+'vacuum-pipe.stl')
