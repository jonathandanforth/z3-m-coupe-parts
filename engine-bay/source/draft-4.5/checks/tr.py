import sys;sys.path.insert(0,'project/w/s2');sys.path.append('work')
from tri2 import cam
from ef2 import *
import numpy as np
CR=cam('project/w/s2/camr2p.npy');CT=cam('work/camtdvp.npy')
def ray(c,p):F,R,e,pp=c;d=np.r_[(np.array(p)-pp)/F,1.]@R;return e,d/np.linalg.norm(d)
def tri(a,b):
    (e,d),(f,g)=ray(CR,a),ray(CT,b);A=np.c_[d,-g];s=np.linalg.lstsq(A,f-e,rcond=None)[0];P=e+d*s[0];Q_=f+g*s[1];return loc(((P+Q_)/2)[None])[0].round(1),np.linalg.norm(P-Q_).round(1)
if __name__=='__main__':
    for n,a,b in (('top inner',(661,575),(1509,860)),('top outer',(688,577),(1538.8,860)),('bottom inner',(640,620),(1466.8,885)),('bottom outer',(682,614),(1528.8,872)),
       ('tooth1',(560+655/5,520+245/5),(1430+(1470-906)/5,740+525/5)),('tooth2',(560+650/5,520+175/5),(1430+(1465-906)/5,740+435/5)),('tooth3',(560+645/5,520+105/5),(1430+(1460-906)/5,740+343/5)),('tooth4',(560+640/5,520+40/5),(1430+(1455-906)/5,740+243/5))):print(n,*tri(a,b))
