"""4.6: put every part of 4.5.1 where the nine photos show it. d3_451 -> d3.  move46.py stl | step [k n]"""
import sys,os,shutil,json,numpy as np,trimesh
from field46 import *
from scipy.spatial.transform import Rotation as Ro
SRC='project/w/d3_451/';DST='project/w/d3/'
src=open('project/w/s2/turn43.py').read().split("K={n:kind(n) for n in R}")[0].replace("project/w/s2/R42.json","work/R45.json");_g={};exec(src,_g)
AB=dict(line for line in [])
exec("AB="+open('project/w/s2/turn43.py').read().split("\nAB=")[1].split("\ndef spin")[0].replace("\nfor a,b in","\nfor a,b in"))
for _n in 'cowl-intake-hood cowl-intake-rim-left cowl-intake-rim-right cowl-intake-screws washer-tank-mark'.split():R.pop(_n,None)
K={n:_g['kind'](n) for n in R};K['heater-outlet-bolts']='E'
# groups of body-side parts that stay stiff: patterns, move, turn in degrees (x,y,z), point turned about
GR=[('radiator* fan-shroud shroud-knob ac-line-plug aux-fan-resistor',(-1.2,6.5,17.5),None,None),
 ('aux-fan*',(-2.,11.5,12.8),None,None),
 ('expansion-tank*',(-1.,12.,10.6),(-1.3,0,0),(-278,-314,714)),
 ('stock-airbox* airbox-* air-meter* boot-clamp growl* hose-tie-* air-cleaner-bracket-*',(-13.6,4.3,17.9),(1.7,-.2,-1.),(321,-167,716)),
 ('brake-reservoir* brake-booster brake-master-cylinder brake-level* booster-label* servo-check-valve',(-7.3,-23.,30.),None,None),
 ('fuse-box* fuse-carrier* fuse-panel* cable-holder-06',(-2.8,-6.,16.),None,None),('relay-orange relay-white-green relay-yellow relay-violet relay-make relay-changeover relay-high-beam relay-daylight',(-2.8,-6.,16.),None,None),
 ('cable-duct cable-duct-lid duct-strap* duct-boot',(1.,-24.3,20.5),(-2.7,0,0),(-66,379,789)),
 ('washer-tank washer-tank-* washer-pump* washer-level-* ',(5.6,-2.,8.),None,None),
 ('headlight-housing headlight-cap* headlight-aim* headlight-spring*',(-4.,10.4,12.),None,None),('blower-*',(1.,-14.,20.),None,None),('air-duct',None,None,None),
 ('control-unit-box control-unit-cover control-unit-bracket control-unit-fan* control-unit-plug-left control-unit-plug-right control-unit-screws',(12.1,3.,11.),None,None),('jump-start-*',(1.5,6.,9.),None,None),('diagnostic-*',(5.4,4.4,15.8),None,None)]
# assemblies that move as one block with their main part
LEAD=[('abs-unit abs-solenoid-cover abs-bracket* abs-mounts abs-spacer abs-motor abs-loom abs-plug-cap abs-wire-* round-plug-bracket','abs-unit'),('secondary-air-pump* air-pump-*','secondary-air-pump'),('cruise-*','cruise-actuator'),('relay-abs relay-box relay-cover relay-latch relay-sockets relay-bridge-plug relay-double relay-mini-* relay-two-pole','relay-box'),('control-box-shelf control-unit-support control-unit-plug-holder','control-box-shelf'),('heater-valve*','heater-valve-bracket'),('purge-valve purge-valve-bracket purge-valve-bracket-bolt purge-valve-plug','purge-valve'),
 ('camber-plate camber-slider camber-screws camber-lettering','camber-plate'),('ac-liquid-pipe ac-firewall-plate','ac-firewall-plate'),('washer-hose washer-hose-tee washer-valves plug-holder-10','washer-hose-tee'),('control-box-connectors','control-box-connectors')]
_ld={}
def lead(k):
    if k not in _ld:b=trimesh.load(SRC+f'stl/{k}.stl').bounds;_ld[k]=b.mean(0)
    return _ld[k]
def lead_of(n):
    for p,k in LEAD:
        if like(n,p):return k
# wiper linkage: the left pivot stays on the master's arm, the middle one goes to the nut seen in the photos
WP=np.array([598,662,777.]);a=np.array([95,495,754.])-WP;b=np.array([88,512,790.])-WP
def rotab(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);k=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+k+k@k/(1+a@b)
QW=rotab(a,b)
SHEET='front-panel front-apron front-apron-right rear-inner-fender rear-inner-fender-right fender-side-wall fender-side-wall-right control-box firewall firewall-insulation cowl-panel cowl-seal cowl-cover cowl-flange cowl-glass-lip cowl-pattern-* cowl-grille* cowl-intake-hood cowl-intake-rim-* control-box-seal left-frame-rail cowl-pads control-box-liner'
COWL='cowl-cover cowl-flange cowl-glass-lip cowl-grille* cowl-pattern-* cowl-clip*'
DROP='cowl-intake-hood cowl-intake-rim-left cowl-intake-rim-right cowl-intake-screws washer-tank-mark'.split()
_cz=np.load('project/w/s2/t46/cowlz.npz')
def cz(x,y):
    """height correction of the cowl cover from the photo points (cowlfit.py)"""
    G=_cz['G'];a=(x/600)**2;g=np.clip((np.interp(abs(x),*G)-y)/60,0,2.2);w=g*g/(g*g+.12);return np.stack([w*f*h for f in(1+0*a,a,a*a) for h in(1+0*g,g,g*g)],-1)@_cz['c']
def edge_y(x):
    """rear edge of the cowl cover in 4.5.1"""
    return np.interp(np.abs(x),EX,EY)
_c=None
def cover(P):
    """cover follows its clips; its rear edge stays on the windshield (master's glass), the wiper holes stay round the pivots"""
    d=tps(P);t=sm((P[:,1]-(edge_y(P[:,0])-5.5))/5.5);end=np.c_[d[:,0],np.full(len(P),4.),d[:,2]*0+23.];d=d*(1-t)[:,None]+end*t[:,None]
    for c,w in(((95,494),(-7,-3,22.)),((593,669),(2,0,22.))):
        g=1-sm((np.hypot(P[:,0]-c[0],P[:,1]-c[1])-28)/45);d+=(np.array(w)-tps([[c[0],c[1],760]])[0])*g[:,None]*(1-t)[:,None]
    Q=P+d;d[:,2]+=cz(Q[:,0],Q[:,1])
    d[:,2]-=17*sm((np.abs(Q[:,0])-652)/28)*sm((Q[:,1]-786)/34);return d      # rear corners stay under the master's hood
ADD=[('front-duct-cover',(-24.,23.,4.)),('engine-cover-* injector-cover-caps',(3.6,2.,-2.)),('oil-filler-cap',(0,5.,0)),('cruise*',(0,-8.,5.)),('cowl-panel cowl-pads',(.6,8.4,.4)),('second-loom engine-loom',(6.,-3.,4.)),('firewall-insulation',(0,-1.4,0)),('rail-hose',(-8.,0,-3.)),('fuel-hose',(0,9.,0)),('cowl-drain-hoses',(0,20.,0)),('front-duct-cover',(0,14.,0)),('airbox-tab',(-12.,0,0)),('front-cable-cover-left',(-40.,-20.,-30.)),('front-cable-cover-right',(-20.,-70.,-85.))]
TAB_=np.array((-12.,0,-9.))                          # the side tab of the airbox sits further in and lower
def ADJ(n):
    for p,a in ADD:
        if like(n,p):return np.array(a)
    return np.zeros(3)
def disp(n,P):
    """move of the points P of part n"""
    P=np.asarray(P,float)
    if K[n]=='E':return TE(P)-P+ADJ(n)
    if K[n]=='F':
        a,b=np.array(AB[n],float);w=np.clip((P-b)@(a-b)/((a-b)@(a-b)),0,1)[:,None];return w*(TE(P)-P)+(1-w)*body_near(n,P)
    if R[n]['area']=='Windshield wipers':return (P-WP)@QW.T+WP-P
    for g_,(pat,t,r,c) in enumerate(GR):
        if like(n,pat):
            if t is None:c=(P.min(0)+P.max(0))/2;return np.tile(tps(c[None]),(len(P),1))
            if g_==0:t=(-1.2,6.5,18.);q=P*[.986,1,1]
            else:q=P if r is None else (P-c)@Ro.from_euler('xyz',r,degrees=True).as_matrix().T+c
            return q+t-P+(TAB_ if like(n,'airbox-tab stock-airbox-mount-nut') else 0)
    if like(n,'control-loom-bellows-*'):w=np.clip((560-P[:,1])/55,0,1)[:,None];return w*np.array([12.1,3.,11.])+(1-w)*tps(P)
    k_=lead_of(n)
    if k_:return np.tile(tps(lead(k_)[None])[0]+ADJ(n),(len(P),1))
    if like(n,'condenser*'):return np.c_[-.019*P[:,0]-1,np.full(len(P),5.5),np.full(len(P),19.5)]
    if like(n,COWL):return cover(P)
    return tps(P)+ADJ(n)
NEAR={'intake-boot':'air-meter','upper-radiator-hose':'radiator','lower-radiator-hose':'radiator','expansion-tank-return-hose':'expansion-tank','expansion-tank-return-hose-clamps':'expansion-tank','lower-hose-clamps':'radiator','ac-hose-condenser':'condenser'}
def body_near(n,P):return disp(NEAR[n],P) if n in NEAR else tps(P)
def affine(P,d):
    A=np.c_[P,np.ones(len(P))];X=np.linalg.lstsq(A,P+d,rcond=None)[0].T;return X,np.abs(A@X.T-P-d).max()
def plan(n,V):
    """-> ('rigid',M) one 3x4 matrix, ('sides',ML,MR) one per side, ('affine',M) or ('field',)"""
    d=disp(n,V);lo,hi=V.min(0),V.max(0);size=(hi-lo).max()
    if K[n]=='E' or (K[n]=='B' and (R[n]['area']=='Windshield wipers' or any(like(n,g[0]) for g in GR) or lead_of(n))):return ('rigid',affine(V,d)[0])
    I=np.eye(3)
    if like(n,'cowl-clip*') and 'grommets' not in n:return ('rigid',np.c_[I,disp(n,((lo+hi)/2)[None])[0]])
    if n=='cowl-clip-grommets':return ('field',)
    if K[n]=='B' and not like(n,SHEET+' front-wall-center-strut control-loom-bellows-*'):
        if lo[0]<-60 and hi[0]>60 and not ((abs(V[:,0])<30).any()):
            o=[]
            for s in(V[:,0]>0,V[:,0]<0):c=(V[s].min(0)+V[s].max(0))/2;o.append(np.c_[I,disp(n,c[None])[0]])
            return ('sides',*o)
        if size<170:c=(lo+hi)/2;return ('rigid',np.c_[I,disp(n,c[None])[0]])
    if like(n,SHEET):return ('field',)
    X,e=affine(V,d);return ('field',) if (K[n]=='F' and e>.8) or n in('front-wall-center-strut','control-box-floor','control-loom-bellows-left','control-loom-bellows-right') else ('affine',X,e)
def put(p,V,n):
    H=np.c_[V,np.ones(len(V))]
    if p[0]=='field':return V+disp(n,V)
    if p[0]=='sides':return np.where((V[:,0]>0)[:,None],H@p[1].T,H@p[2].T)
    return H@p[1].T
m0=trimesh.load(SRC+'stl/cowl-cover.stl');v=m0.vertices;EX=np.arange(0,701,20.);EY=np.array([max(v[(abs(abs(v[:,0])-x)<14)][:,1].max(),0) for x in EX])
if __name__=='__main__':
    if sys.argv[1]=='stl':
        L=[]
        for q in DROP:
            for w in('stl','light','step'):
                f=DST+f'{w}/{q}.'+('step' if w=='step' else 'stl')
                if os.path.exists(f):os.remove(f)
        NEW='project/w/s2/t46/n46/';OLD='project/w/s2/t46/old46/'
        for n in R:
            if os.path.exists(NEW+n+'.stl'):
                shutil.copy(NEW+n+'.stl',DST+f'stl/{n}.stl');f=NEW+f'light/{n}.stl';shutil.copy(f if os.path.exists(f) else NEW+n+'.stl',DST+f'light/{n}.stl');L.append((n,K[n],'new',''));continue
            O=OLD if os.path.exists(OLD+f'stl/{n}.stl') else SRC
            m=trimesh.load(O+f'stl/{n}.stl');V=np.asarray(m.vertices);p=plan(n,V);L.append((n,K[n],p[0],round(p[2],1) if p[0]=='affine' else ''))
            m.vertices=put(p,V,n);m.export(DST+f'stl/{n}.stl');f=f'light/{n}.stl'
            if os.path.exists(O+f):l=trimesh.load(O+f);l.vertices=put(p,np.asarray(l.vertices),n);l.export(DST+f)
        json.dump(L,open('work/plan46.json','w'));import collections;print(collections.Counter(a[2] for a in L));print('affine misfit',sorted([a for a in L if a[2]=='affine'],key=lambda a:-a[3])[:40]);print('sides',[a[0] for a in L if a[2]=='sides'])
