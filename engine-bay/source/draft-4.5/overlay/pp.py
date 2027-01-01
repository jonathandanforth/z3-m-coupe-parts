import sys;sys.path.insert(0,'work')
from dq import *
d=lambda x,y:(1640+x/1.51,300+y/1.51)          # display px of the last picture to photo px
zz=lambda x,y:(1330+x*1.265/4,330+y*1.265/4)   # zoom 1
def s(n,p,Y):print(n,[(y,aty(p,y)[0][[0,2]].round(0).tolist()) for y in Y])
s('tri a',d(505,385),(-205,-215,-222));s('tri b',d(600,365),(-205,-215,-222));s('tri c',d(505,465),(-205,-215,-222));s('E',d(160,395),(-215,-222));s('E2',d(235,530),(-222,-228))
s('deckL',d(205,185),(-150,-160,-170));s('deckR',d(485,240),(-150,-160,-170))
print('black bracket')
for n,p in dict(top=(1150,170),holec=(1190,325),holeL=(1150,330),holeR=(1232,330),R1=(1320,300),R2=(1270,410),b1=(1060,290),armUL=(1080,250),armUR=(1140,250),knee=(1150,380),kneeR=(1185,420),s1=(1100,520),s2=(1145,500),low1=(990,740),low2=(1130,760),low3=(1150,560),b2=(930,650),pl=(1040,500),mid=(1060,600)).items():s(n,zz(*p),(-190,-205,-220,-232))
