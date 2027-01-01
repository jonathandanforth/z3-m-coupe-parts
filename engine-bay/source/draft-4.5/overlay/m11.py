import sys;sys.argv=['x'];sys.path.insert(0,'/tmp')
from ov5 import *
D=lambda x,y:(x/1.9,1090+y/1.9)
def P(n,pts,hs=(-65,-75,-85,-95)):
    for p in pts:print(n,p,[tuple(on5(D(*p),'h',h).round(0).astype(int).tolist()) for h in hs])
P('arm on u=187',[(330,440),(390,300),(390,200),(250,500)]);print([on5(D(*p),'u',187).round(0).tolist() for p in((330,440),(390,300),(390,200),(250,500),(345,440))])
P('relief top',[(715,290)]);P('relief side',[(640,330),(760,390)]);P('relief low',[(590,480),(690,520)]);P('hex',[(740,465)])
P('pipe',[(390,480),(390,520),(580,480),(580,530)]);P('block',[(410,400),(520,400),(520,450)]);P('flange',[(500,385),(612,385)]);P('tube start',[(530,350),(608,350)]);P('tube bend',[(560,260),(640,215),(620,300),(700,235)])
P('pressure screw',[(265,410)])
E5=lambda x,y:(740+x/1.75,1110+y/1.75)
for n,p in(('tube run',(1040/1.9,1090+215/1.9)),('tube run',E5(0,187)),('tube run',E5(150,200)),('tube bend',E5(250,235)),('tube',E5(330,370)),('tube',E5(385,480)),('tube end',E5(410,560)),('tube low',E5(450,590))):print(n,p,[tuple(on5(p,'h',h).round(0).astype(int).tolist()) for h in(-70,-90,-110,-140,-170,-200)])
for n,p in(('cup l',E5(325,620)),('cup r',E5(562,640)),('cup top',E5(470,530)),('plate screw',E5(645,222)),('post',E5(507,265)),('post',E5(862,290)),('post',E5(885,610)),('bracket',E5(487,460))):print(n,[tuple(on5(p,'h',h).round(0).astype(int).tolist()) for h in(-90,-110,-140,-170,-190,-210)])
