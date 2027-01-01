import re,sys
src=open('ba.py').read().split("import os\nif os.path")[0]; exec(src)
from PIL import Image,ImageDraw,ImageOps
q=np.load('ba_seed.npy'); cam=q[:7*nv].reshape(nv,7); W=[]
F={'22':('22',0),'27':('27',1),'33':('33',1),'23':('23',0)}
import warnings
for v,(f,m) in F.items():
    i=V.index(v); p=cam[i]
    if v in edge:   # refit on bottom and side only
        T=np.array(edge[v][:11],float); T=res(T,300); K=cKDTree(T); lo=E3[(E3[:,2]<np.interp(E3[:,0],[286,700,720],[512,545,620]))|(E3[:,0]>690)]
        def e(p): a=proj(p,lo); return np.r_[K.query(a)[0]/4,cKDTree(a).query(T[::10])[0]/4,(proj(p,tip)[0]-T[0])/3,(p[0]-1.2)*60]
        r=least_squares(e,p,loss='soft_l1',x_scale=[.2,.1,.1,.1,50,50,100],max_nfev=200); p=r.x; print(v,'edge-only f',p[0].round(2),'cost',r.cost,'rms',np.sqrt((K.query(proj(p,lo))[0]**2).mean()).round(1))
    im=Image.open(f'work/ref/eb/{f}.jpg').convert('RGB'); im=ImageOps.mirror(im) if m else im; d=ImageDraw.Draw(im)
    d.line([tuple(a) for a in proj(cam[i],E3)],fill='red',width=3); d.line([tuple(a) for a in proj(p,E3)],fill='cyan',width=3); W.append(im.resize((900,677)))
o=Image.new('RGB',(1800,1354)); [o.paste(w,(k%2*900,k//2*677)) for k,w in enumerate(W)]; o.save('work/ref/ov.jpg')
