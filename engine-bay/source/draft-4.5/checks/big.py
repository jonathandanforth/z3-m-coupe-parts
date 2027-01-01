"""Split the largest triangles of a light mesh so that none stands out as its own flat face."""
import numpy as np,struct,sys,heapq
def load(f):
    b=open(f,'rb').read();n=np.frombuffer(b,'<u4',1,80)[0];d=np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')])
    T=np.frombuffer(b,d,n,84)['v'].astype(float);V,i=np.unique(T.reshape(-1,3),axis=0,return_inverse=True);return V,i.reshape(-1,3)
def save(f,V,F):
    T=V[F].astype('<f4');N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);N/=np.maximum(np.linalg.norm(N,axis=1),1e-30)[:,None]
    a=np.zeros(len(F),np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]));a['n']=N;a['v']=T
    open(f,'wb').write(b'\0'*80+struct.pack('<I',len(F))+a.tobytes())
def split(V,F,amax,off=0.0):
    V=[tuple(v) for v in V];F=[tuple(int(x) for x in t) for t in F];A=np.array
    def ar(t):
        a,b,c=(A(V[k]) for k in t);n=np.cross(b-a,c-a);return np.linalg.norm(n)/2,n
    e={}
    for k,t in enumerate(F):
        for j in range(3):e[(t[j],t[(j+1)%3])]=k
    h=[(-ar(t)[0],k) for k,t in enumerate(F)];h=[x for x in h if -x[0]>amax];heapq.heapify(h);sg=1
    while h:
        a0,k=heapq.heappop(h);t=F[k];s,n=ar(t)
        if abs(s+a0)>1e-9 or s<=amax:continue
        L=[np.linalg.norm(A(V[t[j]])-A(V[t[(j+1)%3]])) for j in range(3)];j=int(np.argmax(L))
        a,b=t[j],t[(j+1)%3];c=t[(j+2)%3];m=e.get((b,a))
        if m is None:continue
        u=F[m];d=[x for x in u if x not in(a,b)][0]
        n2=ar(u)[1];nn=n/np.linalg.norm(n);n2=n2/max(np.linalg.norm(n2),1e-12)
        mid=(A(V[a])+A(V[b]))/2
        if nn@n2>.9:mid=mid+off*sg*nn;sg=-sg
        V.append(tuple(mid));q=len(V)-1
        F[k]=(a,q,c);F.append((q,b,c));k2=len(F)-1;F[m]=(b,q,d);F.append((q,a,d));m2=len(F)-1
        for kk in(k,k2,m,m2):
            w=F[kk]
            for y in range(3):e[(w[y],w[(y+1)%3])]=kk
            s=ar(w)[0]
            if s>amax:heapq.heappush(h,(-s,kk))
        e.pop((a,b),0);e.pop((b,a),0)
    return A(V),A(F)
if __name__=='__main__':
    f,o,am,of=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]);V,F=load(f);V2,F2=split(V,F,am,of);save(o,V2,F2);print(len(F),len(F2))
