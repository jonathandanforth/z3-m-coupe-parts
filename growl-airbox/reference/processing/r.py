import numpy as np
from PIL import Image
def samp(v,f,c,step=0.7):
    a,b,cc=v[f[:,0]],v[f[:,1]],v[f[:,2]];N=np.cross(b-a,cc-a);ar=np.linalg.norm(N,axis=1)/2;N=N/(2*ar[:,None]+1e-9)
    k=np.ceil(ar/step**2).astype(int).clip(1,400);i=np.repeat(np.arange(len(f)),k);r=np.random.default_rng(0).random((len(i),2));m=r.sum(1)>1;r[m]=1-r[m]
    w=np.c_[1-r.sum(1),r]
    P=(v[f[i]]*w[:,:,None]).sum(1);C=(c[f[i]]*w[:,:,None]).sum(1);return P,C,N[i]
def view(S,R,name=None,px=2.0,pad=10,tex=.5):
    P,C,N=S;Q=P@R.T;n=N@R.T  # rows: right, up, toward
    lo=Q[:,:2].min(0)-pad;hi=Q[:,:2].max(0)+pad;W,H=((hi-lo)*px).astype(int)+2
    x=((Q[:,0]-lo[0])*px).astype(int);y=((hi[1]-Q[:,1])*px).astype(int);o=np.argsort(Q[:,2])
    s=(.35+.65*abs(n@np.array([.3,.4,.86])))[:,None];K=np.clip(s*(tex*C*1.6+(1-tex)*200),0,255).astype(np.uint8)
    K[n[:,2]<0]=K[n[:,2]<0]//2
    I=np.zeros((H,W,3),np.uint8)
    for dx,dy in((1,1),(0,1),(1,0),(0,0)):I[(y[o]+dy).clip(0,H-1),(x[o]+dx).clip(0,W-1)]=K[o]
    # grid ticks 50mm
    for t in range(int(np.ceil(lo[0]/50))*50,int(hi[0]),50):I[:6+ (6 if t%100==0 else 0),int((t-lo[0])*px)]=(255,60,60)
    for t in range(int(np.ceil(lo[1]/50))*50,int(hi[1]),50):I[int((hi[1]-t)*px),:6+(6 if t%100==0 else 0)]=(255,60,60)
    im=Image.fromarray(I)
    if name:im.save(name)
    return im
def sheet(ims,name,cols=3):
    w=max(i.width for i in ims);h=max(i.height for i in ims);n=len(ims);r=-(-n//cols);o=Image.new('RGB',(w*cols,h*r),(40,0,40))
    for k,i in enumerate(ims):o.paste(i,((k%cols)*w,(k//cols)*h))
    if max(o.size)>2000:
        s=2000/max(o.size);o=o.resize((int(o.width*s),int(o.height*s)))
    o.save(name)
