from tl_dims import *
x,z=np.meshgrid(np.arange(380,722,3.),np.arange(570,764,3.)); from shapely import contains_xy
k=contains_xy(L0,x,z); x,z=x[k],z[k]; g=TL.y(x,z)-SHEET(x,z); i=g.argmin(); print('least skin-sheet',g[i].round(1),x[i],z[i],'max',g.max().round(1)); q=TL.y(x,z)-BACK(x,z); j=np.where(q<16.4)[0]; print('shallow pts',len(j),np.c_[x,z,q][j][::8].round().tolist()[:12]); print('outline moved',L0.hausdorff_distance(rnd(outline('tail_lamp'),.6)))
