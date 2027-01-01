exec(open('ring.py').read().split("m=trimesh.load")[0])
t=np.array([(82,115),(115,140),(155,160),(195,173),(240,183),(285,187),(330,190),(385,190),(435,187),(485,180),(530,173),(575,160),(612,145),(638,125)],float)
U=np.c_[440+(920+t[:,0])/4,150+(440+t[:,1])/4]
def circ(u,qq,h,r=96.8,roll=0):
    a=np.linspace(0,2*np.pi,721);return px(CARV(np.c_[np.full(721,u),qq+r*np.cos(a),h+r*np.sin(a)])-[0,0,10])
def res(x,u=None,r=96.8):
    uu=x[2] if u is None else u;c=circ(uu,x[0],x[1],r)
    d=U[:,None]-c[None];i=np.hypot(d[...,0],d[...,1]).argmin(1);tn=np.roll(c,-1,0)-c;tn=tn[i]/np.linalg.norm(tn[i],axis=1)[:,None];e=U-c[i];return e[:,0]*-tn[:,1]+e[:,1]*tn[:,0]
for u in(243,253,263,273):
    s=least_squares(res,[0,0],kwargs=dict(u=u));print('u',u,'centre q,h',s.x.round(1),'rms px',np.sqrt((s.fun**2).mean()).round(2),'left end dist',(U[0]-circ(u,*s.x)[:,:]).__abs__().sum(1).min().round(1))
s=least_squares(res,[0,0,263]);print('free u',s.x.round(1),np.sqrt((s.fun**2).mean()).round(2))
for dr in(-3,3):
    s=least_squares(res,[0,0],kwargs=dict(u=263,r=96.8+dr));print('r',96.8+dr,s.x.round(1),np.sqrt((s.fun**2).mean()).round(2))
print('--')
c=circ(263,0,0);i=c[:,1].argmax();print('h0 lowest image point',c[i].round(1),'angle',i/2,'top',c[c[:,1].argmin()].round(1),c[:,1].argmin()/2,'x range',c[:,0].min().round(1),c[:,0].max().round(1));print('photo teeth',U.min(0).round(1),U.max(0).round(1))
o=CARV(np.array([[263.,0,0],[263,0,-96.8],[263,0,96.8]]))-[0,0,10];print((o-C)@R.T,px(o).round(1))
