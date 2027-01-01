"""photo 6 over the lower timing case. ov6.py out x0,y0,x1,y1(photo px) scale files"""
import sys;OB=sys.argv[1:];sys.argv=['x'];sys.path[:0]=['work','project/w/s2']
from ov5 import *
_q=np.load('work/p6case.npy');R6=Ro.from_rotvec(_q[:3]).as_matrix()
def c6(v):return np.asarray(v)@R6.T+_q[3:6]
if __name__=='__main__':
    ms=[load(a) for a in OB[3:]];three(OB[0],'work/web/e719a83d.png',[(c6(m.vertices),m.faces,c) for m,c in ms],tuple(map(int,OB[1].split(','))),float(OB[2]),1520.,g=.8)
