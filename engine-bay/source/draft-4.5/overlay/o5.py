from ortho import *
c=np.array([85,125,740.]);im,rt,up=view('',(0,0,1),(0,1,0),c,115,260,3.6);print(rt)
gridon(im,115,260,3.6,85 if rt[0]>0 else -85,125).save('work/web/mtop.png')
