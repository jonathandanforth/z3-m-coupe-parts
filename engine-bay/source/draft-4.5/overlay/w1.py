import sys;sys.path.insert(0,'work');from astar import *
import time;t=time.time()
sk={'expansion-tank-return-hose','expansion-tank-return-hose-clamps','heater-return-pipe-branch','vacuum-pipe','block-front-boss'}
F=field((-345,-420,190),(300,60,690),6.,sk);print('field',F[2],round(time.time()-t))
import pickle;pickle.dump(F,open('work/free.pkl','wb'))
for r in(16.5,14,12):
    P,c=way(F,(-296,-282,425),(-6,-139.5,577),r,40)
    if P is None:print(r,'no way; closest',c);continue
    print(r,len(P),np.round(P[::6]).astype(int).tolist(),'least room',round(min(c[8:-8]),1));np.save('work/way1.npy',P);break
print(round(time.time()-t))
