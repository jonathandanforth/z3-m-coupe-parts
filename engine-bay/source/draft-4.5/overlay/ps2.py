import sys;sys.path.insert(0,'/tmp')
from dq import *
g=lambda P:[(850+x*1.1074/2.4,300+y*1.1074/2.4) for x,y in P]
re=g([(385,520),(405,590),(450,640),(520,676),(600,695),(680,693),(760,668)]);fr=g([(400,640),(440,700),(500,742),(580,770),(660,775),(740,762)])
F2=np.array((0,-1,.0396));F2/=np.linalg.norm(F2);U2=np.array((0,.0396,1));U2/=np.linalg.norm(U2)
def cc(x,z,h,R):a=np.linspace(0,2*np.pi,300);return np.array((x,-253.5+(z-346)*.0396,z))+h*F2+R*np.cos(a)[:,None]*LX+R*np.sin(a)[:,None]*U2
def res(v,h=0):return np.r_[dist(re,pj(cc(v[0],v[1],-13+h,68.8))),dist(fr,pj(cc(v[0],v[1],10.7+h,69.9)))]
for h in(-4,0,4):
    s=least_squares(lambda v:res(v,h),(174,314));print(h,s.x.round(1),res(s.x,h).round(1),np.sqrt((s.fun**2).mean()).round(2))
print('now',res((174,314)).round(1))
