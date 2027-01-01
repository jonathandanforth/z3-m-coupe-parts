import sys;sys.path.insert(0,'/tmp')
from tri2 import *
A=lambda X,Y:(190+X*1.08/1.6,480+Y*1.08/1.6)
def at(v,px,X):
    d=ray(v,px,2048,1536);t=(X-v[4])/d[0];return (v[4:7]+t*d)[1:].round(0).tolist()
print('gray, on the plane x -700: seam top, seam bottom, rib valleys/peaks at mid height, folds at top')
for n,p in dict(seam_top=(838,585),seam_bot=(838,780),valley1=(700,640),peak1=(660,620),valley2=(770,640),peak2=(735,620),gap_fold_r=(565,545),gap_fold_top=(610,520),notch1=(690,555),notch2=(790,590),hole1=(362,467),hole2=(398,480),hole3=(434,492),bolt_a=(205,460),bolt_b=(245,462),ball=(592,752),holehi=(195,235),pillar_edge=(150,560),top_front=(480,440),top_mid=(300,430),dark_r=(690,295)).items():print(n,at(G,A(*p),-700),at(G,A(*p),-712))
print('roadster')
for n,p in dict(seam_top=(255,390),seam_bot=(238,478),rib1=(200,370),rib2=(228,385),bolt1=(135,312),bolt2=(207,323),hole=(160,385),ball=(207,470),holehi=(38,262),strip_top=(80,235),wallbreak=(120,300)).items():print(n,at(D,r(*p),-700),at(D,r(*p),-712))
P=np.array([(288,610),(226,649),(197,661),(146,681),(104,691),(55,702),(4,708),(-37,708),(-71,698),(-103,690),(-135,681),(-165,664),(-194,652),(-225,643),(-251,631),(-273,618),(-289,610),(-298,601)],float)
from scipy.optimize import least_squares
s=least_squares(lambda q:np.hypot(P[:,0]-q[0],P[:,1]-q[1])-q[2],(0,300,400));print('circle',s.x.round(1),s.fun.round(1))
