import re
s=open('fitcar.py').read().split("if __name__")[0]; import sys; sys.argv=['x']
exec(s)
base=np.array([531.5,2300.4,833.4,-16.8,-1.9,-.4])
CASE=CASE[3:]   # only top skin and back; front lip is what we want to learn
for dy in (0,-2,-4,-6,-8,-10):
    y=base[1]+dy
    f=lambda q:res(np.r_[q[0],y,q[1:]])
    b=min((least_squares(f,[533,z,-15,0,0],loss='soft_l1',f_scale=3) for z in(830,838)),key=lambda q:q.cost)
    p=np.r_[b.x[0],y,b.x[1:]];r=res(p,1);n=np.array([o[2]!='top' for o in OBS])
    print(dy,p.round(1),'rms side %.1f height %.1f'%tuple(np.sqrt((r[n]**2).mean(0))),'mean height %.1f'%r[n][:,1].mean(),'gap',clear(p,1).round(1))
r=res(base,1);n=np.array([o[2]!='top' for o in OBS]);print('now rms',np.sqrt((r[n]**2).mean(0)))
