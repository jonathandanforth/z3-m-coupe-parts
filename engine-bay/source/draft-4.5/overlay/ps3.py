import sys;sys.path.insert(0,'/tmp')
from dq import *
g=lambda x,y:(850+x*1.1074/2.4,300+y*1.1074/2.4)
for n,p in dict(low=(640,655),lowR=(735,645),right=(835,560),rtop=(745,500),left=(395,500),left2=(398,565),bolt=(690,660),ridgeTL=(540,340),ridgeTR=(615,330),ridgeB=(650,585),bossL=(395,400),bossT=(385,345),bossB=(420,455),bossR=(500,350),banjo=(345,410),hexL=(305,435),pipe0=(330,490),pipe1=(320,600),pipe2=(290,680),pipe3=(258,715),top=(560,270),port=(560,290),shoulderR=(700,370),hoseT=(60,300),hoseM=(120,440),hoseB=(200,870)).items():print(n,[(y,aty(g(*p),y)[0][[0,2]].round(0).tolist()) for y in(-235,-225,-215,-205,-190,-170,-140)])
