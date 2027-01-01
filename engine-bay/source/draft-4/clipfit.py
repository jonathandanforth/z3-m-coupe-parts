import json,sys,trimesh,manifold3d as M,glob,os,tempfile
from clipset import *
from multiprocessing import Pool
DD='/home/user/w/d3/stl/'
BB={}
def boxes():
    f='/tmp/boxes.json'
    if not os.path.exists(f):json.dump({os.path.basename(x)[:-4]:trimesh.load(x).bounds.tolist() for x in glob.glob(DD+'*.stl')},open(f,'w'))
    return json.load(open(f))
def man(m):return M.Manifold(M.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4')))
def tm(w):
    v,f=w.val().tessellate(.08,.3);m=trimesh.Trimesh([p.toTuple() for p in v],f);m.merge_vertices(digits_vertex=5);return m
def ov(m,skip=(),cache={}):
    b=m.bounds;o={}
    try:a=man(m)
    except Exception:return {'BAD':9999}
    if a.status()!=M.Error.NoError:return {'BAD':99}
    for n,(l,h) in BB.items():
        if n in skip or (np.array(l)>b[1]).any() or (np.array(h)<b[0]).any():continue
        if n not in cache:
            t=trimesh.load(DD+n+'.stl');cache[n]=man(t)
        v=(a^cache[n]).volume()
        if v>1:o[n]=round(v)
    return o
def go(k):
    best=None
    for i in range(len(P[f'{k:02d}']['at'])):
        for fl,li in((0,0.),(1,0.),(0,.8),(1,.8)):
            try:w,cs,D=one(k,i,fl,pin=False,lift=li)
            except Exception as e:print(k,i,fl,'ERR',str(e)[:90]);continue
            if D>75 or cs<.55:continue
            m=tm(w);o=ov(m);s=sum(o.values())+40*(1-cs)+i*1.5+max(0,D-25)*2+li*5
            if best is None or s<best[0]:best=(s,k,i,fl,li,round(D,1),round(cs,2),o)
            if best[0]<12 and i>1:return best
    return best
if __name__=='__main__':
    BB.update(boxes());ks=[int(a) for a in sys.argv[1:]] or sorted(F)
    f='clipfit.json';R=json.load(open(f)) if os.path.exists(f) else {}
    with Pool(4) as p:
        for b in p.imap_unordered(go,ks):
            print(b,flush=True)
            if b:R[f'{b[1]:02d}']=[b[2],b[3],b[4]];json.dump(R,open(f,'w'))
