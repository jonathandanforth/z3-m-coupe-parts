from ortho import *
D=(F+UE)/2**.5;SV=(UE-F)/2**.5
im,rt,up=view('',D,SV,O+LE*-65+SV*15+D*100,175,95,5);gridon(im,175,95,5,-65,15).save('work/web/od2.png')
im,rt,up=view('',UE,-F,O+LE*-65+F*30+UE*150,175,95,5);print(rt@LE,up@F);gridon(im,175,95,5,-65,-30).save('work/web/ou2.png')
