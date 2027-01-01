import sys;sys.path.insert(0,'work')
from p4pose import *
def side(L,top,out,s=5,u=(-360,232),d=(-6,56),v=-29.7,f=1510):
    p,r,H,pr=solve(L,top);R,T,C,a,b=pose(H,f);K=np.array([[f,0,1024],[0,f,768],[0,0,1.]])
    sz=-np.sign(C[2]);print('eye',C.round(1),'depth sign',sz)      # depth away from the eye
    P=lambda X:(lambda q:q[:2]/q[2])(K@(R@np.array(X,float)+T))
    w,h=int((u[1]-u[0])*s),int((d[1]-d[0])*s);sg=-1 if not top else 1
    a_=np.array([[sg/s,0,u[1] if sg<0 else u[0]],[0,0,v],[0,sz/s,d[0]*sz],[0,0,1]]);M=K@np.c_[R,T]@a_;M/=M[2,2]
    im=Image.open('work/p4r.png').transform((w,h),Image.PERSPECTIVE,M.ravel()[:8],Image.BICUBIC).point(lambda q:min(255,int(255*(q/255)**.6)));im.save(out);return p,R,T
if __name__=='__main__':
    side(LOW,0,'work/p4slow.png');side(TOP,1,'work/p4stop.png')
    o=Image.new('RGB',(1500,4*320))
    y=0
    for f in('slow','stop'):
        i=Image.open(f'work/p4{f}.png')
        for k in(0,1):o.paste(i.crop((k*1460,0,k*1460+1500,310)),(0,y));y+=320
    d=ImageDraw.Draw(o)
    for j in range(4):
        for z in(0,10,20,30,40,50):d.line([(0,j*320+(z+6)*5),(12,j*320+(z+6)*5)],fill=(255,255,0));d.text((14,j*320+(z+6)*5-6),str(z),fill=(255,60,60))
    o.save('work/p4side.png')
