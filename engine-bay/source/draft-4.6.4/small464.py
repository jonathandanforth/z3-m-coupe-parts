"""bolts of the front panel seated flat, their clip nuts, and the flat seats in the front panel"""
from apron464 import *
import trimesh
T_=2.4                                                                                  # front panel
NUT=1.2;GAP=.15;SEAT=NUT+.3                                                              # underside of the panel above the sheet
cs=M.CrossSection
def hexa(af,h,ch=.7):
    r=af/3**.5;k=cs([[(r*np.cos(a),r*np.sin(a)) for a in np.radians(np.arange(0,360,60))]]).extrude(h);return k^M.Manifold.cylinder(h+r*2,r*1.0+ (r*2+h)*.0+af/2+.15+ (h-ch)*1.9,af/2+.15-1.9*(r*2+ch),96)if 0 else k^(M.Manifold.cylinder(h-ch,r+.01,r+.01,96)+M.Manifold.cylinder(ch,r+.01,r-1.1,96).translate((0,0,h-ch)))
def bolt(rot):
    """M6 hex flange bolt with washer: washer 20 mm measured in the silver car's photo; seat at height 0"""
    w=cs.circle(10.,120).offset(0).extrude(1.5);w=w^M.Manifold.cylinder(1.5,10.35,9.75,120)
    fl=M.Manifold.cylinder(1.3,6.9,6.3,96).translate((0,0,1.5));h=hexa(10.,5.6).rotate((0,0,rot)).translate((0,0,2.6))
    cup=M.Manifold.cylinder(1.2,2.6,3.5,64).translate((0,0,7.1));sh=M.Manifold.cylinder(17.,3.,3.,64).translate((0,0,-17.+.2))
    tip=M.Manifold.cylinder(1.,2.3,3.,64).translate((0,0,-17.7));k=w+fl+h-cup+sh+tip
    for i in range(10):k=k-(M.Manifold.cylinder(.5,3.3,3.3,64)-(M.Manifold.cylinder(.25,3.,2.62,64)+M.Manifold.cylinder(.25,2.62,3.,64).translate((0,0,.25)))).translate((0,0,-16.4+i*1.))
    return k
def nut(d):
    """sheet metal clip nut: upper leaf on the sheet, bend at distance d toward the front, lower leaf with its threaded collar"""
    z0=GAP;zl=-TH-.3-NUT;y0=-d;P=[(7.5,z0),(7.5,z0+NUT),(y0+.5,z0+NUT)]+[(y0+.5+((z0+NUT-zl)/2)*np.cos(a),(z0+NUT+zl)/2+((z0+NUT-zl)/2)*np.sin(a)) for a in np.radians(np.arange(100,261,16))]+[(y0+.5,zl),(7.5,zl),(7.5,zl+NUT),(y0+.5,zl+NUT)]+[(y0+.5+((z0-zl-NUT)/2)*np.cos(a),(z0+zl+NUT)/2+((z0-zl-NUT)/2)*np.sin(a)) for a in np.radians(np.arange(260,99,-16))]+[(y0+.5,z0)]
    a=sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(P,P[1:]+P[:1]));c=cs([P if a>0 else P[::-1]]).extrude(12.).transform(np.array([[0,0,1,-6.],[1,0,0,0],[0,1,0,0]],float))
    c=c+M.Manifold.cylinder(4.,4.9,4.6,64).translate((0,0,zl-3.8));return c-M.Manifold.cylinder(30,3.15,3.15,64).translate((0,0,-20))
def mir(k,s):return k if s>0 else k.mirror((1,0,0))
def put(k,x,y,dz):f=PF(x,y);f[:,3]+=f[:,2]*dz;return k.transform(f)
def save(k,n):
    m=unman(k);m.export(f'work/n464/light/{n}.stl');m.export(f'work/n464/stl/{n}.stl');print(n,m.is_watertight,len(m.faces),'bodies',len(k.decompose()),round(k.volume()),m.bounds.round(0).tolist());return m
def parts():
    zs=(SEAT+GAP)+T_;b=[put(bolt(r),x,y,zs) for (x,y),r in zip(BOLT,(10,40))];n=[put(nut(d),x,y,0) for (x,y),d in zip(BOLT,(17.5,12.2))]
    save(b[0],'panel-bolt');save(b[1],'panel-bolt-front');save(mir(b[0],-1)+mir(b[1],-1),'panel-bolts-right');save(sum([mir(k,s) for k in n for s in(1,-1)],M.Manifold()),'panel-clip-nuts')
def panel():
    """flat seats for the bolts: heights only, both faces of the sheet together"""
    o={}
    for w_,cap in(('light',0),('stl',19900)):
        t=trimesh.load('project/w/d3/light/front-panel.stl');t.merge_vertices();V=np.asarray(t.vertices);F=t.faces
        near=np.zeros(len(F),bool);c=V[F].mean(1)
        for x,y in BOLT:near|=np.hypot(abs(c[:,0])-x,c[:,1]-y)<30
        v,f=trimesh.remesh.subdivide_to_size(V[F[near]].reshape(-1,3),np.arange(near.sum()*3).reshape(-1,3),2.2,max_iter=14) if 0 else (V,F)
        t=trimesh.Trimesh(v,f,process=True)
        for _ in range(4):                                                             # finer net round the bolts, without open edges
            c=t.vertices[t.faces];e=np.linalg.norm(c-np.roll(c,1,1),axis=2).max(1);g=c.mean(1);q=np.zeros(len(g),bool)
            for x,y in BOLT:q|=(np.hypot(abs(g[:,0])-x,g[:,1]-y)<24)
            q&=e>2.4
            if not q.any():break
            t=split(t,q)
        V=np.asarray(t.vertices).copy()
        N=t.vertex_normals
        for s in(1,-1):
            for (x,y) in BOLT:
                r=np.hypot(s*V[:,0]-x,(V[:,1]-y)/CO);k=np.where(r<23)[0]
                if not len(k):continue
                und=N[k,2]<0;want=PAD(V[k,1])+(SEAT+GAP)/CO+np.where(und,0,T_/CO);w=1-sm((r[k]-11.5)/10.5);V[k,2]+=w*(want-V[k,2])
        t.vertices=V;k=man(t);hole=M.Manifold()
        for s in(1,-1):
            for x,y in BOLT:hole=hole+mir(M.Manifold.cylinder(30,3.4,3.4,48,True).transform(PF(x,y)),s)
        k=k-hole;print('panel',k.status(),k.num_tri(),len(k.decompose()),round(k.volume()));o[w_]=k
        m=unman(k)
        if cap:m=decimate(m,cap)
        m.export(f'work/n464/{w_}/front-panel.stl');print(w_,m.is_watertight,len(m.faces),m.bounds.round(1).tolist())
def split(t,q):
    """halve the longest edge of the chosen triangles; neighbours take part, so the net stays closed"""
    V=list(map(tuple,t.vertices));F=t.faces.tolist();E={};new={}
    P=np.asarray(t.vertices)
    for i in np.where(q)[0]:
        f=F[i];L=[np.linalg.norm(P[f[j]]-P[f[(j+1)%3]]) for j in range(3)]
        for j in range(3):
            if L[j]>2.4:new.setdefault(tuple(sorted((f[j],f[(j+1)%3]))),None)
    V=np.asarray(t.vertices).tolist()
    for e in new:new[e]=len(V);V.append(((P[e[0]]+P[e[1]])/2).tolist())
    G=[]
    for f in F:
        m=[new.get(tuple(sorted((f[j],f[(j+1)%3])))) for j in range(3)];n=sum(x is not None for x in m)
        if n==0:G.append(f);continue
        if n==3:a,b,c=f;x,y,z=m;G+=[[a,x,z],[x,b,y],[z,y,c],[x,y,z]];continue
        while m[0] is None or (n==2 and m[2] is not None and m[1] is None):f=f[1:]+f[:1];m=m[1:]+m[:1]
        a,b,c=f
        if n==1:G+=[[a,m[0],c],[m[0],b,c]]
        else:G+=[[m[0],b,m[1]],[a,m[0],m[1]],[a,m[1],c]]
    return trimesh.Trimesh(np.array(V),np.array(G),process=False)
if __name__=='__main__':parts()
