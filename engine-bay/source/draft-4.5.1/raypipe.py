import sys;sys.path.insert(0,'work')
from abx import *
import pickle
T,L=pickle.load(open('work/cl.pkl','rb'))
o,_=ray('R',(0,0))
for x,y in((293,783),(300,781),(311,780),(320,779.5),(328,780),(336,781),(346,785),(352,785),(364,783),(375,781.5),(382,780),(391,778.5),(400,776),(410,771),(419,767),(430,762),(438,760)):
    _,d=ray('R',(x,y));d=d[0];q=[]
    for Y in np.arange(-312,-240,3.):
        p=o+d*(Y-o[1])/d[1];r,i=T.query(p);q.append((int(Y),int(p[0]),int(p[2]),round(float(r),1),str(L[i])))
    k=next((i for i,a in enumerate(q) if a[3]<3),len(q))
    print((x,y),q[max(k-2,0):k+2])
