import sys; sys.path[:0]=['work/ov','work/w']
from crops import *; from surf import TL
im=Image.open('up/5444a281.jpg').convert('RGB'); k=1.6
P={}
def a(s,L,ox):
    for n,(x,z,u,v) in L.items(): P[n+str(s)]=(np.array([s*x,float(TL.y(x,z)),z]),((u)/k+ox,v/k+820))
a(1,dict(sbi=(405.5,648.2,520,157),sbo=(502.6,646,324,140),sti=(427,685,485,92),sto=(502.6,682.5,306,68),w=(512.2,696,280,42),c=(387.8,574.5,583,270)),150)
a(-1,dict(sbi=(405.5,648.2,930-800,195),sbo=(502.6,646,1133-800,180),sto=(502.6,682.5,1152-800,112),w=(512.2,696,1183-800,82),c=(387.8,574.5,852-800,297)),1500)
p=fit(P,(0,4600,1500),(0,3100,700),1500,(1008,756),loose=(600,30)); np.save('cJ.npy',p)
from ovt import lamps
if 1: q=np.load('cJ2.npy'); p=q[:9]
G=lamps('taillight',only=['lens','gasket']); ID,Z,N=render(p,G,*im.size); e=edges(ID); A=np.asarray(im).copy(); C=np.array([(0,255,255)]+[(0,255,0) if 'clear' in g[0] else (0,0,255) if 'gasket' in g[0] else (255,255,255) for g in G],np.uint8); A[e]=C[np.maximum(ID,np.maximum(np.roll(ID,1,0),np.roll(ID,1,1)))[e]]; im=Image.fromarray(A)
b=Image.new('RGB',(1700,760)); b.paste(im.crop((130,700,690,1070)).resize((848,560),3),(0,0)); b.paste(im.crop((1440,700,2000,1070)).resize((848,560),3),(852,0)); b.save('out/j2.jpg')
