"""ud2.py out box scale panels gain [new names]: like ud without sway bar and rack; model lit brighter"""
import sys;sys.path.insert(0,'work')
import underd
from underd import *
from PIL import Image,ImageEnhance
def go(out,box,s,pn,g=1.25,new=(),mg=1.15,drop=()):
    M=under(new,drop=('left-frame','right-frame','front-panel-lower','condenser-arm')+tuple(drop),body=('nothing_',));L=panels('work/camdru.npy','work/web/dru.png',box,s,g,M=M,mg=mg)[:3];L=list(L);L[2]=L[2].point(lambda q:min(255,int(255*(q/255)**.6*1.15)));lay([L[i] for i in pn],out)
if __name__=='__main__':
    a=sys.argv;go(a[1],tuple(map(int,a[2].split(','))),float(a[3]),list(map(int,a[4].split(','))),float(a[5]),a[6].split(',') if len(a)>6 else ())
