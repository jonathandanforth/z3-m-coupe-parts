import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
# arch edge from the owner's scans, taken up to Z 640: outermost yellow point rearward of the wheel by height
pts=[]
for n in('old_left','whole_left'):
    d=np.load(f'/tmp/w/n/loc_{n}.npz'); A,c=d['A'],d['c'].astype(int); y=(c[:,0]-c[:,2]>50)&(c[:,1]-c[:,2]>30); A=A[y]
    print(n); 
    for z in range(200,700,20):
        q=A[(abs(A[:,2]-z)<8)&(A[:,1]>2600)&(A[:,1]<2950)&(A[:,0]>600)]
        if len(q)<8: continue
        x=np.percentile(q[:,0],97); k=q[q[:,0]>x-25]; print(z,'x97',round(x),'front edge y',round(np.percentile(k[:,1],3)),end=' | ')
    print()
E=np.load('/tmp/w/curved/edge.npy'); 
fold=np.array([(-124,33),(-103,88),(-79,135),(-42,176),(12,214),(72,240),(142,258),(209,259)],float)
crest=np.array([(213,276),(188,289),(145,289),(96,270),(47,239),(-1,214),(-44,182),(-77,141),(-103,94),(-122,40)],float)
Ex=np.r_[E,[[843,400],[844,430],[843,460]]]; f=np.linspace(0,len(Ex)-1,2000); Ee=np.array([np.interp(f,np.arange(len(Ex)),Ex[:,i]) for i in(0,1)]).T; T=cKDTree(Ee)
for nm,C in(('fold',fold),('crest',crest)):
    for s in(.55,.6,.65,.7,.75,.8,.85,.9,1.0):
        def f(p): a=p[0]; R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]); q=(C*[-1,-1]*s)@R.T+p[1:]; return T.query(q)[0]
        o=min((least_squares(f,[a,760+dx,370+dz]) for a in(-.2,0,.2) for dx in(-30,0,30) for dz in(-20,20,60)),key=lambda o:o.cost); print(nm,s,'rms',round(np.sqrt(2*o.cost/len(C)),1),'rot',round(np.degrees(o.x[0]),1),'at',o.x[1:].round())
