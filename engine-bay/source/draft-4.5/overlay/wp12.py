import sys;sys.path.insert(0,'work')
from bund12 import *
p=np.load('work/bund12.npy');f,v1,v2,pl,cr,X=un(p);R2=Ro.from_rotvec(v2[:3]).as_matrix()
CAM=f
def onplane(uv,u):
    d=np.c_[(np.array(uv,float)-(W/2,H/2))/CAM,np.ones(len(uv))]@R2;c=v2[3:];return c+d*((u-c[0])/d[:,0])[:,None]
def circ(P):
    A=np.c_[2*P,np.ones(len(P))];s=np.linalg.lstsq(A,(P**2).sum(1),rcond=None)[0];return s[0],s[1],np.sqrt(s[2]+s[0]**2+s[1]**2)
cav=[(618,1055),(628,1117),(651,1165),(678,1200),(751,1274),(787,1255),(811,1198),(816,1150),(804,1108)]
for u in(56,60,64):
    P=onplane(cav,u)[:,1:];c=circ(P);print(u,'cavity',np.round(c,1),'rel crank',np.round((c[0]-cr[0],c[1]-cr[1]),1),'ang',np.degrees(np.arctan2(c[0]-cr[0],c[1]-cr[1])).round(1),(np.hypot(*(P-c[:2]).T)-c[2]).round(1))
HL=dict(h1=(806,1098),h2=(836,1187),h3=(836,1225),h4=(780,1300),h5=(688,1261),h6=(632,1178),low=(743,1413),lc=(785,1555),hx=(440,1147),hy=(447,1087))
for k,q in HL.items():print(k,(onplane([HL[k]],60)[0][1:]-cr).round(1))
th=[(455,865),(470,920),(500,965),(550,985),(590,950),(596,900),(580,855),(550,820),(505,805)]
for u in(60,80,95,110):
    P=onplane(th,u)[:,1:];c=circ(P);print(u,'thermostat bore',np.round((c[0]-cr[0],c[1]-cr[1],c[2]),1),(np.hypot(*(P-c[:2]).T)-c[2]).round(1))
