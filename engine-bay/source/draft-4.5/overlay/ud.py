"""ud.py out box scale panels [new names] : dark red photo, model with sway bar and rack"""
import sys;sys.path.insert(0,'work')
import underd
from underd import *
def U(new=(),drop=()):return under(new,drop=('left-frame','right-frame','front-panel-lower','condenser-arm')+tuple(drop),body=('front_crossmember','rack.','rack_bolts','sway_bar','boot'))
if __name__=='__main__':
    a=sys.argv;box=tuple(map(int,a[2].split(',')));M=U(a[5].split(',') if len(a)>5 else ());L=panels('work/camdru.npy','work/web/dru.png',box,float(a[3]),1.25,M=M)[:3];lay([L[i] for i in map(int,a[4].split(','))],a[1])
