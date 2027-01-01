import numpy as np
from scipy.optimize import least_squares
S={n:np.load(f'project/w/scan/{n}g.npz')['P'].astype(float) for n in 'RW'}
pts=[]
for n in 'RW':
    for s in(1,-1):
        P=S[n];k=(P[:,1]>2720)&(P[:,1]<2990);x=P[k,0]*s;z=P[k,2];y=P[k,1]
        for a in np.arange(-206,14,4):
            t=np.degrees(np.arctan2(z-285,x-278));t=np.where(t>90,t-360,t);r=np.hypot(x-278,z-285);q=(np.abs(t-a)<2)&(r>90)&(r<185)&(z<380)
            if q.sum()<60: continue
            R=np.median(r[q]);i=np.subtract(*np.percentile(r[q],[75,25]))
            if i<14: pts.append((n,s,a,278+R*np.cos(np.radians(a)),285+R*np.sin(np.radians(a)),i))
A=np.array([p[3:5] for p in pts]);lab=np.array([p[0]+('l' if p[1]>0 else 'r') for p in pts])
def f(p,A=A):
    c,d,a,b,t,n=p;u=A-[c,d];C,Z=np.cos(t),np.sin(t);X=u[:,0]*C+u[:,1]*Z;Y=-u[:,0]*Z+u[:,1]*C
    return (((np.abs(X)/a)**n+(np.abs(Y)/b)**n+1e-12)**(1/n)-1)*np.hypot(X,Y)
for sel,nm in((np.ones(len(A),bool),'all'),(np.char.startswith(lab,'R'),'rear scan'),(lab=='Rl','Rl'),(lab=='Rr','Rr')):
    r=least_squares(lambda p:f(p,A[sel]),[272,285,150,125,-.4,2.3],loss='soft_l1',f_scale=4,bounds=([240,250,120,100,-1.2,1.8],[300,300,190,150,.3,4]))
    p=r.x;q=np.linspace(0,2*np.pi,2000);c,d,a,b,t,n=p;X=a*np.sign(np.cos(q))*np.abs(np.cos(q))**(2/n);Y=b*np.sign(np.sin(q))*np.abs(np.sin(q))**(2/n);x=c+X*np.cos(t)-Y*np.sin(t);z=d+X*np.sin(t)+Y*np.cos(t)
    print(nm,sel.sum(),p.round(2),'rms',np.sqrt((f(p,A[sel])**2).mean()).round(1),'x',x.min().round(),x.max().round(),'z',z.min().round(),z.max().round())
    if nm=='all':np.save('oval.npy',p)
for L in sorted(set(lab)):print(L,(lab==L).sum(),np.median(f(np.load('oval.npy'),A[lab==L])).round(1))
# tips
for y0,y1 in((3070,3100),(3100,3130),(3130,3160),(3160,3185)):
    for n in'RW':
        for s in(1,-1):
            P=S[n];k=(P[:,1]>y0)&(P[:,1]<y1)&(P[:,0]*s>235)&(P[:,0]*s<400)&(P[:,2]<300)&(P[:,2]>170);x=P[k,0]*s;z=P[k,2];o=[]
            for u in range(244,392,6):
                q=np.abs(x-u)<3
                if q.sum()>15:o.append((u,np.percentile(z[q],8)))
            o=np.array(o)
            if len(o)<12: continue
            g=lambda p:np.minimum(np.where(np.abs(o[:,0]-p[0])<34,p[2]-np.sqrt(np.maximum(34**2-(o[:,0]-p[0])**2,0)),300),np.where(np.abs(o[:,0]-p[0]-p[1])<34,p[2]-np.sqrt(np.maximum(34**2-(o[:,0]-p[0]-p[1])**2,0)),300))-o[:,1]
            r=least_squares(g,[280,74,243],loss='soft_l1',f_scale=4,diff_step=.01);print(y0,n,s,'x',r.x[0].round(),(r.x[0]+r.x[1]).round(),'z',r.x[2].round(),'med res',np.median(np.abs(r.fun)).round(1),'lowest',o[:,1].min().round())
