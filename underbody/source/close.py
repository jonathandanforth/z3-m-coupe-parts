exec(open('tail.py').read().split("V=[")[0])
from PIL import ImageEnhance
V=[((0,3650,-650),(0,2820,220),40),((330,3750,60),(317,3080,240),26),((0,2950,-500),(0,2560,180),36)]
O=Image.new('RGB',(2000,1950))
for i,(e,t,f) in enumerate(V):
    O.paste(persp(M,e,t,S=(1000,650),f=f),(0,650*i));q=persp(scan,e,t,S=(1000,650),f=f,head=True);q=Image.fromarray(np.clip(255*(np.asarray(q)/255.)**.5,0,255).astype('u1'));O.paste(q,(1000,650*i))
O.save('close.jpg',quality=88)
