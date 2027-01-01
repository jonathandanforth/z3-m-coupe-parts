import cv2,numpy as np,sys
def crop(v,x,y,w,h,k,out,g=.6,clahe=3.,step=50):
    I=cv2.imread(f'project/w/ph/{v}o.png'); c=I[y:y+h,x:x+w]; c=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); l=cv2.cvtColor(c,cv2.COLOR_BGR2LAB); l[:,:,0]=cv2.createCLAHE(clahe,(6,6)).apply((((l[:,:,0]/255.)**g)*255).astype(np.uint8)); c=cv2.cvtColor(l,cv2.COLOR_LAB2BGR)
    for i in range(0,w,step): cv2.line(c,(int(i*k),0),(int(i*k),8),(0,0,255),2); cv2.putText(c,str(x+i),(int(i*k)+2,20),0,.45,(0,0,255),1)
    for i in range(0,h,step): cv2.line(c,(0,int(i*k)),(8,int(i*k)),(0,0,255),2); cv2.putText(c,str(y+i),(10,int(i*k)+5),0,.45,(0,0,255),1)
    cv2.imwrite(out,c)
if __name__=='__main__': a=sys.argv; crop(a[1],*map(int,a[2:6]),float(a[6]),a[7],*(map(float,a[8:9])))
