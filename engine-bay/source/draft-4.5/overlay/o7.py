from ortho import *
im,rt,up=view('',(0,0,1),(0,1,0),np.array([-140,-20,760.]),75,75,8);print(rt);gridon(im,75,75,8,-140 if rt[0]>0 else 140,-20).save('work/web/cap.png')
