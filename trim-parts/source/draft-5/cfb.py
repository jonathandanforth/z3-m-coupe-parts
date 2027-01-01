"""Put readings from a photo onto the solved surfaces: pixel -> (x,u,v)."""
from cf import *; import trimesh
v=np.load('u5.npy'); s,q=split(v); C=s.curves()
def grid(f,us): P=np.array([f(u) for u in us]); a,b,_=P.shape; i=np.arange(a*b).reshape(a,b); F=np.vstack([np.c_[i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel()],np.c_[i[:-1,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel()]]); return trimesh.Trimesh(P.reshape(-1,3),F,process=False)
L=grid(s.low,np.linspace(s.uF-8,s.uR,60)); U=grid(s.up,np.linspace(s.uFu-5,s.uR,60))
def panelmesh():
    n=40; X,Y=np.meshgrid(np.linspace(-95,95,n),np.linspace(s.uFu,s.uC,n)); P=np.c_[X.ravel(),Y.ravel(),s.panel(Y.ravel(),X.ravel())]; i=np.arange(n*n).reshape(n,n); return trimesh.Trimesh(P,np.vstack([np.c_[i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel()],np.c_[i[:-1,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel()]]),process=False)
PM=panelmesh()
def ray(i,uv,M,all=False):
    c=cam(i,q[i],s); R=rot(c[:3]); o=-R.T@c[3:6]; d=(np.c_[(np.array(uv,float)-c[7:9])/c[6],np.ones(len(uv))])@R; out=[]
    for k in range(len(uv)):
        h=M.ray.intersects_location([o],[d[k]])[0]; h=h[np.argsort(((h-o)**2).sum(1))] if len(h) else h; out.append(h if all else (h[0] if len(h) else [np.nan]*3))
    return out if all else np.array(out)
def plane(i,uv,ax,val): # hit with a coordinate plane
    c=cam(i,q[i],s); R=rot(c[:3]); o=-R.T@c[3:6]; d=(np.c_[(np.array(uv,float)-c[7:9])/c[6],np.ones(len(uv))])@R; t=(val-o[ax])/d[:,ax]; return o+t[:,None]*d
if __name__=='__main__':
    np.set_printoptions(precision=1,suppress=True)
    P=lambda n,a: print(n,np.round(a,1).tolist())
    P('lock v3',ray(1,[(217,205),(219,190),(225,178),(233,165),(228,158),(209,145),(220,137),(231,130),(245,137),(253,143),(262,153),(275,158),(284,165),(289,177),(300,177),(300,207)],L))
    P('lock v4 A, lip',ray(2,[(298,128),(283,118),(262,84)],L))
    P('pocket v3',ray(1,[(103,125),(104,142),(137,133),(129,120)],L)); P('pocket v4',ray(2,[(257,177),(288,175),(279,154),(250,155)],L))
    P('dimple v4',ray(2,[(145,88),(147,95),(151,104),(165,105),(190,107),(210,107),(232,100),(229,91),(222,81),(212,74),(200,70),(185,69),(165,71),(152,77)],L))
    P('dimple v3',ray(1,[(211,83),(215,94),(225,100.5),(240,102),(260,99),(275,95),(287,88)],L))
    P('slot v4',ray(2,[(192,110),(217,172),(222,118),(250,180),(197,118),(219,118)],L)); P('slot v3',ray(1,[(104,124),(197,101),(205,91)],L))
    P('left notch v4',ray(2,[(91.5,160),(92,149),(89,147),(88,137)],L))
    P('left notch v1',plane(0,[(109,217),(113,203),(131,220),(131,240)],0,s.W(70)))
    P('opening v1 panel',ray(0,[(193,103),(209,97),(232,81),(212,90)],PM)); P('opening v1 shell',ray(0,[(193,103),(209,97),(232,81),(212,90)],U))
    jj=J((330,625),(410,595),(440,610),(515,715),(420,720),(290,600)); P('opening car panel',ray(3,jj,PM)); P('opening car shell',ray(3,jj,U))
    P('window car',ray(3,J((680,1235),(800,1168),(860,1240),(745,1320)),U)); P('lock car',ray(3,J((1000,1215),(1080,1160),(1210,1140),(1290,1230),(1250,1330),(1160,1300)),L))
    P('ribs car low',ray(3,J((780,220),(895,395),(880,200),(965,355)),L))
    P('v1 inner tabs',ray(0,[(270,84),(283,106),(300,105),(293,140)],U)); print('pcurve',np.round(C['pcurve'][::5],1).tolist())
    import json
