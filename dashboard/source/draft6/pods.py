from shape import *
from clean import *
a,b=seam(200)
# mirrored seam: one smooth plan curve averaged from both sides (car-left coordinates)
_t=np.array([(102,1079),(103,1055),(106,1025),(111,985),(118,942),(129,895),(146,848),(168,810),(196,781),(232,756),(275,739),(325,730),(380,726),(430,726),(475,729),(515,736),(550,747),(585,763),(615,781),(640,803),(658,828),(666,850)],float)
SM=dens(_t,260); SM[:,1]=warp(SM[:,0],SM[:,1]); SM=np.c_[SM,fp(SM[:,0],SM[:,1])]   # on the pad surface
TILT=50.
END=np.array([[666,850,822],[663,870,810],[659,895,792],[655,922,772],[654,921,750],[653,918,690],[650,914,674],[646,910,667]],float)
def base(g,sx):
    m=np.array([sx,1,1.])
    g.add((SM+[0,0,3.])*m,.7)
    e=dens(END[:4],20); g.add(e*m,1)
PRB=1
def fair(P,k=4): x=P[:,0]/600; o=P.copy(); o[:,1]=np.polyval(np.polyfit(x,P[:,1],k),x); o[:,2]=UnivariateSpline(np.abs(P[:,0])[np.argsort(np.abs(P[:,0]))],P[:,2][np.argsort(np.abs(P[:,0]))],s=len(P)*.8)(np.abs(P[:,0])); return o
from scipy.interpolate import UnivariateSpline,RectBivariateSpline
def calm(g,keep=(),R=22,sg=5.,far=(300,70)):   # takes dents out of the skin beside the centre vent, where the photo gives little to go on
    from scipy.ndimage import gaussian_filter
    from scipy.spatial import cKDTree
    X,Q_=np.meshgrid(g.x,g.q,indexing='ij'); P=np.stack([X,0*X,0*X],-1)+Q_[...,None]*g.Q+g.H[...,None]*g.D; ax=np.abs(P[...,0]); S_=lambda t:(lambda u:u*u*(3-2*u))(np.clip(t,0,1)); w=S_((ax-104)/22)*S_((far[0]-ax)/far[1])*S_((P[...,1]-900)/70)*S_((P[...,2]-716)/20)
    for k in keep: d=cKDTree(k).query(P.reshape(-1,3))[0].reshape(ax.shape); w=w*S_((d-R)/18)
    H=g.H.copy()
    for _ in range(3): H=H+w*(gaussian_filter(H,sg)-H)
    print('calmed by up to',round(float(abs(H-g.H).max()),1),'mm'); g.H=H; g.f=RectBivariateSpline(g.x,g.q,H,s=0); return g
def tidy(g):   # lid edge drawn on the skin itself (x, height along the skin) through the photo's edge: straight right side, fair curve round the rest
    from scipy.interpolate import splprep,splev
    k=np.array([(-499,-27.5),(-420,-36),(-350,-41.5),(-280,-45),(-218,-48),(-189,-47.5),(-169,-38.5),(-160.5,-21),(-162.5,2),(-171,30),(-187,60),(-211,87),(-245,107.5),(-285,119.5),(-350,122.5),(-425,122.3),(-499,120)],float)
    t,_=splprep(k.T,s=12,w=np.r_[9,np.ones(len(k)-2),9],k=3); S_=np.array(splev(np.linspace(0,1,220),t)).T; o=loop([S_,bow(S_[-1],S_[0],-2.,40)],[36,40]); o=np.r_[o,o[:1]]; s=np.r_[0,np.cumsum(np.hypot(*np.diff(o,axis=0).T))]; u=np.linspace(0,s[-1],261)[:-1]; return g.ev(np.interp(u,s,o[:,0]),np.interp(u,s,o[:,1]))
def driver():
    g=HF(TILT,(80,684),(-190,216),4); base(g,1)
    # hood: crest line, front lip, opening edge
    crest=pts([(600,547,'y',1046),(660,549,'y',1046),(730,558,'y',1048),(790,575,'y',1052),(842,605,'y',1058),(868,640,'y',1066),(876,678,'y',1074)],70); g.add(crest,.8)
    crl=pts([(600,547,'y',1046),(550,550,'y',1046),(500,558,'y',1045),(450,573,'y',1044),(405,594,'y',1043),(370,617,'y',1043),(346,643,'y',1044),(334,670,'y',1048),(330,700,'y',1054)],70); g.add(crl,.8)
    EDGE=[(600,578),(660,581),(720,591),(775,608),(820,630),(847,652),(860,680),(856,712),(838,740),(800,756),(740,763),(640,768),(540,773),(450,778),(402,775),(370,752),(352,720),(348,692),(362,662),(395,637),(440,611),(490,593),(545,582),(600,578)]
    yv=[1072]*5+[1074,1077,1080,1083]+[1085]*5+[1083,1079,1075,1071,1068,1068,1069,1070,1071,1072]
    from scipy.interpolate import CubicSpline
    uv=np.array(EDGE,float); s=np.r_[0,np.cumsum(np.hypot(*np.diff(uv,axis=0).T))]; t=np.linspace(0,s[-1],240)[:-1]; q=CubicSpline(s,uv,bc_type='periodic')(t); y=np.interp(t,s,yv); g.edge=on(q,y=y); g.add(g.edge,.6)
    c=g.edge.mean(0); ins=c+(g.edge-c)*np.array([.965,1,.90]); ins[:,1]-=9; g.add(ins,1.5)       # lip rolls into the opening
    # lower bolster outside line
    bol=pts([(330,702,'y',1056),(333,722,'y',1064),(344,750,'y',1074),(367,777,'y',1084),(402,790,'y',1090),(450,791,'y',1092),(540,785,'y',1092),(640,779,'y',1092),(740,773,'y',1092),(800,769,'y',1092),(843,755,'y',1091),(868,730,'y',1088),(876,700,'y',1082)],90); g.add(bol,.8)
    # hood top falling back to the pad
    g.add(pts([(480,549,'y',920),(560,536,'y',905),(640,533,'y',900),(720,538,'y',905),(790,553,'y',925)],30),4)
    # inner flank: valley, then flat outer band down to the stalk
    g.add(pts([(840,563,'y',905),(872,595,'y',960),(892,640,'y',1015),(904,690,'y',1052),(908,730,'y',1072)],40),7)
    # stalk front face
    for u in(898,918,936): g.add(pts([(u,745,'y',1088),(u,800,'y',1096),(u,861,'y',1094)],20),3)
    # outboard: side window outlet area, flat, from the triangulated corners
    o=np.array([[616,891,794],[525,866,826],[544,919,795]],float); w=np.random.default_rng(0).dirichlet([1,1,1],60); g.add(w@o,1.5)
    g.add(pts([(200,625,'z',820),(260,598,'z',832),(330,574,'z',846),(410,556,'z',858)],25),4)
    cr=pts([(141,733,'y',922),(200,730,'y',941),(260,726.5,'y',957),(322,720,'y',972)],60); g.add(cr[:52],.8); g.crease(cr[:48],8,.02)
    # flat face round the side vent
    tl,bl,br=np.array([655,922,770.]),np.array([653,917,680.]),np.array([516,981,719.]); tr=np.array([510,976,772.])
    u,v=np.meshgrid(np.linspace(0,1,14),np.linspace(.06,1,10)); u,v=u.ravel()[:,None],v.ravel()[:,None]; g.add((1-u)*(1-v)*tl+u*(1-v)*tr+(1-u)*v*bl+u*v*br,1.5)
    low=pts([(185,862,'y',910),(270,857,'y',962),(350,854,'y',999),(420,851,'y',1030),(500,846,'y',1048),(535,820,'y',1056),(565,811,'y',1060),(630,809,'y',1064),(690,807,'y',1068),(718,814,'y',1070),(738,828,'y',1074),(765,830,'y',1078),(840,833,'y',1087),(870,840,'y',1090)],70); low=fair(low); g.add(low,1.2); g.low=low
    g.add(pts([(259,877,'y',953),(300,875,'y',974),(420,868,'y',1025),(507,860,'y',1048)],30),1)
    g.add(pts([(350,800,'y',1000),(395,808,'y',1025),(480,803,'y',1052),(600,798,'y',1066),(700,793,'y',1072),(800,790,'y',1080),(860,780,'y',1088)],50),1.5)
    return calm(g.solve(),[g.edge])
def passenger():
    g=HF(TILT,(-684,-80),(-190,216),4); base(g,-1)
    top=(1605,551); br=(1682,664.5)
    LID=loop([ln([(1360,682.3),(1318,680.5),(1296,665),(1285,642),(1281,612),(1286,583),(1303,557),(1334,540.5),(1380,532.5),(1440,530),(1500,532.5),(1555,540),top],160),ln([top,br]),ln([br,(1360,682.3)])],[0,38,24])
    uv=np.r_[LID,LID[:1]]; s=np.r_[0,np.cumsum(np.hypot(*np.diff(uv,axis=0).T))]; t=np.linspace(0,s[-1],260)[:-1]; q=np.c_[np.interp(t,s,uv[:,0]),np.interp(t,s,uv[:,1])]
    # lid outline and lid lie on one gently crowned surface
    zl=lambda x,y:879-.40*(y-880)-.00016*(y-880)**2-.0014*np.maximum(y-955,0)**2-np.where(x<-290,9e-4,3e-4)*(x+290)**2
    def onlid(uv):
        d=ray(uv); r=np.arange(900,2000,2.); P=C+d[:,None]*r[:,None]; f=P[...,2]-zl(P[...,0],P[...,1]); k=np.maximum(np.argmax(f<0,1),1); i=np.arange(len(uv)); return P[i,k-1]+(P[i,k]-P[i,k-1])*(f[i,k-1]/(f[i,k-1]-f[i,k]))[:,None]
    g.add(onlid(q),7); g.lidc=onlid(q.mean(0)+(q-q.mean(0))*.55); g.add(g.lidc,6); g.add(onlid(q.mean(0)+(q-q.mean(0))*.15),6)
    g.add(mir(np.random.default_rng(0).dirichlet([1,1,1],60)@np.array([[616,891,794],[525,866,826],[544,919,795]],float)),1.5)
    cr=pts([(1808,655,'y',922),(1760,656,'y',940),(1690,660,'y',968)],40); g.add(cr,.8); g.crease(cr,8,.02)
    tl,bl,br=np.array([655,922,770.]),np.array([653,917,680.]),np.array([516,981,719.]); tr=np.array([510,976,772.])
    u,v=np.meshgrid(np.linspace(0,1,14),np.linspace(.06,1,10)); u,v=u.ravel()[:,None],v.ravel()[:,None]; g.add(mir((1-u)*(1-v)*tl+u*(1-v)*tr+(1-u)*v*bl+u*v*br),1.5)
    # nose: most rearward line, then the underside
    g.add(pts([(1690,690,'y',982),(1600,698,'y',1012),(1500,706,'y',1037),(1400,714,'y',1058),(1320,722,'y',1075),(1275,735,'y',1088)],60),5)
    g.add(pts([(1690,730,'y',970),(1600,740,'y',1002),(1500,748,'y',1028),(1400,756,'y',1050),(1320,765,'y',1070),(1275,780,'y',1087)],60),5)
    low=pts([(1768,767,'y',910),(1680,766,'y',950),(1600,770,'y',984),(1500,779,'y',1012),(1400,789,'y',1036),(1330,798,'y',1056),(1285,808,'y',1074),(1262,828,'y',1088)],70); low=fair(low); g.add(low,1.2); g.low=low
    # inner band and valley beside the centre vent
    g.add(pts([(1262,600,'y',960),(1258,640,'y',1010),(1258,680,'y',1052),(1262,720,'y',1078)],40),7)
    for u in(1242,1254): g.add(pts([(u,715,'y',1086),(u,770,'y',1094),(u,835,'y',1094)],20),2)
    calm(g.solve(2.5),[]); g.lid=tidy(g); return g   # one fair skin under pad, lid and nose; the photo then says where the lid's edge runs on it
if __name__=='__main__':
    import time
    t=time.time(); d=driver();p=passenger(); print(time.time()-t)
    for g in(d,p): r=abs(g.res); print('constraint miss mm p50/p90/max',np.percentile(r,[50,90,100]).round(1))
    import pickle; pickle.dump((d,p),open('pods.pkl','wb'))
