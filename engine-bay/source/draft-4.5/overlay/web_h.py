from ray import *
def Z(y,zs):return zs-.0396*(y-75)
def p(x,y,zs):return camr.proj(CR,back(np.array([[x,y,Z(y,zs)]])))[0]
for nm,x,yr,yf,cr in(('r3',80,114,62,764),('r2',80,24,-25,754),('r4',100,198,154,763)):
    for h in(0,-5,-10,-15,-20,-25):print(nm,'web',h,'rear join',p(x,yr,cr+h).round(1),'front join',p(x,yf,cr+h).round(1))
print('crest r3',p(80,89,764).round(1))
