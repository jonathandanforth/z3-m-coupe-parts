import sys; sys.path[:0]=['work/ov','work/w']
from rect import *
from newsurf import Yn
def pan(L,Y,x0,x1,z0,z1,s=.16,g=10):
    X=np.arange(x0,x1,s); Z=np.arange(z0,z1,s); R=[]
    for nm,sd_ in L:
        A=np.zeros((len(Z),len(X),3))
        for n in nm.split('+'):
            o,ok=rect(n,sd_,Y,X,Z); A=np.where((A.sum(-1)==0)[...,None]&ok[...,None],o,A)
        im=Image.fromarray(np.clip(A[::-1]*1.25,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
        for x in np.arange(np.ceil(x0/g)*g,x1,g): u=(x-x0)/s; d.line([(u,0),(u,len(Z))],fill=(0,255,255) if x%50==0 else (0,110,120)); d.text((u+2,2),str(int(x)),fill=(255,255,0))
        for z in np.arange(np.ceil(z0/g)*g,z1,g): v=(z1-z)/s; d.line([(0,v),(len(X),v)],fill=(0,255,255) if z%50==0 else (0,110,120)); d.text((2,v+1),str(int(z)),fill=(255,255,0))
        d.text((60,20),nm,fill=(255,0,0)); R.append(im)
    return R
def cols(P,n,out):
    w=max(p.size[0] for p in P); h=max(p.size[1] for p in P); r=-(-len(P)//n); b=Image.new('RGB',(w*n+4*(n-1),h*r+4*(r-1)))
    for i,p in enumerate(P): b.paste(p,(i%n*(w+4),i//n*(h+4)))
    b.save(out,quality=90); print(b.size)
if __name__=='__main__':
    c=lambda y:(lambda x,z:np.full(np.shape(x),float(y)))
    V=[('z49a+z49b',-1),('z50b+z50a',1),('z17a',-1),('z23',-1)]
    cols(pan(V,c(-536),310,465,500,628),2,'out/hb.jpg'); cols(pan(V,c(-485),450,625,500,628),2,'out/lb.jpg')
