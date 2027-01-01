import numpy as np, doorfield as F, rollface as Q, shapely
from scipy.interpolate import RegularGridInterpolator as RG
c=np.load('work/w/nt/clr.npz',allow_pickle=True); ys,zs,b=c['ys'],c['zs'],c['best']
R=RG((Q.ys,Q.zs),668-Q.RS,bounds_error=False); M=RG((F.YS,F.ZS),668-F.MAIN,bounds_error=False)
print('gap between the door panel and the dashboard as the car model has it, mm'); print('z\\y',*(f'{int(y):4d}' for y in ys))
for j,z in enumerate(zs):
    r=[]
    for i,y in enumerate(ys):
        p=shapely.Point(y,z)
        h=float(R((y,z))) if F.ROLL.contains(p) else float(F.strip_h(y,z)) if F.STRIP.contains(p) else float(M((y,z))) if F.OUT.contains(p) else np.nan
        g=b[i,j]-h; r.append('   .' if not np.isfinite(g) or g>90 else f'{g:4.0f}')
    print(int(z),*r)
