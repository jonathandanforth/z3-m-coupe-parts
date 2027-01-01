from rend import *
import wheels
from lib import PARTS as P
for k,x,y in(('front',711,0),('rear',746,2459)):
    n=[a for a in P if a.endswith(k)]; ms=meshes(n,P)
    ms=[(m,c) for m,c in ms if m.bounds[0][0]>0]
    a=render(ms,look((x+1500,y-250,560),(x,y,316)),(800,800),yfov=.48); b=render(ms,look((x-1100,y+900,700),(x,y,316)),(800,800),yfov=.48)
    s=Image.new('RGB',(1600,800)); s.paste(a,(0,0)); s.paste(b,(800,0)); s.save(f'v_{k}.png')
