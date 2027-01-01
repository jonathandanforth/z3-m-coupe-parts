from scanv import Pick
import numpy as np
P=Pick('scan/stack.glb','work/ov/sk.pkl')
A=dict(HL=(586,612),HM=(812,613),HR=(1040,616),GL=(578,840),GM=(806,843),GR=(1037,843),PTL=(430,268),PTR=(1198,294),PBL=(450,963),PBR=(1147,965),V0=(815,216),S1=(691,1055),S5=(1057,1057),LT=(561,1050))
B=dict(RS1=(735,479),RS2=(971,453),RS3=(1112,590),RS4=(1105,746),RS5=(1091,901),RS6=(999,1022),RS7=(862,1036),RS8=(749,950),RS9=(685,804),RS10=(630,656))
S={k:P('a',*v,r=14 if k[0] in 'HG' else 5) for k,v in A.items()}|{k:P('b',*v,r=5) for k,v in B.items()}
M=dict(HL=(65.2,1129.5,633.3),HM=(0,1129.5,633.3),HR=(-65.2,1129.5,633.3),GL=(65.2,1150.2,570.5),GM=(0,1150.2,570.5),GR=(-65.2,1150.2,570.5),PTL=(109.6,1112,736),PTR=(-109.6,1112,736),PBL=(101.3,1165,540),PBR=(-101.3,1165,540))
k=['HL','HM','HR','GL','GM','GR']
def ring(n): # ring centre: average of the rim, not the knob
    u,v=A[n]; r=100 if n[0]=='H' else 88; q=[P('a',u+r*np.cos(t),v+r*np.sin(t),r=5) for t in np.linspace(0,2*np.pi,24,endpoint=False)]; return np.median([x for x in q if x is not None],0)*0+np.mean([x for x in q if x is not None],0)
for n in k: S[n]=ring(n)
a=np.array([S[n] for n in k+['PTL','PTR','PBL','PBR']])*1000; b=np.array([M[n] for n in k+['PTL','PTR','PBL','PBR']],float)
def fit(a,b,s=None):
    ca,cb=a.mean(0),b.mean(0); U,D,Vt=np.linalg.svd((a-ca).T@(b-cb)); d=np.diag([1,1,np.sign(np.linalg.det(U@Vt))]); R=(U@d@Vt).T; q=(D*np.diag(d)).sum()/((a-ca)**2).sum(); q=s or q; return q,R,cb-q*R@ca
q,R,t=fit(a,b); print('scale',q); q,R,t=fit(a,b,1.035); T=lambda p:q*R@(np.asarray(p)*1000)+t
C={n:T(v) for n,v in S.items()}
np.savez('work/ov/sk2car.npz',q=q,R=R,t=t)
if __name__=='__main__':
    for n,v in C.items(): print(n,v.round(1).tolist(),(v-M[n]).round(1).tolist() if n in M else '')
