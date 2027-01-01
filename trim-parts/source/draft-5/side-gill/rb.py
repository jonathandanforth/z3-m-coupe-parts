from rend import *
b=np.load('back2.npz'); body=mesh('body.brep',True); im=[]
for k,g in(('Qa','gill_1'),('Qb','gill_2')):
    q=b[k]; R=cv2.Rodrigues(q[:3])[0]; s=4; r=render([(*body,'grey')],R,q[3:6]*100,q[6]*1000*s,np.array([200,150.])*s,400*s,300*s); p=cv2.resize(cv2.imread(f'shop/{g}.jpg'),None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); im.append(np.hstack([p,r])[100:1160])
cv2.imwrite('rb1.png',im[0][:,300:3000]); cv2.imwrite('rb2.png',im[1])
