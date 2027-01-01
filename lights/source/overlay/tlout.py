import sys; sys.path[:0]=['work/ov','work/w']
from r11 import *; import json
c1,c2=(430,640),(590,660)
rays=[(c1,a) for a in range(100,236,5)]+[(c2,a) for a in range(-125,111,5)]
def red(I):  # lens: first pixel, coming from outside, that is no longer black seal -> handled inside out as dark run
    return I.max(-1)<58
D=run(rays,mask,dys=np.array([12]))[1][0]; 
pl=[(c[0]+d*np.cos(np.radians(a)),c[1]+d*np.sin(np.radians(a))) for (c,a),d in zip(rays,np.nanmean([np.nanmedian(D[[0,2,4,6]],0),np.nanmedian(D[[1,3,5]],0)],0))]
sp=np.nanstd(D[:7],0); print([(round(x),round(z),round(s,1)) for (x,z),s in zip(pl,sp)])
json.dump({'opening':[list(map(float,p)) for p in pl]},open('work/ov/tl_out.json','w'))
