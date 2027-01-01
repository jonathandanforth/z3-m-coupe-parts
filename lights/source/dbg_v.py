import sys; sys.path[:0]=['work/ov','work/w']
from crops import *
G=lamps('headlight',skip=['cover','lens','label'])
C=lambda n:(230,190,40) if 'reflector' in n and 'turn' not in n else (60,120,220) if 'housing_rear' in n else (150,150,155) if 'housing' in n else (220,90,60) if 'bulb' in n else (90,200,90) if 'adj' in n or 'socket' in n else (200,120,220)
o=[]
for n in ('z50a','z50b'):
    p,im=cc(n); ID,Z,N=render(p,G,*im.size); a=shade(ID,N,[C(g[0]) for g in G],p); o.append(a)
Image.fromarray(np.concatenate(o,1)).resize((1900,712)).save('work/ov/out/dbg.png')
