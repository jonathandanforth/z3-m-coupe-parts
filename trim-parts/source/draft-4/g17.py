import numpy as np,ovt,sys
from f16 import T,W,H,D
n=list(T);uv=np.array([T[k][0] for k in n],float);X=np.array([[*T[k][1],D] for k in n],float)
f,r,t,_=ovt.pnp(uv,X,W,H,f=1491.);R16=ovt.Ro.from_rotvec(r)
from scipy.optimize import least_squares
def cam(v): # v: yaw, tilt x, tilt y, Cx,Cy ; height as in L016
    R=R16*ovt.Ro.from_euler('zxy',v[:3]); C=np.array([v[3],v[4],D+873.]); return f,R.as_rotvec(),-R.apply(C)
A=[((590,1192),(-128,2914)),((570,650),(-128,None)),((728,1208),(None,2914))]
def res(v):
    o=[]
    for px,(x,y) in A:
        h=hit(cam(v),px); 
        if x is not None:o.append(h[0]-x)
        if y is not None:o.append(h[1]-y)
    return np.r_[o,v[1:3]*300]
def hit(c,px,z=D):
    f,r,t=c;R=ovt.Ro.from_rotvec(r).as_matrix();C=-R.T@t;d=R.T@np.array([(px[0]-W/2)/f,(px[1]-H/2)/f,1]);p=C+(z-C[2])/d[2]*d;return p[:2]
s=least_squares(res,[0,0,0,-300,2750]);c17=cam(s.x)
if __name__=='__main__':
    print('L16 euler',R16.as_euler('xyz',degrees=True).round(1),'v',np.degrees(s.x[:3]).round(1),s.x[3:].round(),'res',s.fun.round(1))
    Q=dict(sock1=[(605,545),(672,560),(655,620),(585,595)],sock2=[(622,790),(690,805),(665,900),(598,878)],sock3=[(632,1070),(708,1090),(690,1155),(612,1135)],blkL=[(562,520),(570,650),(575,800),(582,1000),(590,1192)],blkR=[(690,520),(690,690),(640,790),(700,980),(712,985),(735,1100),(725,1210)],
    slotnut=[(705,640),(690,640),(705,655),(700,520),(715,630),(700,790),(745,785),(708,640),(740,640)],step=[(745,785),(735,520),(750,800),(780,1050),(805,1200),(720,980),(745,990),(800,1190)],ch=[(780,530),(810,560),(805,620),(845,690),(870,800),(885,900),(888,975),(775,800),(790,960),(815,1080),(830,1070),(810,610)],
    diag=[(870,1000),(895,975),(945,1000),(840,1205),(805,1190)],outer=[(790,525),(880,580),(905,680),(915,800),(940,1000),(980,1175)],rail=[(910,560),(940,800),(975,1000),(1010,1175),(970,560),(1000,780),(1040,1160),(1065,1140)],knob=[(910,540),(955,510),(990,580),(960,590)],notch=[(896,900),(925,905),(940,970),(935,990)],hole=[(1137,585),(1255,590),(1290,1000),(1150,1115)],fl=[(450,520),(460,650),(485,740),(530,800),(545,835),(530,870),(500,920),(480,970),(465,1200),(480,1232),(565,1228),(600,1230),(650,1215)],bolt=[(485,830)],rearedge=[(595,1192),(730,1210),(840,1208),(985,1175),(1040,1165)])
    for k,v in Q.items(): print(k,[hit(c17,p).round().astype(int).tolist() for p in v])

    M=[]
    for i,q in enumerate(('trim_jack_tray','trim_jack_tray_pads')):
        import trimesh
        m=trimesh.load(f'n5/out/{q}.stl');m.apply_transform(trimesh.transformations.rotation_matrix(-np.radians(2.23),(1,0,0),(0,2400,447.6)));m.apply_translation((15,-25,0));m.export(f'work/v{i}.stl');M.append((f'work/v{i}.stl',((0,1,.3),(1,.8,0))[i]))
    ovt.draw('ref/bat/L017.jpg',c17,M,'ovl/n17.png',crop=(380,480,1200,1260),scale=1.5,lw=1)
