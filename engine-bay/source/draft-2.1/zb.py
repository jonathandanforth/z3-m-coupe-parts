"""zb.py KEY opt out x0 y0 x1 y1 [only,only..]: enlarged photo beside model in full photo pixels"""
import sys;from sbs import *
def zb(k,opt,out,x0,y0,x1,y1,only=None,W=950):
    a=photo(k)[y0:y1,x0:x1];b=model(k,parts(opt,only))[y0:y1,x0:x1];s=min(W/(x1-x0),1500/(y1-y0));sz=(int((x1-x0)*s),int((y1-y0)*s))
    im=Image.fromarray(np.hstack([np.array(Image.fromarray(np.ascontiguousarray(q)).resize(sz,3)) for q in(a,b)]));im.save(out,quality=88)
if __name__=='__main__':
    v=sys.argv;zb(v[1],v[2],v[3],*map(int,v[4:8]),only=v[8].split(',') if len(v)>8 else None)
