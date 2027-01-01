"""Draft 13.7's door fields are doorfield.py with the changes below (kept as a patch, so that the older drawing can be made again at any time)."""
s=open('work/w/build/doorfield.py').read()
def rep(a,b,n=1):
    global s; assert s.count(a)>=1,a[:60]; s=s.replace(a,b)
rep("YS=grev(838,1902,124); ZS=grev(364,852,100)","YS=grev(838,1902,124); ZS=grev(364,852,100)")
# the dashboard's clearance no longer dents the faces: they are drawn clean and checked against it afterwards
rep("def clamp(X,g=2.): lo=CLD+g;","def clamp(X,g=2.): return X\ndef clamp_old(X,g=2.): lo=CLD+g;")
rep("CL=np.load('work/w/build/door_clearance.npy')-X0+668+LEAN*(Z-560)","CL=np.zeros_like(Y)")
# lip: front end fitted to the owner's scan (lip.py)
rep("_r=np.array(curve(RIDGE,14))","import os as _os; _par=np.load(_os.path.join(_os.path.dirname(__file__),'par.npy'))\nfor _k6 in range(6): _q=list(RIDGE[len(RIDGE)-7+_k6]); _q[2]+=_par[_k6]; _q[4]=_par[6+_k6]; RIDGE[len(RIDGE)-7+_k6]=tuple(_q)\n_r=np.array(curve(RIDGE,14))")
rep("FADE=SP(M([(246,520),(268,562),(340,590),(450,600),(590,606),(680,650),(760,690),(1060,684),(1100,645),(1113,560),(1112,485),(1094,460),(1000,400),(262,400),(250,470)]))",
    "FADE=SP(M([(246,520),(268,562),(340,590),(450,600),(590,606),(680,650),(760,690),(960,686)])+[(958+_par[12],402+_par[13]),(944+_par[12],424+_par[13]),(940+_par[12],470),(940+_par[12],507),(947+_par[12],545),(958+_par[12],575)]+M([(1000,400),(262,400),(250,470)])).buffer(0)")
rep("H=gaussian_filter(H,(1.4,.6))","H=gaussian_filter(H,(1.4,.6))")
# the insert's lower front end and the panel below it turn inward, toward the pocket
rep("E=lambda y:-12*S3","""_wz=13+13*(1-S3((Y-972)/14)); HLIP=H.copy(); H=H*(1-S3((Z-502)/14)*S3((Y-960)/14)*(1-S3((Y-1180)/70)))      # above the opening the panel runs straight into the pocket's rear wall
FWD=lambda y:1-S3((np.asarray(y,float)-1010)/270)      # full depth to y 1010, none from 1280 (there the photo shows the face level)
def DIP(y,z,top=602.,g=17.5,y0=958.): y,z=np.asarray(y,float),np.asarray(z,float); q=np.clip((top-z)/74,0,1.5); q=smin(q,1.,.12); return g*q*q*FWD(y)*S3((y-y0)/20)
_low=S3((Z-499)/_wz)                                          # below the opening the lip's own shape takes over
MDIP=DIP(Y,Z)*_low
E=lambda y:-12*S3""")
rep("MAIN=smin(clamp(668-H),673.6,2.)+EY","MAIN=smin(668-H,673.6,2.)+MDIP+EY")
rep("PADF=smin(clamp(crown(FRONT,665.,b=1.)),671.2,2.)","PADF=crown(FRONT,665.,b=1.)+.7*(1-S3((Y-1060)/140))+DIP(Y,Z,y0=948.)")
i=s.index("FLOOR=np.maximum(674.5,"); j=s.index("# ---- upper roll")
s=s[:i]+"""# molding strip: two flat sides that meet in a ridge at the front (photo and scan), a level strip behind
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
"""+s[j:]
rep("import numpy as np, shapely","import sys; sys.path.append('work/w/build')\nimport numpy as np, shapely")
rep("OPEN=rnd(SP(M(soft([(787,545,655),(805,551,662),(840,554,664),(1000,552,664),(1040,550,664),(1058,545,662),(1064,549,658),(1062,570,640),(1045,585,637)","OPEN=rnd(SP(M(soft([(787,545,651),(805,551,656),(840,554,669.4),(880,554,674),(920,553,678),(960,552.5,682),(1000,552,684.7),(1040,550,685.5),(1058,545,685.3),(1064,549,681),(1063.5,560,668),(1062,570,659),(1055,578,649),(1045,585,640)")
rep("FRONT=rnd(SP(M(soft([(580,345)]+ST_[2:]+[(1087,478),(1078,506),(1061,529),(1040,537),(960,539),(860,538),(812,535),(790,527),(766,512)","FRONT=rnd(SP(M(soft([(q+(668,))[:3] for q in [(580,345)]+ST_[2:]+[(1087,478,671),(1078,506,676),(1061,529,684.5),(1040,537,687.5),(960,539,684.5),(860,538,674.7),(812,535,671.6),(790,527,671),(766,512)")
rep("(576,455),(574,440),(575,400)])","(576,455),(574,440),(575,400)]])")
rep("for q in M([(1078,506),(1061,529),(1040,537),(960,539),(860,538),(812,535),(790,527),","for q in M([(1078,506,676),(1061,529,684.5),(1040,537,687.5),(960,539,684.5),(860,538,674.7),(812,535,671.6),(790,527,671),")
rep("S3((Z-502)/14)*S3((Y-960)/14)","S3((Z-499)/_wz)*S3((Y-960)/14)")
s+='''
# behind y 1282 the surfaces are the former drawing's to the last control point, so that the new front third joins the rest without a seam
import importlib.util as _iu; _sp=_iu.spec_from_file_location('doorfield_old','work/w/build/doorfield.py'); OLD=_iu.module_from_spec(_sp); _sp.loader.exec_module(OLD)
_w=S3((Y-1256)/24)
MAIN,PADF,PADR,FLOOR=[(1-_w)*a+_w*b for a,b in((MAIN,OLD.MAIN),(PADF,OLD.PADF),(OLD.PADR,OLD.PADR),(FLOOR,OLD.FLOOR))]; BACKF=(1-_w)*BACKF+_w*(676.8+EY)
RIM=5.8*S3((Y-996)/12)*(1-S3((Y-1120)/12))       # the lip's rolled rim is thinner where the coin holder stands
CUTY=1300.          # the new front part ends here
'''
open('work/w/b137/doorfield.py','w').write(s)
