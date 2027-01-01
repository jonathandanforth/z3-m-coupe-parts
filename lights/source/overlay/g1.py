import sys; sys.path[:0]=['work/ov','work/w']
from newsurf import *
from newface import COVER,HOOD_EDGE; from h2 import L0; COVER=list(L0.exterior.coords)
s=.1; X=np.arange(262,400,s); Z=np.arange(500,630,s); W=[]
for L,sd in (('z49a+z49b',-1),('z50b+z50a',1),('z17a',-1),('z17b',1)):
    A=np.zeros((len(Z),len(X),3))
    for n in L.split('+'):
        o,ok=rect(n,sd,Yn,X,Z); A=np.where((A.sum(-1)==0)[...,None]&ok[...,None],o,A)
    A=A.clip(0,255); A=255*(A/255)**.65
    im=Image.fromarray(A[::-1].astype(np.uint8)); d=ImageDraw.Draw(im); T=lambda q:[((x-X[0])/s,(Z[-1]-z)/s) for x,z in q]
    d.line(T(COVER+COVER[:1]),fill=(255,0,0)); d.line(T(HOOD_EDGE),fill=(0,255,0))
    for x in range(280,400,20): d.line(T([(x,500),(x,503)]),fill=(255,255,0)); d.text(T([(x+.5,503)])[0],str(x),fill=(255,255,0))
    for z in range(510,630,10): d.line(T([(396,z),(400,z)]),fill=(255,255,0)); d.text(T([(391,z+1)])[0],str(z),fill=(255,255,0))
    d.text((20,20),L,fill=(255,255,0)); W.append(im)
w,h=W[0].size; b=Image.new('RGB',(2*w,2*h)); [b.paste(q,(i%2*w,i//2*h)) for i,q in enumerate(W)]; b.resize((2000,int(2000*h/w))).save('out/g1.jpg',quality=92)
