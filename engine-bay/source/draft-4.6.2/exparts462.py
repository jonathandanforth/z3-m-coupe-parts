"""small parts of the exhaust side, 4.6.2 (local axes u, q, h): gaskets, 24 studs, 24 nuts, outlet bolts and gaskets, M14 plugs with copper rings, shortened exhaust valve guides"""
import sys;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work']
import manifold462 as X,numpy as np,manifold3d as M,trimesh
from manifold462 import cyl3,slab,HP,QS,QF,B
from sdfkit import man,unman
EF=-81.6;Q=(0,1,0);O='work/p462/';TH=True;FZ=lambda u:np.array([(1,0,0,u),(0,0,1,0),(0,1,0,HP)],float)
def rings(c,ax,z0,z1,r,p,n=28,d=.55):
    """thread, drawn as rings at the real pitch"""
    k=M.Manifold();z=z0
    if not TH:return cyl3(c+ax*z0,ax,z1-z0,r-.1,n=n)
    while z+p<=z1+1e-6:
        k=k+cyl3(c+ax*z,ax,p/2+.01,r-d,r,n)+cyl3(c+ax*(z+p/2),ax,p/2+.01,r,r-d,n);z+=p
    return k
def hexa(c,ax,z0,z1,af,n=6,ch=.9):
    R=af/np.sqrt(3);h=z1-z0;k=cyl3(c+ax*z0,ax,h,R,n=6);return k^M.Manifold.hull(cyl3(c+ax*z0,ax,h-ch,R+.01,n=48)+cyl3(c+ax*(z1-.01),ax,.01,af/2*.95,n=48))
def stadium(a,b,n=96):return M.CrossSection.hull_points([(s*(a-b)+b*np.cos(t),b*np.sin(t)) for s in(-1,1) for t in np.linspace(0,2*np.pi,n)])
def out(n,k):
    import os;d=O+('light/' if TH else 'stl/');os.makedirs(d,exist_ok=True);t=unman(k);t.export(d+n+'.stl');print(n,len(t.faces),t.is_watertight,len(k.decompose()),t.bounds.round(1).tolist(),round(t.volume/1e3,1))
ax=np.array((0,1.,0));UM=(B[1],B[4])
def gaskets():
    K=M.Manifold()
    for um in UM:
        c=M.CrossSection.square((263-16,52-16),True).offset(8,M.JoinType.Round,2,96);r=M.CrossSection()
        for i in(-91,0,91):
            c=c-stadium(25.2,17.6).translate((i,0));r=r+(stadium(28.6,21.)-stadium(25.2,17.6)).translate((i,0))
            for a in(-32,32):
                for b in(-17,17):c=c-M.CrossSection.circle(4.25,40).translate((i+a,b));r=r-M.CrossSection.circle(5.2,40).translate((i+a,b))
        k=M.Manifold.extrude(c,.7).translate((0,0,.3))
        r0=r.offset(-.6,M.JoinType.Round,2,64);k=k+M.Manifold.extrude(r,.94).translate((0,0,.18))+M.Manifold.extrude(r0,1.3);K=K+k.transform(np.array([(1,0,0,um),(0,0,1,QS),(0,1,0,HP)],float))
    out('exhaust-gaskets',K)
def studs():
    S=N=M.Manifold()
    for um in UM:
        for i in(-91,0,91):
            for a in(-32,32):
                for b in(-17,17):
                    c=np.array((um+i+a,EF,HP+b));S=S+cyl3(c-ax*20.5,ax,33.8,3.45,n=28)+cyl3(c-ax*28,ax,.61,2.7,3.2,28)+rings(c,ax,-27.4,-20.3,3.45,1.,20)+cyl3(c-ax*27.45,ax,11,2.95,n=28)+cyl3(c+ax*13.2,ax,.8,3.45,2.8,28)
                    f=np.array((c[0],QF,c[2]));a_=-ax;n=M.Manifold.hull(cyl3(f,a_,1.1,7.,n=48)+cyl3(f+a_*1.1,a_,.9,6.5,n=48))+hexa(f,a_,1.,9.,11.)
                    N=N+(n-cyl3(f-a_,a_,13,3.52,n=28)-cyl3(f+a_*8.3,a_,1,3.5,4.1,28))
    out('exhaust-manifold-studs',S);out('exhaust-manifold-nuts',N)
def outlets():
    K=G=M.Manifold();TO=X.TO
    for k in('front','rear'):
        c,d,BL=X.bolts(k);a,b=X.frame(d)
        for p in BL:
            s=cyl3(p-d*(TO+.2),d,TO+.2+39.9-TO-.9,4.4,n=32)+cyl3(p-d*(TO+.05),d,TO+4,5.,n=32)+rings(p,d,4.,24.,5.,1.5,32,.8)+cyl3(p+d*23.9,d,1.,4.4,3.7,32)
            h=M.Manifold.hull(cyl3(p-d*TO,-d,4.6,8.,n=48)+cyl3(p-d*TO,-d,6.,6.8,n=48));K=K+s+h
        t=np.linspace(0,2*np.pi,240,endpoint=False);ci=np.c_[np.cos(t),np.sin(t)];V=[np.array(((p-c)@a,(p-c)@b)) for p in BL]
        o=M.CrossSection.hull_points(np.vstack([v+(X.RC-.8)*ci for v in V]+[(X.RD-.8)*ci]))-M.CrossSection.circle(25.6,96)
        for v in V:o=o-M.CrossSection.circle(5.4,40).translate(v)
        r=M.CrossSection.circle(31.,120)-M.CrossSection.circle(25.6,120);g=M.Manifold.extrude(o,.9).translate((0,0,.3))+M.Manifold.extrude(r,1.5)
        G=G+g.transform(np.c_[a,b,d,c+d*.0])
    out('exhaust-flange-bolts',K);out('exhaust-outlet-gaskets',G)
def plugs():
    P=R=M.Manifold()
    for k in('front','rear'):
        um=B[X.PATH[k]['c'][1]-1];us,sg=X.sidebits(k);c=np.array((um+45.5*sg,QF,HP+sg));a=-ax
        R=R+cyl3(c,a,1.5,9.,n=48)-cyl3(c-a,a,4,7.1,n=48)
        P=P+cyl3(c-a*4.6,a,6.2,7.,n=40)+M.Manifold.hull(cyl3(c+a*1.5,a,2.2,10.5,n=56)+cyl3(c+a*1.5,a,2.8,9.9,n=56))+hexa(c,a,4.2,10.5,17.)
    out('exhaust-manifold-plugs',P);out('exhaust-manifold-plug-rings',R)
def guides(sub):
    from lo import lo
    import export_port as E
    m=lo('valve-guides','project/w/d3/%s/'%sub);v=m.vertices.copy();A=E.AX;n=0
    import trimesh.graph as g
    m.merge_vertices();v=m.vertices.copy();lab=g.connected_component_labels(m.edges,node_count=len(v))
    for i in range(lab.max()+1):
        j=lab==i
        if v[j,1].mean()>0:continue
        uc=min((b+s*18.6 for b in B for s in(-1,1)),key=lambda u:abs(u-v[j,0].mean()));s=(v[j]-np.array((uc,-E.VQ,E.VH)))@A;lo_=s.min();q=s<(lo_+s.max())/2;d=np.where(q,(E.GT-lo_),0.);v[j]+=d[:,None]*A;n+=1
    t=trimesh.Trimesh(v,m.faces,process=False);t.export(O+sub+'/valve-guides.stl');print('guides',n,t.is_watertight,t.bounds.round(1).tolist())
if __name__=='__main__':
    import os;os.makedirs(O,exist_ok=True)
    for TH in(True,False):
        for f in(gaskets,studs,outlets,plugs):f()
    guides('stl');guides('light')
