from ortho import *
D=(F+UE)/2**.5;SV=(UE-F)/2**.5
# center l=5,s=20
c=O+LE*5+SV*20+D*100
im,rt,up=view('',D,SV,c,95,85,8);print('right.l',rt@LE)
gridon(im,95,85,8,5 if rt@LE>0 else -5,20).save('work/web/od.png')
