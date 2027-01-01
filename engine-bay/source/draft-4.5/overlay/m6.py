import sys;sys.path[:0]=['work','project/w/s2']
import numpy as np
from PIL import Image,ImageDraw
from scipy.spatial.transform import Rotation as Ro
from ef2 import W
c=np.load('work/camdru.npy');R=Ro.from_rotvec(c[1:4]).as_matrix()
def pr(X):
    q=(np.atleast_2d(X)-c[4:7])@R.T;r=np.stack([q[:,0]/q[:,2],q[:,1]/q[:,2]],1);k=1+c[7]*(r**2).sum(1);return np.c_[c[8]+c[0]*r[:,0]*k,c[9]+c[0]*r[:,1]*k]
if __name__=='__main__':
    im=Image.open('work/web/dru.png').convert('RGB');rim=[(245,-106),(245,115),(-389,122),(-389,-107),(-316,-122),(170,-122)]
    p=pr(np.array([np.ravel(W(u,q,-60.3)) for u,q in rim]));print(p.round(0))
    x0,y0,x1,y1=1050,0,2300,1427;s=1.2;g=im.crop((x0,y0,x1,y1)).resize((int((x1-x0)*s),int((y1-y0)*s))).point(lambda q:min(255,int(255*(q/255)**.6)));d=ImageDraw.Draw(g)
    L=[tuple(((a-x0)*s,(b-y0)*s)) for a,b in p];d.line(L+L[:1],fill=(0,255,255),width=2)
    for Z,col in((195,(255,80,0)),(250,(255,255,0))):
        for X in range(-80,161,40):
            q=pr(np.array([(X,Y,Z) for Y in range(-240,60,20)]));d.line([((a-x0)*s,(b-y0)*s) for a,b in q],fill=col)
            if Z==195:d.text(((q[0,0]-x0)*s,(q[0,1]-y0)*s-14),f'X{X}',fill=col)
        for Y in range(-240,60,40):
            q=pr(np.array([(X,Y,Z) for X in range(-80,161,20)]));d.line([((a-x0)*s,(b-y0)*s) for a,b in q],fill=col)
            if Z==195:d.text(((q[-1,0]-x0)*s,(q[-1,1]-y0)*s-14),f'Y{Y}',fill=col)
    g.save('work/dru_pan.png');print(g.size)
