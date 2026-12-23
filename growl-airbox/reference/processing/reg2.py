import numpy as np
L=np.load('L.npy',allow_pickle=True).item();S=np.load('S.npy',allow_pickle=True).item()
n=['dome','tabhole','funnel','maf'];A=np.array([L[k][:3] for k in n]);B=np.array([S['C'],S['T'],S['P'][0],S['N'][0]])
def um(A,B,s=None):
    a=A.mean(0);b=B.mean(0);U,D,V=np.linalg.svd((B-b).T@(A-a));E=np.diag([1,1,np.sign(np.linalg.det(U@V))]);R=U@E@V;sc=np.trace(np.diag(D)@E)/((A-a)**2).sum() if s is None else s;return sc,R,b-sc*R@a
for s in(None,46.2,50,52):
    sc,R,t=um(A,B,s);print('scale',round(sc,2));
    for k,a,b in zip(n,A,B):print('  ',k,(sc*R@a+t).round(1),'scan',b.round(1),'err',np.linalg.norm(sc*R@a+t-b).round(1))
sc,R,t=um(A,B)
for k in('funnel','maf'):print(k,'axis in scan',(R@(L[k][3:6]/np.linalg.norm(L[k][3:6]))).round(3),'OD',2*sc*L[k][6])
for k in('stud','ground','knob','label_tl'):print(k,(sc*R@L[k][:3]+t).round(1))
print('mirror?',np.linalg.det(R))
np.save('T.npy',dict(s=sc,R=R,t=t),allow_pickle=True)
