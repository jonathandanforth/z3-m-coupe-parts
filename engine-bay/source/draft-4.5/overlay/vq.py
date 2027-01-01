"""vq.py cam photo out box s [gain] [col]: photo, photo with the model's edges, model. box in photo pixels"""
import sys;sys.path.insert(0,'work')
from ovpic import *
def allm(re=False):
    f='work/M45.vtp';D='project/w/d3/light/';t=max(os.path.getmtime(D+q) for q in os.listdir(D))
    if re or not os.path.exists(f) or os.path.getmtime(f)<max(t,os.path.getmtime('work/ex45/parts.csv')):
        import rcam;rcam.D=D;M=meshes(rcam.table());M.save(f)
    return pv.read(f)
def panels(cam_,photo,box,s,gain=1.,M=None,mg=1.,col=(255,120,0)):
    v=np.load(cam_) if isinstance(cam_,str) else cam_;ph=Image.open(photo).convert('RGB');W,H=ph.size;v=np.r_[v[:8],W/2,H/2] if len(v)==8 else v;M=M or allm();I,E,Z=both(M,v,W,H,box,s,gain=mg)
    p=ph.crop(box).resize(E.shape[::-1],3).point(lambda q:min(255,int(q*gain)));return p,Image.fromarray(over(p,E,col)),Image.fromarray(I),Z
def lay(L,out):
    w,h=L[0].size
    if w>1.6*h or len(L)*w>2600:o=Image.new('RGB',(w,len(L)*h+6*len(L)-6));[o.paste(x,(0,i*(h+6))) for i,x in enumerate(L)]
    else:o=Image.new('RGB',(len(L)*w+6*len(L)-6,h));[o.paste(x,(i*(w+6),0)) for i,x in enumerate(L)]
    o.save(out);print(o.size)
if __name__=='__main__':
    a=sys.argv;box=tuple(map(int,a[4].split(',')));L=panels(a[1],a[2],box,float(a[5]),float(a[6]) if len(a)>6 else 1.)[:3];lay([L[i] for i in map(int,(a[7] if len(a)>7 else '0,1,2').split(','))],a[3])
