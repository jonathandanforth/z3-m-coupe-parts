import sys,json; sys.path.insert(0,'work/w/build')
from ov3 import *
from scipy.optimize import least_squares
q=lambda s: np.array([float(t) for t in s.replace('(','').replace(')','').split(',')]).reshape(-1,2)
P=dict(
BM=q('(398,1000),(470,790),(540,752),(610,742),(700,760),(790,830),(850,910),(885,1000),(887,1100),(865,1190),(820,1255),(740,1300),(660,1310),(570,1285),(500,1230),(440,1130)')/1.4,
BR=q('(862,640),(870,560),(900,490),(945,450),(1000,436),(1070,455),(1130,500),(1185,570),(1220,650),(1225,740),(1205,830),(1170,905),(1100,942),(1030,930),(960,880),(905,800),(870,710)')/1.4,
BL=q('(200,1165),(270,1195),(350,1260),(405,1340),(435,1420),(438,1520),(420,1610),(370,1690),(300,1750),(200,1800),(110,1822)')/1.4,
TM=q('(450,15),(510,90),(555,190),(577,300),(570,420),(535,520),(470,610),(390,680),(280,730),(180,730),(90,695),(0,610)')/1.4,
TR=q('(553,30),(570,130),(600,220),(650,300),(710,365),(790,400),(860,395),(930,340),(980,250),(1005,140),(1013,50)')/1.4)
SEAM=q('(1345,810),(1180,975),(1000,1155),(800,1365),(600,1575),(330,1860)')/1.4
if __name__=='__main__':
    import console,base
    from console import TC,fr,KS,ZH,ZG,yc,SURF,_pc,kx
    from build123d import Pos,Vector
    c0=np.array(tuple((TC*Pos(-136,yc,0)).position)); 
    def loc(l):
        l=TC*l; o=np.array(tuple(l.position)); from build123d import Plane; p=Plane(l); return np.array([float(t) for t in c0+(o-c0)*KS]),np.array(tuple(p.x_dir)),np.array(tuple(p.y_dir)),np.array(tuple(p.z_dir))
    CIR={k:loc(fr(z,x)) for k,z,x in(('BL',ZG,-63),('BM',ZG,0),('BR',ZG,63),('TL',ZH,-63),('TM',ZH,0),('TR',ZH,63))}
    for k,v in CIR.items(): print(k,v[0].round(1),'normal',v[3].round(2))
    sl=[]; 
    for y in np.linspace(-95,95,9):
        for z in (56.8,): o,_,_,n=loc(fr(z,y)); sl.append(o)
    pickle.dump((CIR,np.array(sl)),open('o/n1geo.pkl','wb'))
