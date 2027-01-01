import mp,ba,pickle,numpy as np
C,X,R=pickle.load(open('work/ov/ba.pkl','rb'))
U=dict(ba.O['bd']); U.update(AT0=(1281,612),AC1=(1625,575))
for n,u in U.items(): m=mp.at(u)[0]; print(n,m.round().tolist(),X[n].round().tolist(),(X[n]-m).round().tolist())
