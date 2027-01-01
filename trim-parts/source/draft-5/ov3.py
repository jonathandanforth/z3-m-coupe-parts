"""overlay of finished pieces on a photo with the settled cameras: python3 ov3.py photo k x0 y0 w h out part part ..."""
import sys,json,numpy as np,cv2,trimesh,vtk
import flapview as FV
D=json.load(open('overlay-check/cameras/right-rear-corner-3.json'))['cameras']; H=json.load(open('overlay-check/cameras/open-tailgate-draft.json'))['cameras']
v,k,x0,y0,w,h,out=sys.argv[1],float(sys.argv[2]),*map(int,sys.argv[3:7]),sys.argv[7]; c=D.get(v) or H[v]; N=sys.argv[8:]
pal=[(.55,.55,.6),(.3,.3,.33),(.75,.6,.4),(.45,.6,.5),(.6,.45,.6),(.4,.5,.7)]; I=cv2.imread(f'project/w/ph/{v}o.png'); H_,W_=I.shape[:2]; S=[]
for i,n in enumerate(N):
    m=trimesh.load((f'car/{n}.stl' if not n.startswith('nb:') else f'nb/{n[3:]}.stl'),process=True)
    if c.get('k4') or c.get('k6') or c.get('k'): # lens terms: bend the points so a plain camera draws them in the right place
        q=(m.vertices-c['C'])@np.array(c['R']).T; z=np.maximum(q[:,2:],20); r2=((q[:,:2]/z)**2).sum(1,keepdims=True); r2=np.minimum(r2,3); s=1+c['k']*r2+c.get('k4',0)*r2**2+c.get('k6',0)*r2**3; q[:,:2]*=s; m.vertices=q@np.array(c['R'])+c['C']
    S.append((m,pal[i%len(pal)]))
FV.render(S,dict(C=np.array(c['C']),R=np.array(c['R']),f=c['f'],cx=c['cx'],cy=c['cy']),W_,H_,k,'work/ov_%s.png'%v,light=np.array(c['C'])); b=cv2.imread('work/ov_%s.png'%v); a=cv2.resize(I,(b.shape[1],b.shape[0]),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
a=np.clip((a/255.)**.6*255*1.05,0,255).astype(np.uint8); e=cv2.Canny(cv2.GaussianBlur(b,(3,3),0),18,45); o=a.copy(); o[e>0]=(255,0,255); q=np.s_[int(y0*k):int((y0+h)*k),int(x0*k):int((x0+w)*k)]; cv2.imwrite(out,np.hstack([a[q],o[q]]))
