"""foot of the intake manifold 4.6.3: new flange on the head's leaning face, runners joined to it, seals, sleeves and nuts turned with it. Writes local work/p463/{stl,light}.
Old flange stood upright at q 83.8. What lies outside the cut plane (plenum, injector seats, covers) is unchanged."""
import sys,os;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','work'];sys.argv=['x']
import numpy as np,manifold3d as M,trimesh
from lo import lo
from sdfkit import man,unman
from block45 import C
import intake463 as I
from dec63 import good,dec
N=np.array((0,np.cos(np.pi/4),np.sin(np.pi/4)));P=np.array((0,113.,285.));V=np.array((0,-N[2],N[1]))
OLD={97.9:256.5,6.9:278.5,-84.1:256.5,-175.1:278.5,-266.1:256.5,-357.1:272.5,188.9:273.5}
def solid_(t):
    """every shell with its own sign: outer shells added, hollows taken out"""
    pos=[];neg=[]
    for b in t.split(only_watertight=False):
        q=M.Mesh(np.asarray(b.vertices,'f4'),np.asarray(b.faces,'u4'));q.merge();k=M.Manifold(q)
        if k.status()!=M.Error.NoError:print('bad shell',len(b.faces));continue
        if b.volume>0:pos.append(k)
        else:
            f=np.asarray(b.faces)[:,::-1];q=M.Mesh(np.asarray(b.vertices,'f4'),np.asarray(f,'u4'));q.merge();neg.append(M.Manifold(q))
    g=M.Manifold.batch_boolean(pos,M.OpType.Add);return g-M.Manifold.batch_boolean(neg,M.OpType.Add) if neg else g
def track(hw,r,n,m=96):
    a=np.linspace(0,2*np.pi,m,endpoint=False);c,s=np.cos(a),np.sin(a);return np.c_[np.where(c>=0,hw,-hw)+r*c,r*s,np.full(m,n)]
def place(p,u0):
    T=I.frame(u0);return p@T[:,:3].T+T[:,3]
def hull(*ps):return M.Manifold.hull_points(np.vstack(ps).astype('f4'))
def sections(t):
    s=t.section(plane_origin=P,plane_normal=N);o=[]
    for e in s.discrete:
        e=np.asarray(e)
        if e[:,1].max()<150 and e[:,1].min()>90:o.append(e)
    R={}
    for b in I.BORE:
        k=[e for e in o if abs((e[:,0].min()+e[:,0].max())/2-b)<12];k.sort(key=lambda e:np.ptp(e[:,0]));R[b]=(k[-1],k[0])
    return R
def outline(nn=128):
    # rings round the ports, bosses of the studs, webs
    fl=M.CrossSection()
    for u in I.BORE:fl=fl+M.CrossSection.hull(M.CrossSection.circle(18.6,nn).translate((u-15.8,0))+M.CrossSection.circle(18.6,nn).translate((u+15.8,0)))
    for u,s in I.ST_:
        fl=fl+M.CrossSection.circle(10.6,nn).translate((u,s));d=9. if u<188 else -9.
        near=[b for b in I.BORE if abs(b-u)<60]
        for b in near:fl=fl+M.CrossSection.hull(M.CrossSection.circle(7.5,64).translate((u,s))+M.CrossSection.circle(9.,64).translate((b+np.sign(u-b)*26.,np.sign(s)*4.)))
    fl=fl.offset(-4.,M.JoinType.Round,2.,64).offset(4.,M.JoinType.Round,2.,64) if 0 else fl.offset(5.,M.JoinType.Round,2.,64).offset(-5.,M.JoinType.Round,2.,64)
    return fl
def foot(t,nn=128):
    S=sections(t);half=M.Manifold.cube((600.,70.,150.)).translate((-400,62.,215.))                                 # old foot: box cut by the plane
    K=solid_(t);b=half.trim_by_plane(tuple(-N),float(-N@P));K=K-b;K=sorted(K.decompose(),key=lambda x:-x.volume());print('left after the cut',[round(x.volume()/1e3,1) for x in K[:4]]);K=K[0]
    add=M.Manifold();cut=M.Manifold()
    for u in I.BORE:
        a,c=S[u];a2=a+N*2.;c2=c+N*2.5
        add=add+hull(place(track(15.8,18.0,3.),u),place(track(15.8,17.6,9.),u),a+N*.0,a2)
        cut=cut+hull(place(track(15.8,12.25,-.5),u),place(track(15.8,12.25,6.),u),c,c2)
    fl=outline(nn)
    T=I.frame();f1=M.Manifold.extrude(fl,11.).translate((0,0,.25))+M.Manifold.extrude(fl.offset(-1.,M.JoinType.Round,2.,64),12.).translate((0,0,.25));add=add+f1.transform(T)
    for u,s in I.ST_:cut=cut+C(I.pt(u,s,-1.),I.DIR,16.,6.75,n=64)+C(I.pt(u,s,12.25),I.DIR,20.,8.6,n=64)                     # holes for the sleeves, room for the nuts
    K=K+add-cut
    for u in I.BORE:
        gr=M.CrossSection.hull(M.CrossSection.circle(17.,nn).translate((-15.8,0))+M.CrossSection.circle(17.,nn).translate((15.8,0)))-M.CrossSection.hull(M.CrossSection.circle(14.2,nn).translate((-15.8,0))+M.CrossSection.circle(14.2,nn).translate((15.8,0)))
        K=K-M.Manifold.extrude(gr,3.3).transform(I.frame(u))
    K=sorted(K.decompose(),key=lambda x:-x.volume());print('bodies',[round(x.volume()/1e3,1) for x in K[:4]]);return K[0]
def seal(u,nn=128):
    o=lambda r:M.CrossSection.hull(M.CrossSection.circle(r,nn).translate((-15.8,0))+M.CrossSection.circle(r,nn).translate((15.8,0)));g=M.Manifold()
    for a,b,z0,z1 in((16.9,14.3,.5,3.2),(16.5,14.7,.05,.5)):g=g+M.Manifold.extrude(o(a)-o(b),z1-z0+.02).translate((0,0,z0))
    return g.transform(I.frame(u))
def turned(n):
    """sleeves and nuts: from the upright face (q 83.6) onto the leaning one, each at its measured place"""
    out=[]
    for b in lo(n).split(only_watertight=False):
        c=(b.bounds[0]+b.bounds[1])/2;u,s=min(I.ST_,key=lambda e:abs(e[0]-c[0]));v=np.array(b.vertices);z=v[:,1]-83.6;v[:,1]+=np.where(z>6.,13.9,0.);out.append(trimesh.Trimesh(place(np.c_[v[:,0]-(c[0]-u)-0*u,v[:,2]-c[2]+s,v[:,1]-83.6],0.),np.asarray(b.faces)[:,::-1] if np.linalg.det(I.frame()[:,:3]@np.array([[1,0,0],[0,0,1],[0,1,0]]))<0 else b.faces,process=False))
    return trimesh.util.concatenate(out)
if __name__=='__main__':
    for d in('stl','light'):
        s=[seal(u,128 if d=='light' else 64) for u in I.BORE];s=unman(sum(s[1:],s[0]));s.export('work/p463/%s/intake-port-seals.stl'%d);print('seals',len(s.faces),s.is_watertight)
        for n in('intake-stud-sleeves','manifold-nuts'):x=turned(n);x.export('work/p463/%s/%s.stl'%(d,n));print(n,x.is_watertight,x.volume>0,x.bounds.round(1).tolist())
