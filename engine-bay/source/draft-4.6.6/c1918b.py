import sys;sys.path[:0]=['work']
from c1918 import *
from lo import lo
p=np.load('work/c1918.npy')
V=lo('crank-pulley').vertices
O=lambda x,y:((x-945)/1.05+1150,y/1.05+1100)
fr=V[V[:,0]>V[:,0].max()-6];r=np.hypot(fr[:,1],fr[:,2]).max();uf=V[:,0].max()
a=np.radians(np.arange(0,360,1.));ring=np.c_[np.full(360,uf-.5),r*np.cos(a),r*np.sin(a)]
def ell(p):return proj(p,ring)
obs=np.array([O(*c) for c in((1713,605),(1700,655),(1665,740),(1615,835),(1565,915),(1520,960),(1690,585))])
def sd(p):
    e=ell(p);c=e.mean(0);o=[]
    for z in obs:
        i=((e-z)**2).sum(1).argmin();n=e[i]-c;n/=np.linalg.norm(n);o.append((z-e[i])@n)
    return np.array(o)
F3=lambda x,y:(1200+x/1.6,1150+y/1.6)
if __name__=='__main__':
    print('front rim r',r,uf,'before',sd(p).round(1))
    s=least_squares(lambda v:np.r_[res(v),sd(v)/6],p,x_scale=[.1,.1,.1,.1,20,20,50,20,50],loss='soft_l1');p2=s.x;print('cost',round(s.cost,2),p2.round(3));print((proj(p2,X)-Y).round(1).tolist());print('after',sd(p2).round(1));np.save('work/c1918b.npy',p2)
    R=rod(p2[1:4]);print('cam',(-R.T@p2[4:7]).round())
    for n,c,us in(('lug1 front',(425,635),(218,226,234)),('lug1 rear',(330,590),(200,)),('lug2 front',(285,1005),(218,226,234)),('lug2 rear',(195,960),(200,))):print(n,[on(p2,F3(*c),0,u).tolist() for u in us])
    print('gasket line',[on(p2,F3(*c),0,200).tolist()[1:] for c in((395,395),(365,480),(348,555),(340,650),(310,740),(250,850),(232,905))])
    print('front edge u243',[on(p2,F3(*c),0,243).tolist()[1:] for c in((600,420),(590,560),(570,640),(540,700),(480,850),(420,1040))])
    print('tens',on(p2,E6(135,905),1,-165),'corner',on(p2,E6(480,590),1,-130),'rail',[on(p2,C1(*c),2,351.4)[:2].tolist() for c in((170,350),(315,457),(430,512),(480,515),(500,505))])
    print('plugs',[on(p2,O(*c),1,-78).tolist() for c in((1085,272),)])
