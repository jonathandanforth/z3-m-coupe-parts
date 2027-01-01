"""sv.py out x0,x1,y0,y1 [W] : scan from above, one picture"""
import sys
from obl import obl
o,l=sys.argv[1:3];W=int(sys.argv[3]) if len(sys.argv)>3 else 1500
obl((0,0,0),(0,0,1),(1,0,0),[float(q) for q in l.split(',')],W=W,scan=True).save(o,quality=88)
