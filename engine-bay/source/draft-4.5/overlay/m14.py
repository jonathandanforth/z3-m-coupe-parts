import sys;sys.path.insert(0,'work')
from p6case import *
p=np.load('work/p6case.npy');R=Ro.from_rotvec(p[:3]).as_matrix();e=-R.T@p[3:6]
def at(px,z):d=R.T@np.array([(px[0]-768)/F6,(px[1]-1024)/F6,1.]);return e+d*z
print('socket px',pj(p,np.array([[207.5,112,201.],[180,112,201],[100,112,201],[0,112,201],[-100,112,201]])).round(0).tolist())
L=[((339,600),804),((331,560),797),((322,515),790),((327,470),783),((350,425),776),((375,380),768),((403,335),760),((420,295),754),((424,255),748),((418,190),738),((412,120),726),((406,50),714),((400,0),706)]
for a,z in L:print(a,z,at(a,z).round(0).tolist())
