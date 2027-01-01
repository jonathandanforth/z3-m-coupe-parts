from pick import *
for k in 'abcdhlr': c,_=rays(k,[(100,100)]); print(k,'camera at',c.round())
def line(k,P):   # points given on X=768 plane -> where the same ray meets other depths
    c,_=rays(k,[(0,0)])
    for y,zz in P:
        d=np.array([768,y,zz])-c; print(k,(y,zz),[(x,*(c+d*((x-c[0])/d[0]))[1:].round(1)) for x in(692,700,710,725,740,755)])
line('l',[(1450,385),(1450,392),(1450,404),(1450,318),(1330,440),(1360,395),(1303,400),(1340,312),(1300,306)])
line('r',[(1650,372),(1720,370),(1700,366),(1650,315),(1740,378)])
line('h',[(1050,450),(1100,440),(1000,440),(990,360),(985,400)])
# front wall foot
f=lambda L,x:plane('h',disp('h',L),[1,0,.05],[x,0,423])
print('foot',f([(1060,730),(1160,640),(1285,540),(1350,480),(1430,420),(1540,290),(1640,180),(1720,60)],784).tolist())
for y in(890,896,902): print('slot on wall',y,plane('h',disp('h',[(1470,278),(1472,360),(1322,482),(1318,408)]),[0,1,0],[0,y,0]).tolist(),'rim',plane('h',disp('h',[(1480,262),(1484,372),(1330,500),(1305,405)]),[0,1,0],[0,y,0]).tolist())
