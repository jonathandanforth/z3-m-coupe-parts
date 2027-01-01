"""Dash grain of the owner's car, measured in the scan of 29 Dec 2026: soft irregular pebbles 1.1 mm apart (1.0 to 1.2), shallow. Seamless 40 x 40 mm tile, 2048 px."""
import numpy as np,cv2
from scipy.spatial import cKDTree; from scipy import ndimage as nd
S=40.;N=2048;P=1.1;DEPTH=.12
g=np.random.default_rng(7); n=int(S*S/(P*P)*1.155*.97); Q=g.uniform(0,S,(n*14,2)); t=cKDTree(Q,boxsize=S); live=np.ones(len(Q),bool); pick=[]
for i in range(len(Q)):
    if live[i]: pick.append(i); live[t.query_ball_point(Q[i],P*.66)]=False
s=Q[pick]; print(len(s),'pebbles, mean spacing %.2f mm'%np.sqrt(1.155*S*S/len(s)))
x=(np.arange(N)+.5)*S/N; X,Y=np.meshgrid(x,x); w=2*np.pi/S
def noise(k,seed): r=np.random.default_rng(seed).normal(size=(N,N)); f=nd.gaussian_filter(r,k*N/S,mode='wrap'); return f/f.std()
U=np.stack([(X+.16*noise(.45,1))%S,(Y+.16*noise(.45,2))%S],-1).reshape(-1,2)
d,i=cKDTree(s,boxsize=S).query(U,k=2); df=lambda a:(a+S/2)%S-S/2
e=(d[:,1]**2-d[:,0]**2)/(2*np.linalg.norm(df(s[i[:,0]]-s[i[:,1]]),axis=1)+1e-9); e=e.reshape(N,N); a=np.sort(i,1); h1=((a[:,0]*7919+a[:,1]*104729)%1000/1000.).reshape(N,N)
v=1-np.clip(e/.42,0,1); v=v*v*(3-2*v); k=nd.gaussian_filter(np.clip(.1+1.1*h1,0,1),6,mode='wrap')            # creases: wide, soft, many faded
band=nd.gaussian_filter(np.random.default_rng(5).normal(size=(N,N)),.16*N/S,mode='wrap')-nd.gaussian_filter(np.random.default_rng(5).normal(size=(N,N)),.34*N/S,mode='wrap'); band/=band.std()
c1=-v*k; c1=(c1-c1.mean())/c1.std(); H=.62*band+.55*c1+.22*noise(1.6,3); H=np.tanh(H*.8); H=nd.gaussian_filter(H,.085*N/S,mode='wrap'); H-=np.percentile(H,99.5); H/=-np.percentile(H,.5); H=np.clip(H,-1,0)*DEPTH
px=S/N; gy=(np.roll(H,-1,0)-np.roll(H,1,0))/(2*px); gx=(np.roll(H,-1,1)-np.roll(H,1,1))/(2*px); nn=np.stack([-gx,gy,np.ones_like(H)],-1); nn/=np.linalg.norm(nn,axis=-1,keepdims=True)
D='../../texture-library/dash-grain/'; cv2.imwrite(D+'height.png',((H/DEPTH+1)*65535).astype(np.uint16)); cv2.imwrite(D+'normal.png',((nn[...,::-1]+1)*127.5).round().astype(np.uint8)); np.save('work/H.npy',H.astype('f4')); print('slope 95%% %.0f deg'%np.degrees(np.arctan(np.percentile(np.hypot(gx,gy),95))))
# side by side with the scan, 22 x 22 mm, same light handling
l=np.array([-.45,.55,.7]); l/=np.linalg.norm(l); sh=np.clip(nn@l,0,1); im=np.load('work/grain2.npz')['im'][640:1080,60:500]; q=int(22.2/px); m=cv2.resize(sh[:q,:q],(880,880),interpolation=cv2.INTER_AREA); r=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(float); r=cv2.resize(r,(880,880),interpolation=cv2.INTER_CUBIC)
f=lambda z:(lambda y:np.clip(120+38*(y-y.mean())/y.std(),0,255).astype(np.uint8))(nd.gaussian_filter(z.astype(float),2.2)-.9*nd.gaussian_filter(z.astype(float),120)); cv2.imwrite('work/x.jpg',np.hstack([f(r),np.full((880,16),255,np.uint8),f(m)]))
