"""skipv.py cam photo out box s gain panels 'prefix,prefix': model without the parts whose names start so"""
import sys;sys.path.insert(0,'work')
from vq import *
import rcam
def without(pre):
    rcam.D='project/w/d3/light/';return meshes([t for t in rcam.table() if not t[2].startswith(tuple(pre))])
if __name__=='__main__':
    a=sys.argv;box=tuple(map(int,a[4].split(',')));M=without(a[8].split(','));L=panels(a[1],a[2],box,float(a[5]),float(a[6]),M=M)[:3];lay([L[i] for i in map(int,a[7].split(','))],a[3])
