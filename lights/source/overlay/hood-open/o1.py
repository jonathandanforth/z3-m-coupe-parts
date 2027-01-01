import sys; sys.path[:0]=['work/oh','work/ov','work/w']
from c import *; import ov
D=sys.argv[2] if len(sys.argv)>2 else 'work/w/hand/car/'
C={'cover_':(255,0,255),'clip':(0,255,0),'housing':(0,255,255)}
def go(n,x,y,w,h,k,side,out):
    p,i=crop(n,x,y,w,h,k); W,H=i.size; G=[];cl=[(255,255,0)]
    import glob,os
    for f in sorted(glob.glob(D+f'headlight_*_{side}.stl')):
        b=os.path.basename(f)[10:-4]
        if not b.startswith(('cover','clip','housing')): continue
        v,t=ov.mesh(f)[:2]; G.append((b,v,t)); cl.append((255,0,255) if 'cover' in b else (0,255,0) if 'clip' in b else (0,255,255))
    ID,Z,N=ov.render(p,G,W,H); e=ov.edges(ID,Z,N) if 0 else ov.edges(ID); A=np.asarray(i).copy(); lo=np.maximum(ID,np.maximum(np.roll(ID,1,0),np.roll(ID,1,1))); e&=lo<=len(G); A[e]=np.array(cl,np.uint8)[np.clip(lo[e],0,len(G))]
    Image.fromarray(A).save(out,quality=92); i.save(out.replace('.jpg','_p.jpg'),quality=92)
if __name__=='__main__':
    go('0718',80,1080,560,280,3.5,'right','work/oh/o_18R.jpg'); go('0713',1440,980,560,300,3.5,'left','work/oh/o_13L.jpg'); go('0698',560,1000,900,365,2.2,'right','work/oh/o_98R.jpg')
