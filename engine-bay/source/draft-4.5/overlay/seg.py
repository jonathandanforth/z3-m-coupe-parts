import numpy as np
from PIL import Image
from scipy import ndimage as nd
import contourpy
def outline(src,seed,th,box=None):
    im=np.asarray(Image.open(src).convert('L').filter(__import__('PIL.ImageFilter',fromlist=['x']).GaussianBlur(1.))).astype(float);m=im<th
    if box is not None:
        k=np.zeros_like(m);k[box[1]:box[3],box[0]:box[2]]=1;m&=k
    m=nd.binary_opening(m,iterations=3);l,_=nd.label(m);m=l==l[seed[1],seed[0]];m=nd.binary_fill_holes(m);c=max(contourpy.contour_generator(z=nd.gaussian_filter(m.astype(float),1.2)).lines(.5),key=len);return m,c
if __name__=='__main__':
    m5,c5=outline('web/w5.png',(900,560),100,(60,0,2048,740));m0,c0=outline('web/w0.png',(1700,350),88)
    np.savez('outl.npz',c5=c5,c0=c0)
    from PIL import ImageDraw
    for s,c,o in(('web/w5.png',c5,'web/s5.png'),('web/w0.png',c0,'web/s0.png')):
        i=Image.open(s).convert('RGB').point(lambda v:min(255,int(255*(v/255)**.6)));d=ImageDraw.Draw(i);d.line([tuple(q) for q in c],fill=(255,40,40),width=3);i.thumbnail((1900,1900));i.save(o)
