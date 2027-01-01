import sys; sys.path.insert(0,'work/w'); sys.path.insert(0,'work/p')
import os; os.chdir('work/w')
from con3 import M
import numpy as np,cv2
os.chdir('work/p')
from sol import *
from PIL import Image,ImageDraw,ImageFont,ImageOps
v=np.load('cam.npy');f=v[0]*1000;c=v[2:8]*W
im=cv2.cvtColor(np.array(ImageOps.exif_transpose(Image.open('console-out-2026-12-31/bench-IMG_1015.jpg')).convert('RGB')),cv2.COLOR_RGB2BGR);im=(255*(im/255.)**.55).astype(np.uint8);k=1449/1125
t=M('work/w/out/trim.stl');S=9;out=[]
for s,(x0,x1,y0,y1) in((1,(425,555,865,1010)),(-1,(675,805,865,1010))):
    q=cv2.resize(im[int(y0*k):int(y1*k),int(x0*k):int(x1*k)],((x1-x0)*S,(y1-y0)*S),interpolation=cv2.INTER_CUBIC)
    o=q.copy()
    for z,col in((-14.5,(255,200,60)),(-30,(90,230,40))):
        L=np.zeros(q.shape[:2],np.uint8);P=[]
        for p in t.slice(z).to_polygons():
            u=np.array([(proj(c,f,0,(a,b,z))-[x0,y0])*S for a,b in p]);P.append(np.round(u).astype(np.int32))
        cv2.fillPoly(L,P,255);m=L>0;o[m]=(.65*o[m]+.35*np.array(col)).astype(np.uint8);cv2.polylines(o,P,True,col,5,cv2.LINE_AA)
    cv2.putText(o,'Passenger side, from below' if s>0 else 'Driver side, from below',(20,45),0,1.2,(255,255,255),3,cv2.LINE_AA);out.append(o)
cv2.imwrite('work/p/ov.jpg',np.hstack([out[0],np.zeros((out[0].shape[0],16,3),np.uint8),out[1]]),[1,88])
