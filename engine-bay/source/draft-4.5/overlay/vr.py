"""vr.py cam.npy src.png out box s [covers] : photo beside model; extra: ov=1 blend"""
import sys;sys.path.insert(0,'project/w/s2');sys.path.insert(0,'work')
import rcam;from rcam import *
def go(camf,src,out,box,s,covers=1,skip=(),ov=0,only=None,d='work/n45/fine',mir=0):
    p=np.load(camf);W,H=Image.open(src).size;v=np.r_[p[:8],W/2,H/2] if len(p)==8 else p;over={f[:-4]:d+'/'+f for f in os.listdir(d) if f.endswith('.stl')}
    T=table(covers=covers,over=over,skip=skip);T=[q for q in T if q[2] in only] if only else T;I=shot(T,v,box,s);ph=Image.open(src).convert('RGB').crop(box).resize((I.shape[1],I.shape[0]),3)
    if ov:
        from PIL import ImageFilter
        e=np.asarray(Image.fromarray(I).convert('L').filter(ImageFilter.FIND_EDGES)).astype(float);a=np.clip(e/60,0,1)[...,None];q=np.asarray(ph)*(1-a)+np.array((255,30,30))*a;Image.fromarray(q.astype(np.uint8)).save(out);return
    o=Image.new('RGB',(I.shape[1]*2+6,I.shape[0]));o.paste(ph,(0,0));o.paste(Image.fromarray(I),(I.shape[1]+6,0));o.save(out)
if __name__=='__main__':
    a=dict(q.split('=') for q in sys.argv[6:]);go(sys.argv[1],sys.argv[2],sys.argv[3],tuple(map(int,sys.argv[4].split(','))),float(sys.argv[5]),covers=int(a.get('covers',1)),ov=int(a.get('ov',0)),skip=tuple(a.get('skip','').split('+')),only=set(a['only'].split('+')) if 'only' in a else None)
