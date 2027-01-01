import sys; sys.path.insert(0,'work/w'); from cam import *
name,img,out=sys.argv[1:4]
TR={'h_left50':[(200,584),(240,525),(290,437),(330,390),(370,358),(430,338),(560,320),(700,306),(860,293),(1012,287),(1018,330),(1016,400),(1008,440),(990,473),(960,490),(880,505),(760,527),(600,552),(440,567),(300,577),(200,584)],
't_left52':[(5,520),(12,440),(40,310),(75,215),(130,125),(190,60),(260,28),(400,18),(660,18),(672,90),(690,150),(715,185),(760,203),(900,210),(960,225),(1000,255),(1030,310),(1050,400),(1066,490),(1077,592),(900,596),(600,590),(300,577),(130,560),(40,540),(5,520)]}[img]
CN={'h_left50':[(288,513.5,200,584),(716,601.5,1012,287)],'t_left52':[(382.5,573.5,1077,592),(502,759.5,660,18),(720,577,8,525)]}[img]
O=np.load(f'work/w/{name}_outline.npy'); X=np.arange(270,735,1.); Z=np.arange(495,625,1.) if name=='headlamp' else np.arange(560,770,1.)
x,z,y=ygrid(name,X,Z)
# fill y outside by nearest
from scipy.ndimage import distance_transform_edt
i=distance_transform_edt(np.isnan(y),return_distances=False,return_indices=True); yf=y[tuple(i)]
Y=lambda a,b: map_coordinates(yf,[np.asarray(b)-Z[0],np.asarray(a)-X[0]],order=1,mode='nearest')
o=res(O,400); P3=np.c_[o[:,0],Y(o[:,0],o[:,1]),o[:,1]]
c=(601,457); s=1 if name=='headlamp' else -1
# start: looking along +y (front) or -y (rear); camera x right, y down, z forward
R0=np.array([[1,0,0],[0,0,-1],[0,1,0]]) if s==1 else np.array([[-1,0,0],[0,0,-1],[0,-1,0]])
best=None; C3=np.array([[a,float(Y([a],[b])[0]),b] for a,b,_,_ in CN]); C2=np.array([[u,v] for *_,u,v in CN],float)
for yaw in (-40,-15,15,40):
  for pit in(0,20):
    Rm=R.from_euler('x',pit,degrees=True)*R.from_euler('y',yaw,degrees=True)*R.from_matrix(R0); q=Rm.apply(P3.mean(0)); f=4.; d=f*1000*440/950
    p0=np.r_[f,Rm.as_rotvec(),-q[0],-q[1],d-q[2]]
    try: p,e=fit(P3,TR,c,p0,(C3,C2))
    except Exception as ex: print(ex); continue
    if best is None or e<best[1]: best=(p,e)
p,e=best; print('rms px',e,'f',p[0]); np.save(f'work/w/{img}_cam.npy',p)
im=Image.open(f'work/ref/bat/{img}.jpg').convert('RGB'); A=np.asarray(im)
k=4; xs=np.arange(X[0],X[-1],1/k); zs=np.arange(Z[-1],Z[0],-1/k); xx,zz=np.meshgrid(xs,zs); P=np.c_[xx.ravel(),Y(xx.ravel(),zz.ravel()),zz.ravel()]; q=proj(p,P,c)
o_=np.stack([map_coordinates(A[...,j],[q[:,1],q[:,0]],order=1,mode='constant') for j in range(3)],-1).reshape(xx.shape+(3,)).astype('u1')
J=Image.fromarray(o_); J.save(f'work/w/{out}.png'); d=ImageDraw.Draw(J)
for a in range(280,735,20): d.line([((a-xs[0])*k,0),((a-xs[0])*k,J.height)],fill=(0,255,255) if a%100==0 else (0,130,130)); d.text(((a-xs[0])*k+2,2),str(a),fill='white')
for b in range(int(Z[0])//10*10+10,int(Z[-1]),10): d.line([(0,(zs[0]-b)*k),(J.width,(zs[0]-b)*k)],fill=(0,255,255) if b%50==0 else (0,130,130)); d.text((2,(zs[0]-b)*k),str(b),fill='white')
d.line([((a-xs[0])*k,(zs[0]-b)*k) for a,b in O],fill=(255,0,255)); J.save(f'work/w/{out}_grid.jpg',quality=92); print(J.size)
