from crops import *
sys.path.insert(0,'work/w')
from surf import HL as S,TL
pts,sd=pickle.load(open('front_pts.pkl','rb'))
if __name__=='__main__':
    for n in ('CO','CI','HB1','HB2','HS','TT','TB','LB1'):
        p=pts[n]; print(n,p.round(1),sd[n].round(1),'surf y',round(float(S.y(p[0],p[2])),1),'depth behind skin',round(float(p[1]-S.y(p[0],p[2])),1))
def rect(name,side,Y,X,Z):
    "photo resampled on the surface y=Y(x,z); left lamp coordinates"
    p,im=cc(name); x,z=np.meshgrid(X,Z); y=Y(x,z); P=np.c_[(x*side).ravel(),y.ravel(),z.ravel()]; uv=proj(p,P); a=np.asarray(im,float); o=np.stack([ndi.map_coordinates(a[...,c],[uv[:,1],uv[:,0]],order=1,cval=0) for c in range(3)],-1).reshape(*x.shape,3)
    ok=((uv[:,0]>0)&(uv[:,0]<im.size[0])&(uv[:,1]>0)&(uv[:,1]<im.size[1])).reshape(x.shape); return o,ok
def board(L,Y,X,Z,out,k=3):
    s=(X[1]-X[0]); R=[]
    for nm,sd_ in L:
        A=np.zeros((len(Z),len(X),3)); 
        for n in nm.split('+'):
            o,ok=rect(n,sd_,Y,X,Z); A=np.where((A.sum(-1)==0)[...,None]&ok[...,None],o,A)
        im=Image.fromarray(A[::-1].astype(np.uint8)); d=ImageDraw.Draw(im)
        for x in np.arange(np.ceil(X[0]/20)*20,X[-1],20): u=(x-X[0])/s; d.line([(u,0),(u,len(Z))],fill=(0,255,255) if x%100==0 else (0,110,120)); d.text((u+2,2),str(int(x)),fill=(255,255,0))
        for z in np.arange(np.ceil(Z[0]/10)*10,Z[-1],10): v=(Z[-1]-z)/s; d.line([(0,v),(len(X),v)],fill=(0,255,255) if z%50==0 else (0,110,120)); d.text((2,v+1),str(int(z)),fill=(255,255,0))
        d.text((60,20),nm,fill=(255,0,0)); R.append(im)
    w=R[0].size[0]; h=R[0].size[1]; b=Image.new('RGB',(w,h*len(R)))
    for i,q in enumerate(R): b.paste(q,(0,h*i))
    b.save(out,quality=90); return R
