import sys
from vw import *
pairp(sys.argv[1],tuple(map(int,sys.argv[2].split(','))),float(sys.argv[3]),only=set(sys.argv[4].split(',')))
