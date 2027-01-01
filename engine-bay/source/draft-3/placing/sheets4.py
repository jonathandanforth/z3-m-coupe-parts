"""right inner fender, drawn straight on the new scan (mirrored to +x while working); output is in the car's axes, right side"""
import sys;A_=sys.argv;sys.argv=['x']
import sheets3 as T
sys.argv=A_
from sheets3 import *
lim0=[(352,-400),(352,108),(400,109),(422,92),(440,104),(500,111),(530,107),(556,97),(580,84),(592,76),(612,70),(624,80),(640,108),(711,108),(711,-60),(711,-200),(700,-300),(690,-335),(640,-330),(560,-345),(480,-370),(420,-400)]
lim=[tuple(p) for p in T.Q(lim0)];i_=next(i for i,p in enumerate(lim0) if p==(640,-330));lim=lim[:i_]+[(640,-316),(590,-304),(500,-303),(456,-299),(409,-297),(401,-342),(386,-357),(372,-368),(354,-374)]+lim[1:i_][:0]+[lim[0]][:0];lim=lim+[(352,-300)];lim=lim[1:];T.Q=lambda p,sym=False:np.asarray(p,float).reshape(-1,2)
def only(x,y,ml,mr):
    r=samp(-x,y,1);l=samp(x,y)
    for poly in mr[0]:r[inside(poly,x,y)]=np.nan
    r[disc(mr[1],x,y)]=np.nan
    for poly in ml[0]:l[inside(poly,x,y)]=np.nan
    l[disc(ml[1],x,y)]=np.nan
    # hidden on the right: use the left half, shifted to meet the right around the gap
    k=np.isfinite(l)&np.isfinite(r)&(abs(l-r)<28);from scipy.interpolate import RBFInterpolator as RI
    s=np.random.default_rng(0).permutation(np.where(k)[0])[:2500];f=RI(np.c_[x[s],y[s]],(r-l)[s],neighbors=60,smoothing=200,kernel='linear')(np.c_[x,y])
    return np.where(np.isfinite(r),r,l+f)
T.both=only
c='/home/user/w/s2/cache/apronR.npy'
MRR=([[(720,200),(706,60),(690,-20),(672,-50),(650,-75),(615,-118),(560,-170),(530,-180),(415,-215),(400,-120),(478,-142),(560,-125),(632,-30),(655,60),(662,200)],[(645,-138),(582,-138),(572,-300),(555,-320),(655,-320),(640,-235)],MR[0][2],[(300,-100),(425,-100),(404,-20),(398,20),(402,90),(440,125),(440,200),(300,200)],MR[0][4],MR[0][5],[(655,100),(600,100),(600,160),(655,160)]],[(489,56,46),(436,85,17),(538,87,17),(489,-1,20),(585,-85,20),(567,-115,16),(672,-247,16),(667,-318,14),(675,-205,15),(507,-133,16),(452,-163,30),(442,-266,12)])
if '-r' in A_ or not os.path.exists(c):
    ex=[(x,y,471) for x in range(330,350,6) for y in range(-420,156,10)];ex+=[(x,y,478) for x in(362,374) for y in range(-90,156,10)];np.save(c,T.lay(330,736,-430,158,4,ML,MRR,ex,3.2))
def build():
    S=M.even(Surf(np.load(c)),2,340,732,-426,126,3.2) if 0 else Surf(hlp.fine(Surf(np.load(c)),2,340,732,-426,154));P=S.P.copy()
    P=pad(P,ring2(489.3,56.4,47,60),.8,4)
    ribs=[[(489+r*math.cos(t),56+r*math.sin(t)) for r in(60,84)] for t in np.radians([-20,-55,-125,-160,60,120])]
    for l in ribs:P=bead(P,l,2.2,7)
    P=bead(P,[(633,100),(639,40),(636,0),(628,-30),(622,-62)],1.5,4);P=bead(P,[(647,-70),(646,-178),(657,-196),(657,-226)],2,4)
    P=bead(P,[(600,-97),(575,-104),(536,-117)],1.4,3.4);P=bead(P,[(575,-114),(556,-120),(538,-124)],1.2,3.2);P=bead(P,[(592,-160),(577,-174),(561,-184),(545,-185),(522,-180)],1.4,4)
    P=pad(P,ring2(452,-163,29,40),1.6,3);P=pad(P,ring2(588,-88,17,40),2.4,3)
    for y0 in range(-300,-20,38):xo=700+(y0+300)*.03;P=pad(P,[(xo,y0),(736,y0),(736,y0+19),(xo+1,y0+19)],1.6,3)
    F=trimesh.load(OUT+'front-panel.stl');from moves3 import top
    z=top(F,P[...,0].ravel(),P[...,1].ravel()).reshape(P.shape[:2]);t=smooth((P[...,1]*-1-250)/30);z=np.where(np.isfinite(z),z-6.5,1e4);P[...,2]=np.minimum(P[...,2],z)
    H=[ring2(x,y,q,20) for x,y,q in((694,8,6.3),(680,-92,2.6),(674,-174,2.6),(548,20,2.6),(435.8,85.2,5.2),(538.4,87.1,5.2),(489.3,-1.4,5.2),(588,-88,3.4),(442,-266,7))]+[ring2(489.3,56.4,43,60),ring2(452,-163,23,40),ring2(505,-133,12,30),ring2(632,-222,12,30)]
    ln=[]
    for l in ribs:ln+=along(l,(-5,-2,0,2,5),5)
    for l in([(633,100),(639,40),(636,0),(628,-30),(622,-62)],[(647,-70),(646,-178),(657,-196),(657,-226)],[(592,-160),(577,-174),(561,-184),(545,-185),(522,-180)],[(600,-97),(575,-104),(536,-117)]):ln+=along(l,(-3,0,3),6)
    m=T.sheetmesh(P,lim,H,3.4,ln) if hasattr(T,'sheetmesh') else M.sheetmesh(P,lim,H,3.4,ln);return M.patchsheet(P,lim,H,3.4),m
if __name__=='__main__':
    w,m=build();w=cq.Workplane(obj=w.val().mirror('YZ'));m.vertices[:,0]*=-1;m.invert();save('front-apron-right',w,m)
