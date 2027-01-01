from ortho import *
import sys
for k,(c,w,h,s) in enumerate([((205,-15,720.),32,95,7),((205,295,720.),32,75,7)]):
    n=(.45,0,.9);im,rt,up=view('',n,(0,1,0),np.array(c),w,h,s);gridon(im,w,h,s,0,c[1]).save(f'work/web/rb{k}.png')
