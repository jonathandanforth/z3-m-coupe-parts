"""points on the lid seen from above (0951) read at a height z in model units, kit axes of kit.py"""
import numpy as np; from kitread import *
def rz(v,px,z):
    lo=np.array([0,*rd(v,px,0.)]); hi=np.array([-60,*rd(v,px,-60.)]); lo=lo.astype(float); t=(z*.96-lo[2])/(hi[2]-lo[2]); p=lo+t*(hi-lo); return (p[:2]/.96).round(1).tolist()
if __name__=='__main__':
    Q=dict(rimend_in=(210,1190),rimend_out=(110,1250),rimrear=(1290,100),rimrear2=(1255,130),slabFL=(90,930),slabFL2=(120,880),far1=(240,740),far2=(480,510),far3=(620,400),far4=(960,150),lug0=(1080,100),lug1=(1250,95),slabR=(1360,250),slabnear=(900,800),slabnearfront=(430,1170),rimin=(930,800),rimout=(1190,790),gL=(880,320),gR=(1222,290),gT=(1100,198),gB=(1020,427),stR=(1068,565),stRr=(655,418),stFront=(210,1165),stL=(115,1000))
    for z in (36.6,37.9):
        print(z,{k:rz(51,(x/1.9+600,y/1.9+430),z) for k,(x,y) in Q.items()})
    print('low step',{k:rz(51,(x/1.9+600,y/1.9+430),28) for k,(x,y) in dict(a=(50,1060),b=(45,1130),c=(170,1130),d=(270,690),e=(560,455)).items()})
