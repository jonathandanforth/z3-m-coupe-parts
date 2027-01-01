import pickle,numpy as np
from scipy.spatial.transform import Rotation as Ro
OFF=np.array([0,26.,-4.]); AX=np.array([0,1191.,0]); TH=np.radians(3.5)
def rot(P,a=TH,c=AX): P=np.asarray(P,float)-c; ca,sa=np.cos(a),np.sin(a); return np.c_[P[:,0]*ca+P[:,1]*sa,-P[:,0]*sa+P[:,1]*ca,P[:,2]]+c
def pts():
    C0,X0,_=pickle.load(open('work/ov/ba_final.pkl','rb')); C1,X1,_,t=pickle.load(open('work/ov/by_4_3.5.pkl','rb')); return C0,{n:v+OFF for n,v in X0.items()},C1,{n:v+OFF for n,v in X1.items()}
if __name__=='__main__':
    C0,A,C1,B=pts()
    skip={'LVc','ALb','WL','WR','WD','EC','WB'}
    for n in A:
        if n in skip or n[:2]=='RS': continue
        print(f'{n:4s}',A[n].round(0),'->',B[n].round(0),'d',(B[n]-A[n]).round(0),'vs rigid',(B[n]-rot(A[n:=n][None])[0]).round(0))
