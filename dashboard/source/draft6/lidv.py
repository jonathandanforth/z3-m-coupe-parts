import pickle,numpy as np; from pods import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt,cv2
d,p=pickle.load(open('project/dash/pods.pkl','rb')); f,a=plt.subplots(1,2,figsize=(18,7)); x,q,_=p.to(p.lid); a[0].plot(x,q,'.-'); a[0].set_aspect('equal')
from view import PHOTO; a[1].imshow(cv2.imread(PHOTO)[...,::-1]); u=proj(p.lid); a[1].plot(u[:,0],u[:,1],'r',lw=1); a[1].set_xlim(1240,1820); a[1].set_ylim(800,500); f.tight_layout(); f.savefig('work/ph/lid.png',dpi=90)
