import sys; sys.path[:0]=['work/ov','work/w']
from ovt import *; from surf import TL
import r6; import rect as RR
r6.rect=RR.rect; RR.cc=cc
Y=lambda x,z:TL.y(x,z)+6.
if __name__=='__main__':
    for k,(a,b) in enumerate(((370,560),(540,740))):
        P=r6.pan([('b52',1),('b53',-1)],Y,a,b,560,775,.17); r6.cols(P,1,f'out/ta{k}.jpg')
    P=r6.pan([('r38L',1),('r38R',-1),('r51L',1),('r51R',-1),('r40L',1),('r40R',-1)],Y,370,740,560,775,.4); r6.cols(P,2,'out/ta2.jpg')
