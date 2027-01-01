import sys;sys.path.insert(0,'work')
from tri2 import ray
import numpy as np
U=np.load('work/camun.npy');Lc=np.load('work/camlf.npy')
def u(X,Y,z):
    d=ray(U,(440+X/3,80+Y/3),1466,1100);t=(z-U[6])/d[2];return (U[4:7]+t*d)[:2].round(0).tolist()
def l(X,Y,z):
    d=ray(Lc,(400+X/2,250+Y/2),1466,1100);t=(z-Lc[6])/d[2];return (Lc[4:7]+t*d)[:2].round(0).tolist()
for n,p in dict(fr_l=(1130,1072),fr_r=(1600,1075),right_mid=(1615,1200),right_rear=(1600,1240),step_l=(1000,1165),step_l2=(1000,1260),rear_l=(1010,1395),rear_m=(1200,1425),rear_r=(1395,1420),drain=(1415,1290),boss=(975,1180),shallow_fl=(890,915),shallow_fr=(1500,915),top_r=(1615,985),flange_a=(790,960),flange_b=(845,1290),pocket=(815,1275),crease1=(885,1110),bell_l=(740,1330),bell_mid=(985,1400),fin_a=(1330,1150),fin_b=(1360,1150)).items():print('%-11s'%n,'z184',u(*p,184),'z200',u(*p,200),'z240',u(*p,240),'z300',u(*p,300))
print()
for n,p in dict(left_front=(890,598),left_low=(890,655),step=(1100,640),fins_front_l=(1000,515),fins_front_r=(1390,495),rear_l=(1010,765),rear_r=(1310,742),drain=(1390,668),corner_r=(1690,440),corner_r2=(1705,480),right_low=(1590,620),shallow_l=(720,350),shallow_r=(1350,345),crease=(845,360),crease2=(870,470)).items():print('%-12s'%n,'z184',l(*p,184),'z200',l(*p,200),'z240',l(*p,240),'z300',l(*p,300))
