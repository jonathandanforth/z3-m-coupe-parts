"""4.6.3: parts that meet the redrawn front of the head: head gasket, chain tensioner, studs, upper timing case with nuts and plugs, foot of the camshaft adjuster, bolts of the lower case, two plugs of the head. Local axes, work/p463/{stl,light}"""
import sys,os;sys.path[:0]=['project/w/s3','project/w/cad3/sheets','project/w/cad3','work']
import numpy as np,trimesh,manifold3d as M
import head463 as HD,gask45 as GK,case463 as CS
from gask45 import stud,rot
from lo import lo
from headfin_mm import mm
from sdfkit import man,unman,decimate
from scipy.interpolate import RBFInterpolator
O='work/p463/';[os.makedirs(O+d,exist_ok=True) for d in('stl','light')]
UR=HD.UR;HB=HD.HB;SC=HD.SC
def put(k,n,c1=17500,c2=40000):
    t=unman(k);print(n,len(t.faces),t.is_watertight,t.bounds.round(1).tolist(),round(t.volume/1e3,2),len(k.decompose()),flush=True)
    for d,c in(('light',c2),('stl',c1)):
        q=t if len(t.faces)<=c else decimate(t,c,.25);q.export(O+d+'/'+n+'.stl')
def gasket():
    s=open(GK.__file__).read();s=s[s.index('def gasket('):s.index('def rot(')];a=s.index("    k=M.Manifold.extrude(");g=dict(GK.__dict__);exec(s[:a]+"    return sm(pts,3.,4)\n",g);old=M.CrossSection([np.array(g['gasket']())])      # outline on the block as in photo 3, u q
    sq=lambda u0,u1,q0,q1:M.CrossSection.square((u1-u0,q1-q0)).translate((u0,q0));dk=HD.cs_(HD.DK)
    out=(old^sq(-400,196,-200,200))+CS.TP.offset(-.4,M.JoinType.Round,2.,48)+(dk^sq(184,203,-100,80))+(dk^sq(166,190,-78,62));out=out.offset(1.5,M.JoinType.Round,2.,48).offset(-3.,M.JoinType.Round,2.,48).offset(1.5,M.JoinType.Round,2.,48)
    h=trimesh.load('work/h463_raw.stl');k=man(h);c=k.slice(HB+.35);op=(dk.offset(.5)-c).offset(-.75,M.JoinType.Round,2.,48).offset(1.15,M.JoinType.Round,2.,48)
    op=op-dk.offset(3)+(op^dk.offset(-2.5));sq2=sq(-400,300,-200,200)
    for b in HD.BORE:op=op-M.CrossSection.circle(44.6,160).translate((b,0))+M.CrossSection.circle(43.9,160).translate((b,0))
    two=out-op;g=M.Manifold.extrude(two,1.2).translate((0,0,HB-1.3));bead=None
    for b in HD.BORE:                                                                                        # bead round each bore
        r=(M.CrossSection.circle(46.2,160)-M.CrossSection.circle(44.1,160)).translate((b,0))^two;r=M.Manifold.extrude(r,1.35).translate((0,0,HB-1.35));g=g+r
    return max(g.decompose(),key=lambda x:x.volume())
def tensioner():
    """screwed into the tower from outside: closed end, 32 mm hexagon, sealing ring, 26 mm thread, body and piston. Axis along q"""
    u,h=HD.TB;o=(u,-163.,h);d=(0,1,0);th=[]
    for i in range(20):a=33.6+i*1.5;th+=[(a,12.1),(a+.55,12.95),(a+.8,12.95),(a+1.35,12.1)]
    k=rot(o,d,[(0,0),(0,9.6),(.9,10.5),(22.,10.5),(22.,0)],n=96)+(rot(o,d,[(21.5,0),(21.5,15.2),(22.8,18.475),(30.4,18.475),(30.4,0)],n=6)^rot(o,d,[(21.,0),(21.,15.),(23.4,18.6),(31,18.6),(31,0)],n=96))
    k=k+rot(o,d,[(30.3,0),(30.3,16.6),(33.,16.6),(33.,0)],n=96)+rot(o,d,[(32.5,0),(32.5,12.)]+th+[(66.,11.2),(66.,0)],n=96)-rot(o,d,[(-1,0),(-1,3.2),(4.,3.2),(5.5,0)],n=6)
    return k+rot(o,d,[(65.5,0),(65.5,7.4),(83.2,7.4),(85.3,5.),(85.9,2.),(86.,0)],n=72)
def tpad():return None
OLDL=[(-128,343),(-97,304),(-54,295),(5,290.5),(62,297),(115.9,313),(148.4,345.4)];NEWL=[HD.FX['top_ex'],HD.FS[3],HD.FS[2],HD.FS[1],HD.FX['low'],HD.FS[0],HD.FX['top_in']]
def warp():
    a=[];d=[];an=np.radians(np.arange(0,360,45))
    for o,n in zip(OLDL,NEWL):
        for r in(0,5,10):
            for t in(an if r else an[:1]):a.append((o[0]+r*np.cos(t),o[1]+r*np.sin(t)));d.append((n[0]-o[0],n[1]-o[1]))
    for c,rr in(((61.5,342.3),(34,42)),((-84,327),(0,11,15)),((-48.5,325),(0,11,15))):
        for r in rr:
            for t in(np.radians(np.arange(0,360,20)) if r>20 else an if r else an[:1]):
                p=(c[0]+r*np.cos(t),c[1]+r*np.sin(t))
                if p[1]<352:a.append(p);d.append((0,0))
    for q in np.linspace(-105,105,15):a.append((q,352));d.append((0,0))
    for q,x in((-138,-2.),(-130,-1.),(163,-1.),(155,-2.)):a.append((q,352));d.append((x,0))
    return RBFInterpolator(np.array(a,float),np.array(d,float),kernel='thin_plate_spline',smoothing=.5)
def upper():
    w=warp()
    for s,N in(('stl',17500),('light',60000)):
        t=trimesh.load('project/w/d3/%s/chain-housing-nose.stl'%s);from lo import L;v=L(t.vertices);dq=w(v[:,1:]);v[:,1:]+=dq;v[:,0]-=5.;m=trimesh.Trimesh(v,t.faces,process=False);m=m if m.volume>0 else trimesh.Trimesh(v,t.faces[:,::-1],process=False);m.export(O+s+'/chain-housing-nose.stl');print('upper case',s,m.is_watertight,len(m.faces),m.bounds.round(1).tolist(),round(m.volume/1e3,2),np.abs(dq).max().round(1))
        t=trimesh.load('project/w/d3/%s/cam-adjuster.stl'%s);v=L(t.vertices);u=v[:,0];near=(u>294.)&(u<300.);v[:,0]=np.where(near,np.interp(u,[294.,294.9,299.,300.],[289.0,289.8,299.,300.]),u);print('foot verts',near.sum());m=trimesh.Trimesh(v,t.faces,process=False);m=m if m.volume>0 else trimesh.Trimesh(v,t.faces[:,::-1],process=False);m.export(O+s+'/cam-adjuster.stl');print('adjuster',s,m.is_watertight,len(m.faces),m.bounds.round(1).tolist())
        for n in('upper-timing-case-nuts','upper-timing-case-plugs'):
            t=trimesh.load('project/w/d3/%s/%s.stl'%(s,n));t.vertices=L(t.vertices);P=[]
            for b in t.split(only_watertight=False):
                c=b.bounds.mean(0)[1:];j=int(np.argmin([np.hypot(*(c-np.array(o))) for o in OLDL]));sh=(np.array(NEWL[j])-OLDL[j]) if 'nuts' in n else np.zeros(2)
                b.apply_translation((-5.,*sh));P.append(b)
                if s=='stl':print(n,c.round(1),'->',(c+sh).round(1),b.bounds[:,0].round(1))
            m=trimesh.util.concatenate(P);m.export(O+s+'/%s.stl'%n)
import intake463 as I_
if __name__=='__main__':
    put(tensioner(),'timing-chain-tensioner',12000,30000)
    a=[stud(tuple(map(float,I_.pt(u,t,0.))),tuple(map(float,I_.DIR)),16,40.5) for u,t in I_.ST_]+[stud((UR,q,z),(1,0,0),15,19.5 if i else 22.5) for i,(q,z) in enumerate(HD.FS)]+[rot((UR,q,z),(1,0,0),[(-12,4.),(-12,5.5),(3.,5.5),(3.6,4.9),(3.6,4.)]) for q,z in(HD.FX['top_in'],HD.FX['top_ex'])]
    k=a[0]
    for x in a[1:]:k=k+x
    put(k,'cylinder-head-studs',17500,40000)
    from pump5 import hexbolt
    import cadquery as cq
    P=[]
    for (p,ax,L) in [((e+.05,a_,b_),(1,0,0),e-199.4+(10. if (a_,b_)==(16,201) else 17)) for a_,b_,e in CS.LUG if (a_,b_)!=(137,139)]+[((b_,a_,199.4),(0,0,-1),L_) for a_,b_,L_ in((-64.5,254.,28.),(32.7,SC(230.),26.),(112.5,253.5,26.))]:
        b=hexbolt(p,ax,L,*((3.,10.,6.,6.9) if ax[2] else ()));cq.exporters.export(b,'work/_b.stl',tolerance=.03,angularTolerance=.15);P.append(man(trimesh.load('work/_b.stl')))
    k=P[0]
    for x in P[1:]:k=k+x
    put(k,'lower-timing-case-bolts',16000,16000)
    q,h=HD.LH;put(rot((261.,q,h),(1,0,0),[(-9.5,0),(-9.5,13.6),(-8.6,14.6),(-.6,15.1),(0,14.9),(0,13.9),(-7.2,13.3),(-7.8,12.5),(-7.8,0)],n=120),'cylinder-head-front-plug',12000,12000)
    put(rot((207.6,-130.4,222.8),(0,1,0),[(0,0),(0,3.6),(.5,4.)]+[z for i in range(8) for z in((.8+i*1.25,4.),(1.1+i*1.25,3.45),(1.7+i*1.25,3.45),(2.05+i*1.25,4.))]+[(11.2,3.3),(11.2,0)],n=48)-rot((207.6,-131.4,222.8),(0,1,0),[(0,0),(0,2.31),(5.,2.31),(5.,0)],n=6),'cylinder-head-side-plug',9000,9000)
    upper();put(gasket(),'head-gasket',19400,60000)
