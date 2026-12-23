import numpy as np,sys
from PIL import Image,ImageDraw
sys.path.insert(0,'.')
z=np.load('bayA.npz');P,C=z['P'],z['C'];o=np.loadtxt('/tmp/q.txt.out')
def sl(ax,v,s=2.2,h=1.5):
    a,b=[(1,2),(0,2),(0,1)][ax];lo=[-240,-200,-70];hi=[230,200,360];W=int((hi[a]-lo[a])*s);H=int((hi[b]-lo[b])*s)
    I=np.zeros((H,W,3),np.uint8);m=(abs(P[:,ax]-v)<h)&(P[:,a]>lo[a])&(P[:,a]<hi[a]-1)&(P[:,b]>lo[b])&(P[:,b]<hi[b]-1)
    x=((P[m,a]-lo[a])*s).astype(int);y=((hi[b]-P[m,b])*s).astype(int).clip(0,H-1);I[y,x]=C[m]//2+110
    im=Image.fromarray(I);d=ImageDraw.Draw(im)
    for t in range(-240,361,20):
        if lo[a]<t<hi[a]:d.line([((t-lo[a])*s,0),((t-lo[a])*s,8 if t%100 else H)],fill=(90,90,0))
        if lo[b]<t<hi[b]:d.line([(0,(hi[b]-t)*s),(8 if t%100 else W,(hi[b]-t)*s)],fill=(90,90,0))
    d.text((20,12),'XYZ'[ax]+'='+str(v),fill='white');return im
if __name__=='__main__':
    L=[(2,z) for z in(60,85,110,140,170,200,230,260,290)]
    ims=[sl(a,v) for a,v in L];w,h=ims[0].size
    O=Image.new('RGB',(w*3+10,h*3+10))
    for i,im in enumerate(ims):
        d=ImageDraw.Draw(im);d.rectangle([(-128+240)*2.2,(200-104)*2.2,(103+240)*2.2,(200+54)*2.2],outline=(255,0,0));O.paste(im,((i%3)*(w+5),(i//3)*(h+5)))
    O.resize((int(O.width*.62),int(O.height*.62))).save('sl.png')
