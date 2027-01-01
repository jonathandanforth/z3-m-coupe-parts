import sys;sys.argv=['x'];sys.path.insert(0,'work')
from ov5 import *
e=-R5.T@T5+np.array((234-.6*G,112.7,-60.3))
def pl(p,s,h0=-82.,q0=-100.):
    n=np.array((0,-s,1.));c=h0-s*q0;d=R5.T@np.array([(p[0]-768)/F5,(p[1]-1024)/F5,1.]);t=(c-n@e)/(n@d);return e+d*t
C=lambda x,y:(740+x/1.75,1110+y/1.75)
for s in(0,-.1,-.2,-.3,-.45,-.577):
    f=lambda x,y:pl(C(x,y),s).round(0).astype(int).tolist()
    print(s,'edge',f(143,240),f(148,600),'rib',f(855,300),f(885,700),'cross rib',f(650,605),f(1020,630),'long rib',f(520,275),f(975,300),'rear edge',f(1000,430),f(1028,705),'cup',f(330,650),f(560,665),f(245,340),f(545,400),f(650,600),f(228,640),f(400,280))
