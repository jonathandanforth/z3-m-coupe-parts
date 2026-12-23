import numpy as np,subprocess,sys
z=np.load('bayN.npz');P,C,N=z['P'],z['C'],z['N']
k=np.unique(np.round(P/2.2).astype(int),axis=0,return_index=True)[1];P,C,N=P[k],C[k],N[k]
m=(P>[-230,-200,-60]).all(1)&(P<[230,190,360]).all(1);P,C=P[m],C[m]
np.savetxt('/tmp/q.txt',P,fmt='%.2f')
names=sys.argv[1].split(',')
r=subprocess.run(['/root/.cache/cad.8k8KfN','/home/claude/cad-1df0/project','--probe',','.join(names)+':/tmp/q.txt'],capture_output=True,text=True);print(r.stdout[-1500:],r.stderr[-800:])
o=open('/tmp/q.txt.out').read().splitlines();print(len(P),len(o),o[:3])
