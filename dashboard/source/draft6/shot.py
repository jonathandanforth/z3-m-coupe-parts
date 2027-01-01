import sys; sys.argv=['x']
from ov6 import *
c=C['sj'].copy(); c[9]=0
P=parts(); im,e,e2,i=render(P,c,(1211,808)); cv2.imwrite('work/a1.png',im[60:560,0:1211])
c2=C['sw'].copy(); im,*_=render(P,c2,(2048,1152)); cv2.imwrite('work/a2.png',im[240:560,1300:2048])
