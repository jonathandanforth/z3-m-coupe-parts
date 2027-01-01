from lin import *; import trimesh
from scipy.spatial import ConvexHull
m_=trimesh.load('interior/stl/steering_wheel_rim.stl'); m_.merge_vertices(); V=np.asarray(m_.vertices)+SH; V=V[::max(1,len(V)//9000)]; c=V.mean(0); U,Sg,Vt=np.linalg.svd(V-c,full_matrices=False); ax=Vt[2]; ax*=np.sign(ax[1]); rr=(V-c)-np.outer((V-c)@ax,ax); rad=np.linalg.norm(rr,axis=1)
print('rim centre',c.round(1),'axis',ax.round(4),'turn deg',round(np.degrees(np.arctan2(ax[0],ax[1])),2),'outer r',rad.max().round(1),'inner',rad.min().round(1))
s_=lambda s:np.array([tuple(map(float,p.split(','))) for p in s.split()])
W={'0446':s_('62,110 62,180 80,270 115,370 155,460 215,610 280,750 370,950 460,1120 540,1260 620,1360 700,1440 760,1480 800,1485 840,1460 855,1420 830,1270 790,1150 720,960 640,790 560,640 470,460 390,320 300,180 230,95 170,60 120,57')/2.9+[470,270],
'0484':(s_('1660,110 1555,300 1480,450 1400,640 1320,810 1240,980 1170,1160 1110,1310 1090,1370 1100,1410 1140,1435 1190,1430 1450,890 1550,690 1640,520 1720,330 1790,180 1805,120 1790,80 1750,58 1700,70')-[936,0])/4.6+[1370,210],
'0469':s_('210,430 213,380 225,300 250,220 285,150 325,90 360,62 395,55 430,65 455,100 464,150 460,210 440,290 405,370 370,430 330,480 290,510 255,515 225,490')*.78125+[600,0],
'0434':(s_('783,240 795,320 825,410 870,480 930,525 990,545 1040,545 1090,520 1125,470 1145,400 1145,330 1125,250 1090,180 1040,125 980,90 920,75 870,82 825,115 795,165')-[646,0])*1.09375+[300,200],
'0537':(s_('775,915 790,830 830,770 890,735 970,722 1050,735 1115,780 1155,840 1170,915 1155,1000 1110,1065 1045,1100 970,1112 890,1100 830,1060 790,1000')-[646,700])*3.2}
WT={'0446':1,'0484':1,'0469':.7,'0434':.6,'0537':.25}
def f(y,F=None,use=None):
    X=(V-c)@rot(y[:3]).T+c+y[3:6]; R=[]
    for k,z in W.items():
        if use and k not in use: continue
        p=prj(k,X); h=p[ConvexHull(p).vertices]; h=np.vstack([h,h[:1]]); d=np.linalg.norm(dline(h,z),axis=1); 
        # signed: inside or outside
        sg=np.array([cv2.pointPolygonTest(h.astype(np.float32),(float(a),float(b)),False) for a,b in z]); d=d*sg
        if F is not None: F[k]=d
        R.append(d*WT[k])
    return np.concatenate(R+[[y[:3]@ax*20]])
F={}; f(np.zeros(6),F); print('now',{k:(round(float(np.sqrt((d**2).mean())),1)) for k,d in F.items()})
for use in(None,['0446','0484'],['0469','0434','0537'],['0446','0484','0537'],['0446','0434'],['0484','0469']):
    o=least_squares(lambda y:f(y,None,use),np.zeros(6),x_scale=[.02]*3+[3]*3,loss='soft_l1',f_scale=2); y=o.x; a=rot(y[:3])@ax; F={}; f(y,F); print(use or 'all','axis',a.round(4),'turn deg',round(np.degrees(np.arctan2(a[0],a[1])),2),'tilt',round(np.degrees(np.arcsin(a[2])),2),'move',y[3:6].round(1),{k:(round(float(np.sqrt((d**2).mean())),1)) for k,d in F.items()})
    if use is None: np.save('whall.npy',y); print({k:d.round(1).tolist() for k,d in F.items()})
