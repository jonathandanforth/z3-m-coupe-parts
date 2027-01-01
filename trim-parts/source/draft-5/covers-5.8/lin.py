import sys,json; sys.path[:0]=['project/w/n9']
import os; cwd=os.getcwd()
from cf14 import *
os.chdir(cwd)
OD=json.load(open('dashboard/source/draft8/cons/odcams.json')); PL=np.load('project/w/n9/place.npy'); SH=np.array([-10.8,0,25.])
def toc(P,M=PL): return np.asarray(P)@M[:3,:3].T+M[:3,3]+SH
def prj(k,X,dz=None):
    j=OD[k]; q=(np.asarray(X)-j['position_mm'])@cv2.Rodrigues(np.array(j['rotation_vector']))[0].T; x=q[:,:2]/q[:,2:]; r=(x**2).sum(1,keepdims=True); return j['focal_px']*x*(1+j['k1']*r)+np.array(j['center_px'])
if __name__=='__main__':
    S6=split(np.load('project/w/n9/p6.npy'))[0]; C=S6.curves(); print({k:round(float(x),1) for k,x in S6.d.items()})
    COL=dict(crease=(0,255,0),urim=(255,0,255),lrim=(255,0,255),joint_l=(0,255,255),joint_r=(0,255,255),lfront=(255,255,0),pfront=(0,128,255),pcurve=(0,128,255),ffl=(255,128,0),ffr=(255,128,0),rjf=(0,255,255),rjr=(0,255,255),hole=(0,0,255),wtop=(0,0,255),wrear=(0,0,255),wrl=(0,0,255),wfr=(0,0,255),led=(0,0,255),lcrease=(0,255,0),rue=(255,128,0),crt=(0,0,255),crf=(0,0,255))
    for a in sys.argv[1:]:
        k,x0,y0,x1,y1,s,g=a.split(','); x0,y0,x1,y1=map(int,(x0,y0,x1,y1)); s=float(s); im=cv2.imread(f'l99/{k}.jpg')[y0:y1,x0:x1]; c=cv2.resize(im,None,fx=s,fy=s,interpolation=3); c=(255*(c/255.)**float(g)).astype(np.uint8)
        for n,cl in COL.items():
            p=prj(k,toc(C[n])); p=((p-[x0,y0]+.5)*s).astype(np.int32); cv2.polylines(c,[p],False,cl,1,16)
        cv2.imwrite(f'l_{k}.png',c)
