"""Long clip plate on the back of the door card with side airbag, from a sharp close-up of a right-hand card's back, laid over the card's measured edge (1 mm at eleven points)."""
import numpy as np, shapely, math
from shapely.geometry import Polygon as SP
p_=np.load('work/w/e1/o/k1T.npy') if 0 else np.array([7.88972694e+00,-2.36209736e-01,1.79890565e+03,6.24923005e+02])
def T(uv,h=0.):                 # displayed photo px -> (y,z); h = how far below the clip discs' plane
    S,th,tx,tz=p_; S=S*200/(200+h); d=(np.atleast_2d(np.array(uv,float))*1.024-[771,1024])/S; c,s=np.cos(th),np.sin(th); return np.c_[tx-(d[:,0]*c-d[:,1]*s),tz-(d[:,0]*s+d[:,1]*c)]
g=lambda P,h=5.: SP([tuple(q) for q in T(P,h)])
PLATE=g([(546,88),(862,152),(876,165),(878,1100),(800,1330),(772,1402),(778,1480),(815,1728),(645,1743),(615,1700),(574,1545),(555,1400),(545,1000),(537,640),(497,575),(480,520),(480,385),(490,352),(520,298),(560,290),(598,262),(610,225),(604,180),(575,155),(546,148)])
UPPER=g([(546,88),(862,152),(876,165),(876,200),(546,140)]); STEP1=T([(520,298),(876,355)],5.)
PAD1=g([(478,382),(600,378),(626,392),(634,410),(634,510),(618,532),(500,540),(480,520)],2.); PAD2=g([(574,1545),(590,1525),(705,1512),(714,1530),(728,1655),(700,1690),(640,1735),(612,1700)],2.)
RIBS=[T(q,4.) for q in([(556,338),(556,382)],[(550,535),(560,640)],[(632,1440),(642,1530)],[(676,1690),(684,1740)],[(728,1655),(808,1642)])]
SQ=[g(q) for q in([(612,1108),(652,1075),(680,1100),(640,1140)],[(762,1252),(797,1220),(823,1245),(788,1280)])]
BOSS=T([(700,1187)],2.)[0]; BR=(72/7.7,16/7.7)
CLIP=[T([(532,450)])[0],T([(650,1625)])[0]]
DISC=T([(757,645)],5.)[0]; BOX=g([(732,768),(815,768),(818,1000),(738,1000)]); RH=T([(735,265)],5.)[0]
STUD=T([(560,235)],5.)[0]; STUD2=T([(990,330)],5.)[0]
if __name__=='__main__':
    print('plate',np.round(PLATE.bounds,1),'clips',np.round(CLIP,1),'boss',BOSS.round(1),'openings',[np.round(q.centroid.coords[0],1).tolist() for q in SQ],'studs',STUD.round(1),STUD2.round(1),'pads',np.round(PAD1.bounds,1),np.round(PAD2.bounds,1))
