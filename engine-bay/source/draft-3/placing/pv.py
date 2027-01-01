"""pv.py out ex,ey,ez fx,fy,fz fov [W,H] : scan only from a point"""
import sys
from persp import *
from PIL import Image
o=sys.argv[1];e,f=[tuple(map(float,q.split(','))) for q in sys.argv[2:4]];fov=float(sys.argv[4]);wh=tuple(map(int,sys.argv[5].split(','))) if len(sys.argv)>5 else (1300,900)
Image.fromarray(shot(e,f,fov,wh)).save(o,quality=88)
