import sys; sys.path[:0]=['work/ov','work/w']
from crops import *; import rect as RR, r6
Y=lambda x,z:2761-0.00022*x*x
P=[]
for a,b in ((-240,0),(0,240)): P+=r6.pan([('r38H',1),('r40H',1)],Y,a,b,1125,1195,.2)
r6.cols([P[0],P[2],P[1],P[3]],1,'out/hb3.jpg')
