import numpy as np,trimesh,json,sys
from PIL import Image,ImageDraw
sys.path.insert(0,'project/s');from view import splat
S={n:np.load(f'project/w/scan/{n}g.npz') for n in 'RW'};S={n:(d['P'].astype(float),d['C']) for n,d in S.items()}
meta=json.load(open('project/ub/out/meta.json'));L={}
for n,q in meta.items():
    m=trimesh.load(f'project/ub/out/{n}.stl')
    if m.bounds[1,1]<2300: continue
    L[n]=[m]
    if 'mirr' in q['side']: r=m.copy();r.vertices[:,0]*=-1;L[n].append(r)
L['bumper']=[trimesh.load('m-coupe-master/body-update-2026-12-27/rear_bumper.stl')]
def sec(ax,v,lo,hi,sc,th=8,flip=False):
    u=[1,0,0][ax];o=[u,2] if ax<2 else [0,1];W,H=int((hi[0]-lo[0])*sc),int((hi[1]-lo[1])*sc);I=Image.new('RGB',(W,H));d=ImageDraw.Draw(I)
    X=lambda a:(((hi[0]-a) if flip else (a-lo[0]))*sc);Y=lambda b:H-(b-lo[1])*sc
    for g in range(int(lo[0]//100*100),int(hi[0])+1,100): d.line([(X(g),0),(X(g),H)],fill=(45,45,45));d.text((X(g)+2,H-12),str(g),fill=(130,130,130))
    for g in range(int(lo[1]//50*50),int(hi[1])+1,50): d.line([(0,Y(g)),(W,Y(g))],fill=(45,45,45));d.text((2,Y(g)-11),str(g),fill=(130,130,130))
    for n,ms in L.items():
        for m in ms:
            nn=[0,0,0];nn[ax]=1;oo=[0,0,0];oo[ax]=v
            for a in trimesh.intersections.mesh_plane(m,nn,oo): d.line([(X(a[0][o[0]]),Y(a[0][o[1]])),(X(a[1][o[0]]),Y(a[1][o[1]]))],fill=(230,190,40) if n=='bumper' else (90,130,255),width=2)
    A=np.asarray(I).copy()
    for n,c in(('R',(255,80,80)),('W',(80,255,120))):
        P=S[n][0];k=np.abs(P[:,ax]-v)<th;p=P[k];x=X(p[:,o[0]]).astype(int);y=Y(p[:,o[1]]).astype(int);q=(x>=0)&(x<W)&(y>=0)&(y<H);A[y[q],x[q]]=c
    I=Image.fromarray(A);ImageDraw.Draw(I).text((60,4),f'{"XYZ"[ax]}={v}',fill='white');return I
def sheet(f,T,cols):
    w=max(t.size[0] for t in T);h=max(t.size[1] for t in T);O=Image.new('RGB',(w*cols,h*((len(T)+cols-1)//cols)))
    for i,t in enumerate(T):O.paste(t,(i%cols*w,i//cols*h))
    O.save(f)
if __name__=='__main__':
    sheet('y.jpg',[sec(1,v,(-760,60),(760,640),.62,flip=True) for v in(2620,2700,2800,2900,2960,3020,3060,3110,3160,3200)],2)
    sheet('x.jpg',[sec(0,v,(2350,60),(3280,640),1) for v in(0,-60,80,-190,190,-280,280,-355,355,-420,420,-560)],2)
