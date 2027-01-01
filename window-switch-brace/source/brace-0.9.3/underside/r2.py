from ren import *
from concurrent.futures import ProcessPoolExecutor
k='33411';c0=np.load('work/w/ov/p5.npz')[k];T=trimesh.load('work/w/ov/trim092.stl');im=cv2.imread(f'work/photos/{k}.jpg')
near=lambda X:(X[:,1]<78)&(np.abs(X[:,0])>45)&(X[:,2]<1)
c1=refine(T,im,c0,R=(5,4,3,2),mask=near,fprior=.02)
def loc(n,s):
    t=trimesh.load(X+n+'.stl');t=t if s>0 else trimesh.Trimesh(t.vertices*[-1,1,1],t.faces[:,::-1],process=False);t.apply_transform(Gs(s));return t
S=2;v=cv2.resize((255*(im/255.)**.55).astype(np.uint8),None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC);c=scam(c1,S);H,W=v.shape[:2]
def go():
    Zt,_=zid(T,c,W,H);P=[]
    for s in(1,-1): P+=[(loc('v_brace',s),ORG),(loc('switch_right.body',s),BLK),(loc('switch_right.clips',s),MET),(loc('switch_right.base',s),YEL)]
    return shade(v,P,c,Zt)
chk=draw(v,T,c,scale=1);cv2.imwrite('r2chk.jpg',chk[1400:2200,250:2250])
o=go();y0,y1,x0,x1=100,2520,290,2290;a=v[y0:y1,x0:x1];b=o[y0:y1,x0:x1]
hd=np.full((110,x1-x0,3),40,np.uint8);A=np.vstack([label(hd,['Real photo of a loose trim, from below'],22,60),a]);B=np.vstack([label(hd,['Both braces and switches in place'],22,60),b])
o=np.hstack([A,np.full((len(A),16,3),40,np.uint8),B]);f=ImageFont.truetype(FN,54);p=Image.fromarray(o[...,::-1]);d=ImageDraw.Draw(p)
for t,x,y in(('toward the dash',780,120),('passenger side',60,2435),('driver side',1640,2435)):
    d.text((x1-x0+16+x,y),t,font=f,fill=(30,30,30))
o=np.array(p)[...,::-1];cv2.imwrite('r2.jpg',cv2.resize(o,None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA),[1,90]);print(o.shape)
