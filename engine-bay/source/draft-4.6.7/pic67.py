import sys;sys.path.insert(0,'.');from view67 import *
D='project/w/d3/light/';N='work/n467/light/';I='interior/'
def g(n,new):
    p=(N if new and os.path.exists(N+n+'.stl') else D)+n+'.stl';return trimesh.load(p)
def c(n,mv=(-10.8,0,35)):
    p=I+'draft13/stl/'+n+'.stl';p=p if os.path.exists(p) else I+'stl/'+n+'.stl';m=trimesh.load(p);m.apply_translation(mv);return m
CL=['cable-holder-08','cable-holder-09','cable-holder-18','cable-holder-28','cable-holder-23','plug-holder-02','plug-holder-16']+['plug-holder-%02d'%i for i in(5,6,7,8,9,11,12,13,14)]
row=[]
for new in(False,True):
    fw=(g('firewall',new),'#e8b92c');cl=[(g(n,new),'#3a3d42') for n in CL];col=[(c('steering_column_floor_bearing'),'#8f949b'),(c('steering_spindle'),'#c7ccd2'),(c('steering_column_tube'),'#5b6068'),(c('throttle_cable_bush',(0,0,35)),'#202226')]
    a=shot([fw]+cl+col,(0,-1500,900),(0,600,620),2000,'work/_s.png',1400,540);b=shot([fw]+col,(120,-20,800),(300,600,565),1300,'work/_s.png',700,540);d=shot([fw]+col,(60,1060,300),(300,600,555),1000,'work/_s.png',700,540)
    e=shot([fw]+cl,(-560,150,850),(-530,590,720),900,'work/_s.png',700,540);f=shot([fw,(g('control-loom',new),'#2c2f34'),(g('heater-valve-plug',new),'#33557a'),(g('cowl-seal',new),'#45484e')]+cl,(100,-100,1000),(130,480,720),1500,'work/_s.png',700,540);row+=[np.hstack([a,b]),np.hstack([d,e,f])]
cv2.imwrite('work/p67a.png',np.vstack([row[0],row[2]]));cv2.imwrite('work/p67b.png',np.vstack([row[1],row[3]]))
