import pickle,numpy as np,sys
import pods4,pods
d4,p4=pickle.load(open('pods4.pkl','rb')); d,p=pickle.load(open('pods.pkl','rb'))
for g4,g in((d4,d),(p4,p)):
    print('old miss',np.percentile(abs(g4.res),[50,90,100]).round(1)); D=g.H-g4.H; i=np.unravel_index(abs(D).argmax(),D.shape); print('diff pct',np.percentile(abs(D),[50,90,99,100]).round(2),'at',g.ev(g.x[i[0]],g.q[i[1]]).round()); print('low old',g4.low[::14].round().tolist(),'new',g.low[::14].round().tolist())
