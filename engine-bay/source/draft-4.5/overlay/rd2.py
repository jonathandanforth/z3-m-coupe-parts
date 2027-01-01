from rd import *
K=lambda x,y:(900+x*1.224/1.8,360+y*1.224/1.8)     # dd2.png as shown (2000 wide)
if __name__=='__main__':
    for Y in(-215,-225,-234,-245,-255):print(Y,'belt rear edge near crank',aty(K(720,330),Y).tolist(),'near pump',aty(K(420,372),Y).tolist(),'bottom of pump pulley rear rim',aty(K(330,386),Y).tolist())
    for Y in(-234,-245,-255,-265,-275):print(Y,'belt front edge near crank',aty(K(760,362),Y).tolist(),'near pump',aty(K(450,425),Y).tolist(),aty(K(340,440),Y).tolist(),aty(K(230,390),Y).tolist())
    print('comp pulley rear rim')
    for Y in(-200,-215,-230,-253):print(Y,[aty(K(*p),Y).tolist() for p in((1640,310),(1740,316),(1830,285),(1862,220))],[aty(K(*p),Y).tolist() for p in((1590,370),(1720,402),(1850,360))])
