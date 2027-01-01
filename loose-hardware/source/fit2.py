import cv2,numpy as np,trimesh,sys,os
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation as Ro
import cam
from fit import ray,place,T,L,k
def P(s): return [tuple(map(float,a.split(','))) for a in s.split()]
# name, photo, tile center, half, tile px, tile origin, polygon, origin pt, tip pt (view px), zh, zt
J=[
('loose_slotted_knob','T',(910,1040),85,640,(640,0),P('1145,118 1205,117 1225,140 1242,420 1238,515 1215,530 1180,527 1165,490 1158,405 1018,400 740,418 690,395 664,365 664,320 705,285 1035,262 1147,255'),(950,1040),(833,1043),9,5),
('loose_slotted_knob','T',(985,495),85,640,(0,0),P('40,370 48,300 75,210 120,140 165,105 215,98 265,110 305,145 325,190 330,262 570,295 612,330 622,370 600,410 520,448 305,420 285,460 240,510 170,537 110,518 65,460'),(955,492),(1062,505),9,5),
('loose_slotted_knob','L',(682,400),95,640,(0,0),P('205,130 225,50 270,38 350,65 365,105 385,330 400,370 402,385 490,410 525,455 520,510 460,565 350,595 220,585 145,540 128,490 160,430 240,395 215,200'),(682,455),(668,322),3,24),
('loose_push_rivet_sleeve','T',(728,778),50,640,(640,640),P('738,780 770,745 850,728 960,727 1080,738 1160,765 1188,795 1165,825 1085,840 1085,1130 1020,1225 985,1190 962,1080 972,845 942,845 912,1100 865,1222 825,1195 795,1100 810,830 760,815'),(728,755),(728,815),6,4),
('loose_push_rivet_screw','T',(800,868),55,380,(760,1140),P('1055,1252 1085,1270 1107,1310 1112,1340 1105,1380 1085,1410 1057,1420 1055,1372 805,1375 800,1350 803,1310 1055,1308'),(832,869),(757,868),4,2),
('loose_push_rivet_screw','T',(255,1030),52,380,(1140,1140),P('1330,1200 1395,1197 1450,1235 1475,1290 1470,1330 1430,1330 1400,1310 1390,1330 1250,1455 1220,1470 1190,1445 1192,1415 1345,1270 1355,1245'),(265,1010),(225,1062),4,1.5),
('loose_gold_trim_screw','T',(930,825),75,380,(380,0),P('395,80 420,78 600,165 632,180 665,138 682,132 690,145 680,172 710,172 722,190 720,215 680,275 650,298 630,292 620,278 600,288 588,280 592,245 612,218 580,205 420,115'),(950,828),(864,782),6,1),
('loose_gold_trim_screw','T',(462,1210),75,380,(760,0),P('835,35 855,50 985,205 1000,215 1055,208 1065,225 1075,245 1070,270 1010,335 965,348 950,340 955,310 920,308 912,290 945,240 850,75'),(474,1233),(418,1150),6,1),
('loose_black_washer_screw','T',(515,920),85,380,(1140,0),P('1175,65 1200,65 1385,165 1400,170 1440,135 1475,133 1488,150 1485,185 1497,200 1495,240 1455,292 1420,292 1395,303 1368,290 1370,240 1385,205 1365,205 1190,95'),(550,930),(447,865),7,1),
('loose_black_pan_screw','T',(605,1425),70,380,(1520,0),P('1630,0 1645,0 1690,60 1725,215 1735,262 1785,258 1783,272 1768,280 1788,295 1792,325 1770,350 1700,367 1660,365 1645,340 1645,298 1685,285 1660,150 1630,60'),(603,1455),(577,1357),5,1),
('loose_blunt_gold_screw','T',(800,1280),55,380,(0,380),P('45,478 75,485 240,555 255,560 278,512 300,518 297,540 325,548 342,580 330,630 285,685 258,680 252,655 228,678 210,665 232,610 220,605 40,525'),(818,1283),(757,1256),4,1.5),
('loose_tiny_screw','T',(1020,1145),40,380,(380,380),P('420,490 465,485 640,545 655,525 685,530 705,570 690,635 640,665 610,672 605,640 625,608 425,525'),(1036,1150),(990,1133),2.8,1.3),
('loose_tiny_screw','T',(505,1312),40,380,(760,380),P('820,595 825,570 1028,555 1040,505 1060,503 1100,540 1105,580 1090,625 1060,655 1045,650 1035,605 830,635'),(523,1312),(478,1314),2.8,1.3),
('loose_locknut_m6','T',(755,922),42,380,(380,760),P('455,855 500,830 600,812 640,825 700,880 715,915 690,1040 640,1075 535,1097 490,1080 430,975'),(755,922),(755,922),8,12),
('loose_locknut_m6','L',(1390,450),50,640,(0,1280),P('85,1555 100,1530 210,1395 260,1385 440,1390 465,1415 560,1640 550,1720 510,1790 440,1825 350,1835 270,1815 210,1760 170,1690'),(1395,470),(1380,440),4,4),
('loose_short_bolt_m5','L',(1128,245),55,640,(640,1280),P('880,1410 900,1380 960,1365 1025,1380 1035,1410 1020,1625 1070,1630 1115,1680 1105,1720 1078,1760 1065,1860 1010,1880 900,1885 815,1860 800,1755 762,1690 790,1645 862,1625'),(1125,262),(1126,210),5,15),
('loose_sheet_metal_nut','L',(1275,540),75,640,(1280,640),P('1420,727 1850,850 1865,880 1858,940 1830,970 1760,975 1748,1085 1805,1065 1835,1090 1832,1165 1795,1190 1730,1172 1640,1130 1345,1065 1362,800 1410,785'),(1318.5,594.5),(1215.2,564.6),0,0),
('loose_roller_cover_clip','L',(905,465),65,640,(640,640),P('955,695 975,740 990,830 975,900 945,925 940,1040 1090,840 1150,800 1225,850 1232,880 1215,920 1190,1060 1160,1065 1165,980 1110,960 900,1190 850,1185 730,1070 725,1040 745,1010 790,1000 770,945 785,905 895,890'),(905,430),(905,500),14,3),
('loose_plate_nut_m6','L',(1130,325),60,640,(1280,1280),P('1335,1610 1380,1540 1470,1500 1600,1490 1730,1505 1810,1550 1838,1605 1810,1665 1715,1700 1712,1760 1670,1790 1580,1800 1490,1790 1450,1760 1445,1705 1370,1670'),(1127,345),(1127,325),1,5)]
def run(i):
    n,ph,c,h,tp,org,pol,hp,tpnt,zh,zt=J[i];C=T if ph=='T' else L;m=trimesh.load(f'stl/{n}.stl');V,F=np.array(m.vertices),np.array(m.faces)
    im=C[0];sc=3. if ph=='T' else 2.
    pv=np.array([[(c[0]-h+(x-org[0])*2*h/tp)*k,(c[1]-h+(y-org[1])*2*h/tp)*k] for x,y in pol]);lo=pv.min(0)-22;hi=pv.max(0)+22;o=lo;W,Hh=((hi-lo)*sc).astype(int)
    a=cv2.warpAffine(im,np.float32([[sc,0,-o[0]*sc],[0,sc,-o[1]*sc]]),(int(W),int(Hh)),flags=cv2.INTER_CUBIC)
    gm=np.zeros((Hh,W),np.uint8);cv2.fillPoly(gm,[np.round((pv-o)*sc).astype(np.int32)],255,cv2.LINE_AA);ds=.5
    if 'screw' in n and ph=='T' and 'cap' not in n:
        wid={'gold_t':4.55,'black_':4.5,'blunt_':3.1,'tiny_s':2.55,'push_r':3.7}[n[6:12]];A_,B_=np.array(hp)*k,np.array(tpnt)*k;u_=(A_-B_)/np.linalg.norm(A_-B_);s_=np.linalg.norm(A_-B_)/np.linalg.norm(ray(C,hp,0)-ray(C,tpnt,0));e_=B_+u_*s_*(4.6 if 'black' in n or 'gold_t' in n else 1.3);q_=np.array([-u_[1],u_[0]])*s_*wid/2;cv2.fillPoly(gm,[np.round((np.array([e_+q_,A_+q_,A_-q_,e_-q_])-o)*sc).astype(np.int32)],255)
    def mask(X,s=1.):
        p=cv2.projectPoints(X,C[2],C[3],C[1],None)[0][:,0];p=(p-o)*sc*s;q=np.zeros((int(Hh*s),int(W*s)),np.uint8);Q=np.round(p[F]*16).astype(np.int32)
        v=(Q[:,1]-Q[:,0]);w=(Q[:,2]-Q[:,0]);Q=Q[(v[:,0]*w[:,1]-v[:,1]*w[:,0])>0]
        for t in Q: cv2.fillConvexPoly(q,t,255,cv2.LINE_8,4)
        return q
    f=cv2.resize(gm,(int(W*ds),int(Hh*ds)),interpolation=cv2.INTER_AREA).astype(float)/255
    def cost(p):
        s=p[6] if len(p)>6 else 1;X=place(V,p[:3],p[3:5],s);X[:,2]+=abs(p[5]);q=mask(X,ds)/255.;return 1-np.minimum(q,f).sum()/np.maximum(q,f).sum()+.01*abs(p[5])
    A,B=ray(C,hp,zh),ray(C,tpnt,zt);ax=A-B if hp!=tpnt else np.array([0,0,1. if zh>zt else -1.]);ax/=np.linalg.norm(ax)
    if 'sheet' in n:
        ux=B-A;ux[2]=0;ux/=np.linalg.norm(ux);R0=Ro.from_matrix(np.column_stack([ux,np.cross([0,0,1.],ux)*0+[0,0,1.],np.cross(ux,[0,0,1.])]));rs=[R0*Ro.from_euler('xyz',[q,0,z],degrees=True) for q in(0,180) for z in(0,)];cp=-cv2.Rodrigues(C[2])[0].T@np.ravel(C[3]);rs=[max(rs,key=lambda R:R.as_matrix()[:,2]@(cp-A))];rs=[rs[0]*Ro.from_euler('xyz',[x,y,z],degrees=True) for x in(-15,0,15) for y in(-12,0,12) for z in(0,)]
    elif 'clip' in n: rs=[Ro.from_euler('zy',[z,y],degrees=True) for z in range(0,360,45) for y in(-15,15)]
    else: rs=[Ro.align_vectors([ax],[[0,0,1.]])[0]*Ro.from_euler('z',r,degrees=True) for r in (range(0,60,20) if 'nut' in n or 'bolt' in n else ((0,180) if i==1 else (90,110,-70) if i==2 else range(0,180,45)) if 'knob' in n or 'sleeve' in n else (0,))]
    res=[]
    for R in rs:
        rv=R.as_rotvec();x0=np.r_[rv,A[:2],0];X=place(V,rv,A[:2]);
        pc=cv2.projectPoints(X,C[2],C[3],C[1],None)[0][:,0];d=(pc.min(0)+pc.max(0))/2-(pv.min(0)+pv.max(0))/2
        g=ray(C,(pv.min(0)+pv.max(0))/2/k,4)-ray(C,(pc.min(0)+pc.max(0))/2/k,4);x0[3:5]+=g[:2]
        sx=np.vstack([x0]+[x0+np.eye(6)[j]*[.2,.2,.2,1,1,.4][j] for j in range(6)]);r=minimize(cost,x0,method='Nelder-Mead',options=dict(initial_simplex=sx,maxfev=90));res.append((r.fun,r.x))
    b=min(res,key=lambda z:z[0])
    for st in(.08,.04):
        x0=b[1];sx=np.vstack([x0]+[x0+np.eye(6)[j]*[st,st,st,.4,.4,.2][j] for j in range(6)]);r=minimize(cost,x0,method='Nelder-Mead',options=dict(initial_simplex=sx,maxfev=180));b=(r.fun,r.x)
    x0=np.r_[b[1],1];sx=np.vstack([x0]+[x0+np.eye(7)[j]*[.05,.05,.05,.3,.3,.2,.04][j] for j in range(7)]);r2=minimize(cost,x0,method='Nelder-Mead',options=dict(initial_simplex=sx,maxfev=260))
    p=b[1];X=place(V,p[:3],p[3:5]);X[:,2]+=abs(p[5]);q=mask(X)
    def dr(img,g,col): c_,_=cv2.findContours((g>128).astype(np.uint8),cv2.RETR_TREE,cv2.CHAIN_APPROX_NONE);cv2.drawContours(img,c_,-1,col,1)
    v1=a.copy();dr(v1,gm,(0,220,0));dr(v1,q,(0,0,255))
    # shaded model beside it
    sh=a.copy();zc=(cv2.Rodrigues(C[2])[0]@X.T+C[3]).T;pp=(cv2.projectPoints(X,C[2],C[3],C[1],None)[0][:,0]-o)*sc;N=np.cross(zc[F[:,1]]-zc[F[:,0]],zc[F[:,2]]-zc[F[:,0]]);N/=np.linalg.norm(N,axis=1)[:,None]+1e-12
    od=np.argsort(-zc[F].mean(1)[:,2])
    for t in od:
        if N[t,2]<0: cv2.fillConvexPoly(sh,np.round(pp[F[t]]*16).astype(np.int32),[float(60+185*max(0,N[t]@np.array([-.45,-.5,-.74])))]*3,cv2.LINE_8,4)
    S=420;f_=min(S/W,S/Hh);z=lambda u:cv2.copyMakeBorder(cv2.resize(u,(int(W*f_),int(Hh*f_)),interpolation=cv2.INTER_AREA),0,S-int(Hh*f_),0,S-int(W*f_),cv2.BORDER_CONSTANT,value=(255,255,255))
    v=np.hstack([z(a),z(v1),z(sh)]);cv2.putText(v,f'{i} {n[6:]} match {1-b[0]:.3f} size x{r2.x[6]:.3f} ({1-r2.fun:.3f})',(6,412),0,.6,(200,0,200),2)
    cv2.imwrite(f'pv{i}.png',v);np.save(f'pose2_{i}.npy',p);print(i,n,ph,round(1-b[0],3),'size',round(r2.x[6],3),round(1-r2.fun,3),flush=True)
if __name__=='__main__': run(int(sys.argv[1]))
