"""nr.py out box s [mesh parts from n45x dir] fast: photo R, overlay, model (page meshes, 4.5)"""
import sys;sys.path.insert(0,'work')
from ovpic import *
OV=over
def load(over=None,skip=(),covers=1):
    import rcam;rcam.D='project/w/d3/light/'
    if not over and not skip and os.path.exists('work/M45.vtp'):return pv.read('work/M45.vtp')
    return meshes(rcam.table(over=over,skip=skip,covers=covers))
if __name__=='__main__':
    box=tuple(map(int,sys.argv[2].split(',')));s=float(sys.argv[3]);d=sys.argv[4] if len(sys.argv)>4 else None;sk=sys.argv[5].split(',') if len(sys.argv)>5 else ()
    over={f[:-4]:d+'/'+f for f in os.listdir(d) if f.endswith('.stl')} if d else None
    M=load(over,sk);v=np.load('project/w/s2/camr2p.npy');I,E,Z=both(M,v,942,935,box,s);ph=Image.open('work/web/ru.png').convert('RGB').crop(box).resize(E.shape[::-1],3);w,h=ph.size
    L=[ph,Image.fromarray(OV(ph,E)),Image.fromarray(I)]
    if w>1.6*h:o=Image.new('RGB',(w,3*h+12));[o.paste(x,(0,i*(h+6))) for i,x in enumerate(L)]
    else:o=Image.new('RGB',(3*w+12,h));[o.paste(x,(i*(w+6),0)) for i,x in enumerate(L)]
    o.save(sys.argv[1])
