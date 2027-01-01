import sys; sys.path[:0]=['project/w/n9']
import v1007 as V,numpy as np,cv2,os
from cf13 import *
v=np.load('project/w/n9/p6.npy'); s,q=split(v)
U=[('project/w/n9/loc_upper.stl',(.6,.6,.62))]; Lo=[('project/w/n9/loc_lower.stl',(.6,.6,.62))]
D='project/w/ref/col/'; o=[]
def one(L,i,im,box,k,g):
    c=cam(i,q[i],s); R=rot(c[:3]); C=-R.T@c[3:6]; r=V.render(L,c[:3],C,c[6],c[7],c[8],im.shape[1],im.shape[0],box,k,bg=(1,1,1)); p=im[box[1]:box[3],box[0]:box[2]]; p=(255*(p/255.)**g).astype('uint8'); p=cv2.resize(p,(r.shape[1],r.shape[0]),interpolation=3)
    e=cv2.Canny(cv2.cvtColor(r,cv2.COLOR_BGR2GRAY),20,50)>0; w=p.copy(); w[e]=(0,0,255); return np.hstack([p,w,r])
a=one(U,0,cv2.imread(D+'c_698_1.jpg'),(5,15,320,255),2.6,.7); b=one(Lo,1,cv2.imread(D+'c_274_3.jpg'),(80,55,395,255),2.6,.6); c_=one(Lo,2,cv2.imread(D+'c_274_4.jpg'),(75,45,390,265),2.6,.6)
cv2.imwrite('sh0.png',a); cv2.imwrite('sh34.png',np.vstack([b,c_])); j=one(U+Lo,3,cv2.imread('project/w/ovl/b.jpg'),(280,100,690,480),2.2,.5); cv2.imwrite('shp.png',j); print(a.shape,j.shape)
