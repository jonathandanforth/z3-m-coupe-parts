import cv2,numpy as np
from rect import load
T=337.
G={'a':(1.024,{(0,1):(578,287),(1,1):(1165,298),(2,1):(1745,308),(-1,2):(32,855),(0,2):(596,855),(1,2):(1150,862),(2,2):(1690,875),(-1,3):(80,1372),(0,3):(610,1372),(1,3):(1135,1378),(2,3):(1655,1385)}),
'b':(1.024,{(0,0):(295,27),(1,0):(755,22),(2,0):(1215,22),(3,0):(1690,25),(0,1):(255,460),(1,1):(730,465),(2,1):(1210,470),(3,1):(1710,475),(0,2):(200,938),(1,2):(690,950),(2,2):(1212,970),(3,2):(1740,980),(0,3):(135,1470),(1,3):(675,1490)}),
'd':(1.12,{(0,0):(200,335),(1,0):(948,328),(1,1):(980,1062),(0,1):(221,1100),(0,2):(240,1885),(1,2):(1015,1812)})}
def H(k):
    s,g=G[k]; im=load(k); gray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    w=np.array([[c*T,r*T] for c,r in g],float); p=np.array(list(g.values()),float)*s
    h,_=cv2.findHomography(p,w,cv2.RANSAC,12); return h,p,w
if __name__=='__main__':
    for k in 'abd':
        im=load(k);h,p,w=H(k);hi=np.linalg.inv(h)
        q=cv2.perspectiveTransform(p[None],h)[0];print(k,np.round(q-w,1).tolist())
        for c in range(-2,5):
            l=cv2.perspectiveTransform(np.array([[[c*T,y] for y in np.linspace(-1.2*T,4*T,40)]]),hi)[0]
            cv2.polylines(im,[l.astype(int)],0,(0,0,255),2)
            l=cv2.perspectiveTransform(np.array([[[y,c*T] for y in np.linspace(-2*T,4*T,40)]]),hi)[0]
            cv2.polylines(im,[l.astype(int)],0,(0,0,255),2)
        cv2.imwrite(k+'_grid.jpg',im)
    im=load('d')
    cv2.imwrite('d_s.jpg',im)
