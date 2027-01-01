# where the trim's screw post and rear rib really are, from both close-ups at once
from ren import *
p=np.load('work/w/ov/sl6.npz')['p'];ng=15;K=['33414','33413','33405','33412'];sg={'33414':1,'33413':-1};px,py=-.96,33.09
C={};M={}
for k in('33414','33413'):
    i=K.index(k);s=sg[k];c=p[ng+9*i:ng+9+9*i];im=cv2.cvtColor(cv2.imread(f'work/photos/{k}.jpg'),cv2.COLOR_BGR2GRAY)
    big=cv2.resize(im,None,fx=6,fy=6,interpolation=cv2.INTER_CUBIC);cc=scam(c,6);u=pr(cc,[[s*(px+.6),py-.35,-14.46]])[0][0];r=int(3.2*cc[6]/pr(cc,[[s*px,py,-14.46]])[1][0]);x0,y0=(u-r).astype(int);w=big[y0:y0+2*r,x0:x0+2*r]
    yy,xx=np.mgrid[:2*r,:2*r];lab=cv2.connectedComponents((cv2.GaussianBlur(w,(0,0),3)<26).astype(np.uint8))[1];ids=[(np.sum(lab==j),j) for j in range(1,lab.max()+1)];n,j=max(ids);m=lab==j
    (ex,ey),ax,an=cv2.fitEllipse(np.argwhere(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((3,3))))[:,::-1].astype(np.float32));C[k]=(cc,s);M[k]=np.array([ex+x0,ey+y0]);print(k,'bore',M[k].round(1),'predicted',u.round(1),'axes mm',np.array(ax)/(cc[6]/pr(cc,[[s*px,py,-14.46]])[1][0]))
f=lambda q:np.concatenate([(pr(C[k][0],[[C[k][1]*q[0],q[1],q[2]]])[0][0]-M[k])/60 for k in C])
a=least_squares(f,[px,py,-14.5]);print('both photos: post at',a.x.round(2),'residual mm',a.fun.round(2))
for z in(-12.5,-14.46,-16.5):
    b=least_squares(lambda q:f([q[0],q[1],z]),[px,py]);print('if its end is at',z,b.x.round(2),'left over mm',np.abs(b.fun).max().round(2))
