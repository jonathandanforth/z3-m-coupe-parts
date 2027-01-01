import contextlib,io,sys
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('newplace.py').read().rsplit("if __name__=='__main__':",1)[0])
from cf13 import split as sp13
np.set_printoptions(precision=4,suppress=True)
w=np.load('project/w/n11/w12.npy'); Jn.CUR[:]=w[n0:n0+5]; s,_=Jn.split(w[:n0]); T=newplace(w); os.chdir('project/w/n11')
import importlib
import cf13; s6=cf13.Sh(cf13.g0+np.load('project/w/n9/p6.npy')[:cf13.m]*cf13.sd); 
for n in Jn.XN: setattr(s6,n,0.)
Ho=np.array(s6.rs([52.6],[-43.3])[0]); Hn=np.array(s.rs([52.7],[-36.9])[0]); LR=np.array((254.3389,1148.2753,669.1128)); LA=np.array((-0.6725,0.7096,0.2128)); q0=(LR-PL[:3,3])@PL[:3,:3]; e0=LA@PL[:3,:3]; q1=Hn+(q0-Ho); print('old hole',Ho,'new hole',Hn,'old rim',q0,'new rim',q1,'axis',e0)
K=np.eye(4); K[:3,3]=q1-q0; KM=T@K@np.linalg.inv(PL); CM=T@np.linalg.inv(PL); print('covers place',T.tolist()); print('covers move from 5.7',CM); print('key and lock move from 5.7',KM); print('new lock rim',KM[:3,:3]@LR+KM[:3,3],'axis',KM[:3,:3]@LA, 'moved by',KM[:3,:3]@LR+KM[:3,3]-LR,'turn deg',np.degrees(cv2.Rodrigues(KM[:3,:3])[0].ravel())); np.savez('project/w/n11/place58.npz',T=T,KM=KM,CM=CM,q1=q1,e0=e0)
