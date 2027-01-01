import cv2,numpy as np
W=900; f=cv2.FONT_HERSHEY_SIMPLEX
def third(p,i): a=cv2.imread(p); h=a.shape[0]//3; return a[i*h:(i+1)*h]
def row(k,t,crop=(0,0,1,1),g=1.):
    c=lambda z:z[int(crop[1]*z.shape[0]):int(crop[3]*z.shape[0]),int(crop[0]*z.shape[1]):int(crop[2]*z.shape[1])]
    I=[c(third(f'work/ov/B_{k}.png',1)),c(third(f'work/ov/T_{k}.png',1)),c(third(f'work/ov/T_{k}.png',2))]
    I=[(255*(i/255)**g).astype(np.uint8) for i in I]; I=[cv2.resize(i,(W,int(i.shape[0]*W/i.shape[1])),interpolation=cv2.INTER_AREA) for i in I]; b=np.full((56,3*W+20,3),255,np.uint8)
    for j,s in enumerate((t+': before','after','draft 6.2 model')): cv2.putText(b,s,(j*(W+10)+8,39),f,1.05,(30,30,30),2,cv2.LINE_AA)
    s=np.full((I[0].shape[0],10,3),255,np.uint8); return np.vstack([b,np.hstack([I[0],s,I[1],s,I[2]])])
def put(n,L): cv2.imwrite(f'dashboard/overlays-private/{n}.jpg',np.vstack([row(*a) for a in L]),[cv2.IMWRITE_JPEG_QUALITY,88])
put('1-whole-dash',[('ff','Center'),('sj','Passenger side',(0,0,1,1),.75),('qx','Passenger side, second car'),('bd','Bare dash',(.03,.28,.92,.85))])
put('2-gauges-vent-glove-box',[('ri','Gauges'),('ta','Left vent and light switch'),('sj','Glove box',(.1,.5,.97,.75),.5),('dv','Driver')])
put('3-switches-heater-stripped-console',[('bt','Switches'),('hc','Heater panel'),('cs','Stripped console')])

w=(3*W+20)
def bar(t): q=np.full((56,w,3),255,np.uint8); cv2.putText(q,t,(8,39),f,1.05,(30,30,30),2,cv2.LINE_AA); return q
r1=row('sw',"New photo, driver's seat",(0,0,1,1),.6); r3=row('sw','Raised pad and airbag lid',(.72,.22,1,.45),.8)
cv2.imwrite('dashboard/overlays-private/4-new-photo-driver-seat.jpg',np.vstack([r1,r3,row('sw','Left end and vent',(.05,.2,.34,.62),.6)]),[cv2.IMWRITE_JPEG_QUALITY,88])
