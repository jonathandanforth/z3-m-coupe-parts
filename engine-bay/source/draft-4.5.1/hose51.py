"""washer hoses: from the double pump up behind the tank, along the outer fender beside the harness, outside of the control unit box (photo T; photo R shows none beside the strut tower)"""
import os,numpy as np,trimesh
from scipy.interpolate import PchipInterpolator,CubicSpline
OUT='work/n51/'
A=[(-342,-201.5,563),(-338.5,-197,563),(-345.4,-153.7,593.5),(-362,-104,622),(-398,-76,645),(-440,-90,657),(-482,-112,672),(-524,-126,694),(-560,-121,716),(-590,-98,729),(-616,-74,738),(-635,-50,746),(-647,-24,750.6),(-656,2,751.4),(-665.5,40,752.2),(-674.5,80,756.3),(-682,120,759.3),(-689,148,759.6),(-697,174,760),(-706,198,760),(-716,226,757),(-722,258,755),(-723,300,755),(-722.5,350,759),(-721,385,766),(-719,410,776)]
B=[(-342,-201.5,576),(-338.5,-197,576),(-340,-146,609.5),(-357,-92,634),(-398,-67,656),(-440,-84,668.5),(-482,-107,683.5),(-524,-121,706),(-562,-114,728),(-596,-90,741),(-626,-63,750.5),(-645.5,-42,754),(-658,-19,755),(-666,5,754),(-675,42,754.5),(-682.5,72,758),(-683,96,766.5),(-674.5,115,766),(-663,130,752),(-650,141,741),(-637,152,732.5),(-624,164,729.5)]
_ap=trimesh.ray.ray_triangle.RayMeshIntersector(trimesh.load('project/w/d3/stl/front-apron-right.stl'))
def onap(P):
    """heights of 0: hose lying on the apron, highest point under its width plus half a millimetre"""
    o=[]
    for x,y,z in P:
        if z==0:
            q=[_ap.intersects_location([[x+a,y+b,900.]],[[0,0,-1.]])[0] for a in(-4,0,4) for b in(-6,0,6)];z=max(k[:,2].max() for k in q if len(k))+4.6
        o.append((x,y,z))
    return o
def curve(P,step):
    P=np.array(P,float);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)**.7)];c=CubicSpline(l,P)(np.linspace(0,l[-1],4000));L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];q=np.linspace(0,L[-1],int(L[-1]/step)+1);return np.stack([np.interp(q,L,c[:,k]) for k in range(3)],1)
def pipe(P,ro,ri,n):
    T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];u=np.cross(T[0],(0,0,1));u/=np.linalg.norm(u);U=[]
    for t in T:u=u-t*(u@t);u/=np.linalg.norm(u);U.append(u)
    U=np.array(U);W=np.cross(T,U);a=np.linspace(0,2*np.pi,n,endpoint=False);k=len(P);R=[(P[:,None]+r*(np.cos(a)[None,:,None]*U[:,None]+np.sin(a)[None,:,None]*W[:,None])).reshape(-1,3) for r in(ro,ri)];V=np.concatenate(R);o=k*n;F=[]
    i=np.arange(k-1)[:,None]*n;j=np.arange(n)[None];J=(j+1)%n;a_,b_,c_,d_=(i+j).ravel(),(i+J).ravel(),(i+n+j).ravel(),(i+n+J).ravel();F+=[np.c_[a_,b_,d_],np.c_[a_,d_,c_],np.c_[a_+o,d_+o,b_+o],np.c_[a_+o,c_+o,d_+o]]
    j=np.arange(n);J=(j+1)%n;e=(k-1)*n;F+=[np.c_[j,j+o,J+o],np.c_[j,J+o,J],np.c_[e+j,e+J+o,e+j+o],np.c_[e+j,e+J,e+J+o]];m=trimesh.Trimesh(V,np.concatenate(F));m.fix_normals();m.invert() if m.volume<0 else None;return m
def pipe2(P,ro,ri,n):
    m=pipe(P,1.,ri,n);V=np.array(m.vertices);d=np.linalg.norm(V[:,None]-P[None],axis=2);k=d.argmin(1);e=d.min(1);o=e<1.5;V[o]=P[k[o]]+(V[o]-P[k[o]])*np.asarray(ro)[k[o]][:,None];m=trimesh.Trimesh(V,m.faces);m.fix_normals();m.invert() if m.volume<0 else None;return m
if __name__=='__main__':
    for n,P in(('washer-hose-main',A),('washer-hose-rear',B)):
        P=onap(P);print([tuple(np.round(p)) for p in P[8:22]]);c=curve(P,3.);m=pipe(c,3.9,2.3,20);m.export(OUT+'fine/'+n+'.stl');q=pipe(curve(P,6.),3.9,2.3,12);q.export(OUT+n+'.stl')
        k=np.gradient(c,axis=0);k/=np.linalg.norm(k,axis=1)[:,None];r=3/np.linalg.norm(np.diff(k,axis=0),axis=1);print(n,m.is_watertight,len(m.faces),len(q.faces),'length',3*len(c),'tightest bend',r.min().round(1),c[r.argmin()].round())
    c=curve(A,.5);l=.5*np.arange(len(c));i=(l>17)&(l<100)
    for step,n,o in((.5,40,OUT+'fine/'),(.9,20,OUT)):
        L=np.arange(17,100.01,step);P=np.stack([np.interp(L,l,c[:,k]) for k in range(3)],1);r=5.9+.75*np.tanh(2.2*np.sin(2*np.pi*(L-17)/3.6-np.pi/2));m=pipe2(P,r,4.05,n);m.export(o+'washer-hose-guard.stl')
    print('guard',m.is_watertight,len(m.faces))
