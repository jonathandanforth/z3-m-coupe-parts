"""Shape of the door card as depth fields over the door plane (y rearward, z up), read from a straight-on photo of a stock M Coupe door.
door_camera5.npz holds the photo's camera, solved together with four more photos (right door, close-up of a second car, two bare doors) on the door's outline, the marks of its steel and BMW's hip and shoulder room (29 Dec 2026, source/door-five-photos). D(u,v,x): photo pixel to (y,z) at depth x.
doorbase, doors, doors2 and this file work in the card's own upright frame, where its flat face is x 668. CAR() puts a finished part into the car: the card leans inward 0.054 toward the top, face at X = 681 - 0.054 (Z - 400), 10 mm inboard of the door steel's raised face as agreed with the door and car model threads (29 Dec 2026). E(y): the door pulls inward by 12 mm between Y 1700 and 1890."""
import sys; sys.path.append('work/w/build')
import numpy as np, shapely
from shapely.geometry import Polygon as SP, LineString as LS, Point
from shapely.ops import unary_union
from scipy.ndimage import gaussian_filter
from scipy.spatial.transform import Rotation as _Ro
from hf import grev
LEAN=.054; X0=681-LEAN*160; _th=np.arctan(LEAN); _L=np.array([[np.cos(_th),0,-np.sin(_th)],[0,1,0],[np.sin(_th),0,np.cos(_th)]])
tocar=lambda P:(np.atleast_2d(P)-[668,0,560])@_L.T+[X0,0,560]; tocard=lambda P:(np.atleast_2d(P)-[X0,0,560])@_L+[668,0,560]
# 29 Dec 2026, draft 12: the photo's camera was matched again on the outline of a loose card (front and back photos of a pair, laid flat to scale on the six clip holes of the door steel, about 2 mm); outline 1 to 3 px, handle frame, molding and insert corner 2 to 9 px. The older camera put the front edge 11 to 19 mm and the handle 9 mm too far back.
# 30 Dec 2026: the owner's scan of the driver's door (front half) and two photos of other yellow coupes put the card's front edge at Y 915 to 926, 2 cm behind the steel's corner; the loose card laid flat came out 2.5 % too long.
# camera solved once more on the scan (front edge, molding, insert, front of the loudspeaker cover), the loose card's rear outline, the window line and the steel's handle opening: 36 marks, 3.7 mm rms. The loudspeaker cover now comes out 197 mm long, the loose part in the owner's photo had 190.
_k=np.load('work/w/build/yellow_door_camera2.npz'); _Rk=_Ro.from_rotvec(_k['rv']).as_matrix(); _C=tocard(_k['C'])[0]; _fk,_cx,_cy=float(_k['f']),float(_k['cx']),float(_k['cy'])
def D(u,v,x=668.):
    d=(_Rk.T@np.array([(u-_cx)/_fk,(v-_cy)/_fk,1.]))@_L; t=(x-_C[0])/d[0]; y,z=_C[1]+t*d[1],_C[2]+t*d[2]
    return float(y),float(z)
M=lambda pts,x=668.:[D(*q[:2],q[2] if len(q)>2 else x) for q in pts]
def curve(P,n=8):                  # round curve through points
    from scipy.interpolate import PchipInterpolator as PC; P=np.array(P,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P[:,:2],axis=0),axis=1))]; return [tuple(q) for q in PC(t,P)(np.unique(np.r_[t,np.linspace(0,t[-1],n*len(P))]))]
def soft(P,n=3,sharp=50,cap=16):       # rounds an outline that was read point by point; corners sharper than `sharp` degrees stay
    P=[tuple(map(float,q)) for q in P]; A=np.array([q[:2] for q in P]); d0=A-np.roll(A,1,0); d1=np.roll(A,-1,0)-A; an=np.degrees(np.abs((np.arctan2(d1[:,1],d1[:,0])-np.arctan2(d0[:,1],d0[:,0])+np.pi)%(2*np.pi)-np.pi)); L=[(np.array(q),a>sharp) for q,a in zip(P,an)]
    for _ in range(n):
        o=[]
        for (a,sa),(b,sb) in zip(L,L[1:]+L[:1]):
            k=min(.25,cap/max(np.linalg.norm((b-a)[:2]),1e-6)); o.append((a,True) if sa else (a+k*(b-a),False))
            if not sb: o.append((b-k*(b-a),False))
        L=o; cap/=2
    return [tuple(q) for q,_ in L]
rnd=lambda p,r:p.buffer(-r,quad_segs=12).buffer(2*r,quad_segs=12).buffer(-r,quad_segs=12)
S3=lambda t:(lambda q:q*q*(3-2*q))(np.clip(t,0,1))
# ---- outlines (photo pixels)
FC=SP([(853,300),(853,690),(856,722),(866,752),(884,784),(896,800),(912,826),(938,850),(2000,900),(2000,300)])       # room left by the door seal, the dashboard's end and the windshield post trim
_ro=curve([(160,420),(182,480),(208,540),(248,602),(300,650),(350,680),(400,697),(440,702)],5)
CARD_EDGE=[(917,705),(916.5,700),(916.5,650),(916.5,600),(917.5,520),(919,460),(921,434),(924,417),(929,403),(936.5,391),(946,382.5),(958,376.5),(972,373),(1000,371),(1060,370),(1200,370),(1400,371),(1560,372.5),(1610,374.5),(1640,378.5),(1660,384),(1690,396),(1710,408.5),(1740,433),(1760,451),(1780,473.5),(1800,500),(1815,524),(1825,544),(1835,568),(1842,594),(1856,650),(1867.4,699),(1874.8,729)]      # loose card, measured
OUT=rnd(SP(CARD_EDGE+M([(130,303),(300,312),(600,331),(830,339),(1040,358)],672)),6).intersection(FC)
ROLLB=[(130,303),(300,312),(600,331),(830,342),(1040,359),(1142,360)]                      # lower edge of the upper roll
STRB=[(133,320),(280,327),(575,343),(700,347),(780,350),(860,361),(900,373),(960,396),(1030,432),(1090,467),(1132,482)]           # lower edge of the molding strip
STRIP=SP(M(ROLLB,664)+M(STRB[::-1],668)).buffer(0).intersection(FC); STRIP=max(getattr(STRIP,'geoms',[STRIP]),key=lambda g:g.area)
ST_=[(280,328.5),(575,344.5),(700,348.5),(780,351.5),(860,362.5),(900,374.5),(960,397.5),(1030,433.5),(1086,467)]
REAR=rnd(SP(M(soft([(279,328.5),(576.5,344.5),(571,400),(570,440),(566,452),(548,461),(460,467),(372,470),(345,464),(325,447),(312,420),(300,385)]))),6)
FRONT=rnd(SP(M(soft([(q+(668,))[:3] for q in [(580,345)]+ST_[2:]+[(1087,478,671),(1078,506,676),(1061,529,684.5),(1040,537,687.5),(960,539,684.5),(860,538,674.7),(812,535,671.6),(790,527,671),(766,512),(745,493),(722,474),(700,462),(672,456),(620,454),(576,455),(574,440),(575,400)]]))),5)
INS=unary_union([REAR.buffer(2.2),FRONT.buffer(2.2)]).buffer(1.5).buffer(-3.7)
OPEN=rnd(SP(M(soft([(787,545,651),(805,551,656),(840,554,669.4),(880,554,674),(920,553,678),(960,552.5,682),(1000,552,684.7),(1040,550,685.5),(1058,545,685.3),(1064,549,681),(1063.5,560,668),(1062,570,659),(1055,578,649),(1045,585,640),(1010,600,636),(960,605,636),(880,604,636),(850,598,636),(830,590,636),(800,562,638)]))),4)
# ---- grid
YS=grev(838,1902,124); ZS=grev(364,852,100); Y,Z=np.meshgrid(YS,ZS,indexing='ij'); _P=shapely.points(Y,Z)
dist=lambda g:shapely.distance(_P,g); ins=lambda g:shapely.contains(g,_P)
sd=lambda p:np.where(ins(p),dist(p.exterior),-dist(p.exterior))      # inside positive
# ---- room taken by the dashboard, windshield post trim, footwell and knee panels: how far they reach outward
CL=np.zeros_like(Y)
from scipy.ndimage import grey_dilation
CLD=np.maximum(CL,gaussian_filter(grey_dilation(CL,size=(5,5)),1.7))
def clamp(X,g=2.): return X
def clamp_old(X,g=2.): lo=CLD+g; s=np.maximum(X,lo+1.); s=gaussian_filter(np.maximum(s,gaussian_filter(s,1.2)),.8); return np.maximum(s,lo)
def smin(a,b,k): return np.minimum(a,b)-np.maximum(k-np.abs(a-b),0)**2/(4*k)
# ---- lower panel: armrest ledge and pocket bulge as height H above the flat, X = 668 - H
#      u, v, height, slope of the top side, how fast it fades below
RIDGE=[(262,505,0,3.4,.62),(271,509,20,3.4,.62),(284,513,43,3.4,.62),(304,516,54,3.4,.62),(450,518,57,3.5,.62),(652,515,57,3.5,.62),(700,508,50,3.2,.7),(737,503,43,2.6,.8),(763,522,38,2.1,.9),(787,546,34,1.5,.95),(803,568,33,1.,1.),(832,593,33,.75,1.),(880,606,33,.7,1.),(960,607,33,.7,1.),(1010,602,33,.75,1.),(1047,587,31,.9,1.),(1066,560,25,1.2,1.),(1080,512,12,1.2,1.),(1090,466,0,1.,1.)]
import os as _os; _par=np.load(_os.path.join(_os.path.dirname(__file__),'par.npy'))
for _k6 in range(6): _q=list(RIDGE[len(RIDGE)-7+_k6]); _q[2]+=_par[_k6]; _q[4]=_par[6+_k6]; RIDGE[len(RIDGE)-7+_k6]=tuple(_q)
_r=np.array(curve(RIDGE,14)); RL=np.array([D(u,v,668-h) for u,v,h in _r[:,:3]]); RP=_r[:,2:]
FADE=SP(M([(246,520),(268,562),(340,590),(450,600),(590,606),(680,650),(760,690),(960,686)])+[(958+_par[12],402+_par[13]),(944+_par[12],424+_par[13]),(940+_par[12],470),(940+_par[12],507),(947+_par[12],545),(958+_par[12],575)]+M([(1000,400),(262,400),(250,470)])).buffer(0)
from scipy.spatial import cKDTree as KD
_d,_i=KD(RL).query(np.c_[Y.ravel(),Z.ravel()],k=6); _w=1/(_d+.5)**2; _w/=_w.sum(1)[:,None]; HH,SL,EX=[(RP[_i,k]*_w).sum(1).reshape(Y.shape) for k in(0,1,2)]; d_in=dist(LS(RL))
PIN=SP([tuple(q) for q in RL]+[D(1090,300),D(262,300)]).buffer(0)
TOP=SP(M([(-200,-200),(1500,-200),(1500,458),(1094,460),(1088,470)])+[q for q in M([(1078,506,676),(1061,529,684.5),(1040,537,687.5),(960,539,684.5),(860,538,674.7),(812,535,671.6),(790,527,671),(766,512),(745,493),(722,474),(700,462),(672,456),(620,454),(560,457),(460,467),(372,470)])]+M([(320,474),(280,482),(262,490),(-200,490)])).buffer(0)
d_out=np.where(ins(FADE),dist(FADE.exterior),0); t=d_in/(d_in+d_out+1e-6)
hout=np.where(ins(PIN),HH,np.where(ins(FADE),HH*(1-S3(np.clip(t,0,1)**EX)),0)); d_t=np.where(ins(TOP),0,dist(TOP.exterior)); ramp=SL*(np.sqrt(d_t**2+9)-3)
H=np.maximum(smin(hout,ramp,np.clip(.35*HH,.02,13)),0); H=np.where(d_t>0,H,0); H=gaussian_filter(H,(1.4,.6))
_wz=13+13*(1-S3((Y-972)/14)); HLIP=H.copy(); H=H*(1-S3((Z-499)/_wz)*S3((Y-960)/14)*(1-S3((Y-1180)/70)))      # above the opening the panel runs straight into the pocket's rear wall
FWD=lambda y:1-S3((np.asarray(y,float)-1010)/270)      # full depth to y 1010, none from 1280 (there the photo shows the face level)
def DIP(y,z,top=602.,g=17.5,y0=958.): y,z=np.asarray(y,float),np.asarray(z,float); q=np.clip((top-z)/74,0,1.5); q=smin(q,1.,.12); return g*q*q*FWD(y)*S3((y-y0)/20)
_low=S3((Z-499)/_wz)                                          # below the opening the lip's own shape takes over
MDIP=DIP(Y,Z)*_low
E=lambda y:-12*S3((np.asarray(y,float)-1700)/190); EY=E(Y); MAIN=smin(668-H,673.6,2.)+MDIP+EY       # at the front end the dashboard would push the card into the steel: the steel wins
# ---- leather insert, crowned, edges rolled in
def crown(p,x0,r=11,h=6.,b=0): d=np.clip(sd(p),0,r); return x0+h*(1-np.sqrt(np.clip(1-(1-d/r)**2,0,1)))-b*S3(np.clip(sd(p),0,45)/45)
PAD=np.minimum(crown(REAR,664.5,b=1.5),crown(FRONT,665.,b=1.)); PADR=clamp(crown(REAR,664.5,b=1.5))+EY; PADF=crown(FRONT,665.,b=1.)+.7*(1-S3((Y-1060)/140))+DIP(Y,Z,y0=948.)
# molding strip: two flat sides that meet in a ridge at the front (photo and scan), a level strip behind
RL0,RL1,RH=np.array([935.,597.5]),np.array([1022.5,710.]),15.5      # ridge line in the card's plane, and its height
_t=(RL1-RL0)/np.linalg.norm(RL1-RL0); _n=np.array([_t[1],-_t[0]])        # _n points rearward
def smax(a,b,k): return np.maximum(a,b)+np.maximum(k-np.abs(a-b),0)**2/(4*k)
def strip_h(y,z):
    y,z=np.asarray(y,float),np.asarray(z,float); d=(y-RL0[0])*_n[0]+(z-RL0[1])*_n[1]
    front=RH+.22*d; rear=RH-.35*d; h=smin(front,rear,2.5); base=5.5-2.8*S3((1480-y)/190)-1.2*S3((1335-y)/250); return smax(h,base,6.)
def STRIPX(y,z): return 668-strip_h(y,z)
def edge5(p,P,r=5.,h=3.5): d=np.where(shapely.contains(p,P),shapely.distance(p.exterior,P),0); return h*(1-np.sqrt(np.clip(1-(1-np.clip(d,0,r)/r)**2,0,1)))
STR=STRIPX(Y,Z)+edge5(STRIP,_P)+EY                 # coarse copy; the strip itself is drawn on its own finer grid
FLOOR=674.5+np.maximum(DIP(Y,Z,y0=948.)*S3((Z-515)/14)-2.2,0)+EY          # bed of the leather; 1 mm is left under the insert's rolled-in edge
BACKF=np.maximum(676.8,smax(np.full_like(Y,676.8),np.maximum(MAIN-EY+3.6,np.where(ins(INS.buffer(5)),FLOOR-EY+2.2,600.)),.4))+EY      # back of the panel: as before, and further out where the face turns inward
PWALL=678.+(6.3+(1-S3((Z-493)/8))*(5.3-2.0*S3((Y-1090)/14)-1.6*S3((Y-1126)/14)))*S3((Y-966)/20)*(1-S3((Y-1262)/6))*S3((Z-410)/15)          # pocket's rear wall, inside face, fitted to door-inside 2.3 (steel, foam, sealing bead, the window lifter's nut) with about 1 mm of air: 21.6 mm behind the flat face in front, 19.6 where the coin holder ends, 18 behind it, 16.3 in the upper third. STILL A GUESS until measured: the scan reads 24 to 30
# ---- upper roll
RT=[(105,212),(140,218),(250,234.5),(400,243),(600,250),(830,253),(900,247),(960,238),(1045,229),(1060,227),(1086,222.5),(1095,225),(1108,241),(1121,261),(1131,277),(1139,292),(1142,310),(1142,360)]
ROLL=rnd(SP(soft(M(RT[:-1],672)+M(ROLLB[::-1],664))),5).intersection(FC)
FCT=SP(M([(1087,205),(1056,236),(1051,300),(1030,333),(960,338),(880,342),(880,430),(1230,430),(1230,205)],656))
_f=np.where(ins(FCT),dist(FCT.exterior),0)*np.clip((1262-Y)/110,0,1)
_d=np.clip(sd(ROLL),0,14); RSF=smin(clamp(652.5+16.5*S3(_f/11)+12*(1-np.sqrt(np.clip(1-(1-_d/14)**2,0,1)))),673.8,2.)+EY

# behind y 1282 the surfaces are the former drawing's to the last control point, so that the new front third joins the rest without a seam
import importlib.util as _iu; _sp=_iu.spec_from_file_location('doorfield_old','work/w/build/doorfield.py'); OLD=_iu.module_from_spec(_sp); _sp.loader.exec_module(OLD)
_w=S3((Y-1256)/24)
MAIN,PADF,PADR,FLOOR=[(1-_w)*a+_w*b for a,b in((MAIN,OLD.MAIN),(PADF,OLD.PADF),(OLD.PADR,OLD.PADR),(FLOOR,OLD.FLOOR))]; BACKF=(1-_w)*BACKF+_w*(676.8+EY)
RIM=5.8*S3((Y-996)/12)*(1-S3((Y-1120)/12))       # the lip's rolled rim is thinner where the coin holder stands
CUTY=1300.          # the new front part ends here
