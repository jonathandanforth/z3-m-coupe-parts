import sys; sys.path[:0]=['project/w/n9','project/w/n9/cad']
import v1007 as V,numpy as np,cv2,os
from lockpos import bx,BKK,BX
os.chdir('project/w/n9'); C='project/w/n9/car/trim_steering_column_cover_'
L=[(C+'upper.stl',(.55,.55,.57)),(C+'lower.stl',(.62,.58,.5))]
k=3.2; b=(720,140,1040,470); im=V.render(L,V.pc[:3],V.pc[3:6],V.pc[6],2576/2,1449/2,2576,1449,(b[0]-60,b[1]-60,b[2]+60,b[3]+60),k,V.pc[7]); q=int(60*k); im=im[q:-q,q:-q]
ph=cv2.imread('project/w/n6/look/console-free-IMG_1007.jpg')[b[1]:b[3],b[0]:b[2]]; ph=(255*(ph/255.)**.55).astype(np.uint8); ph=cv2.resize(ph,(im.shape[1],im.shape[0]),interpolation=3)
def edge(r,p):
    g=cv2.cvtColor(r,cv2.COLOR_BGR2GRAY); e=cv2.Canny(g,18,45)>0; o=p.copy(); o[e]=(0,230,255); return o
cv2.imwrite('o1007.png',np.hstack([ph,edge(im,ph),im]))
p=cv2.imread('bk.png'); H,W=p.shape[:2]; f=bx[6]; r=V.render(L,bx[:3],bx[3:6],f,605,454,1210,908,(BX,0,BX+W/BKK,H/BKK),BKK); r=cv2.resize(r,(W,H)); r=r[:620]; p=p[:620]; cv2.imwrite('obk.png',np.hstack([p,edge(r,p),r])); print(ph.shape,p.shape)
