import numpy as np
from scipy.optimize import least_squares
from PIL import Image,ImageDraw
B=[143.4-91*i for i in range(6)]
LOW=[(240,330,824,912),(334,427,828,914),(476,569,833,917),(575,666,837,921),(718,808,840,925),(815,906,844,930),(958,1047,848,934.5),(1055,1143.5,851,937.5),(1196,1286,857,942),(1295,1385,859.5,946),(1439,1530,866,952),(1539,1630,869.5,956)]
TOP=[(189,273.5,650.5,727.5),(281,366,653.5,731),(415,501.5,657.5,735.5),(508.5,595,660.5,739),(647,731.5,665,743.5),(739.5,824.5,668.5,746.5),(873,958.5,673.5,750),(966,1049.5,676,753),(1101,1184.5,680,758),(1192,1278,683,761),(1327,1415,686.5,765),(1422,1509,690,768.5)]
PL=([((162,789),(121,937)),((728.5,822.5),(716,942.5)),((1384,846),(1391.5,967)),((1432,848),(1440,968.5))],[((1600,665.5),(1615,803.5)),((381.5,641),(357.5,749)),((421.5,642),(400,750))])
A=np.linspace(0,2*np.pi,73)
def solve(L,top):
    L=np.array(L,float)
    U=lambda d:[B[k//2]+(d if k%2==0 else -d) for k in range(12)] if not top else [B[5-k//2]+(-d if k%2==0 else d) for k in range(12)]
    def H(p):return np.array([[p[0],p[1],p[2]],[p[3],p[4],p[5]],[p[6]*1e-4,p[7]*1e-4,1]])
    def pr(p,X):q=np.c_[X,np.ones(len(X))]@H(p).T;return q[:,:2]/q[:,2:]
    def f(p):
        r=[];D=p[8]/2
        for u,l in zip(U(p[9]),L):
            q=pr(p,np.c_[u+D*np.cos(A),D*np.sin(A)]);r+=[q[:,0].min()-l[0],q[:,0].max()-l[1],q[:,1].min()-l[2],q[:,1].max()-l[3]]
        for a,b in PL[int(top)]:
            Hi=np.linalg.inv(H(p));g=lambda x:(lambda q:q[0]/q[2])(Hi@np.array([*x,1.]));r.append((g(a)-g(b))*2.6)
        r.append((p[8]-34.)*8)
        return r
    s=-1 if not top else 1
    r=least_squares(f,[2.6*s,0,900,0,2.5*s if 0 else -2.5,L[:,2:].mean(),0,0,34.3,18.6],loss='soft_l1',f_scale=1.);return r.x,np.array(f(r.x)),H(r.x),pr
def rect(L,top,out,s=5,u=(-360,232),v=(-34,34)):
    """v>0 = up in the picture; for the low carrier up is +q, for the top one -q"""
    p,r,H,pr=solve(L,top);print('D %.2f half spacing %.2f  leftover px med %.2f max %.2f'%(p[8],p[9],np.median(abs(r)),abs(r).max()))
    w,h=int((u[1]-u[0])*s),int((v[1]-v[0])*s);sg=-1 if not top else 1
    # output pixel (x,y) -> (U,V)
    a=np.array([[sg/s,0,u[1] if sg<0 else u[0]],[0,-1/s,v[1]],[0,0,1]]);M=H@a;M/=M[2,2]
    im=Image.open('work/p4r.png').transform((w,h),Image.PERSPECTIVE,M.ravel()[:8],Image.BICUBIC);im.save(out);return p,H
if __name__=='__main__':
    rect(LOW,0,'work/p4low.png');rect(TOP,1,'work/p4top.png')
    o=Image.new('RGB',(1500,4*350+0));y=0
    for f in('low','top'):
        i=Image.open(f'work/p4{f}.png');
        for k in(0,1):o.paste(i.crop((k*1460,0,k*1460+1500,340)),(0,y));y+=350
    d=ImageDraw.Draw(o)
    o.save('work/p4rec.png')
