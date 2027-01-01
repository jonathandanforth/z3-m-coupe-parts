import sys; sys.path[:0]=['project/w/cad3/sheets']
import trimesh,numpy as np,os,glob,sdfkit as sk
D='project/w/d3/stl/';O='project/w/s6/out/'
new={os.path.basename(f)[:-4]:trimesh.load(f) for f in glob.glob(O+'*.stl')}
for n in('engine-mount','engine-mount-nuts'):
    if n in new: t=new[n].copy();t.vertices[:,0]*=-1;t.invert();new[n+'~R']=t
old={}
for f in glob.glob(D+'*.stl'):
    n=os.path.basename(f)[:-4]
    if n in new and n!='engine-block': continue
    old[n]=f
S='m-coupe-master/for-other-threads-2027-01-01/engine-bay/'
import json
def bb(f):
    t=trimesh.load(f,process=True);return t
bbs='work/bb464.json'
if os.path.exists(bbs): B=json.load(open(bbs))
else:
    B={n:trimesh.load(f).bounds.tolist() for n,f in old.items()};json.dump(B,open(bbs,'w'))
old['engine-block']=O+'engine-block.stl';new.pop('engine-block',None)
only=sys.argv[1:] or list(new)
ms={n:sk.man(new[n]) for n in new}
ext={} if len(sys.argv)>1 and sys.argv[1].startswith('washer') else {k:trimesh.load(S+k+'.stl') for k in('steering_shaft','steering_spindle','steering_rack') if os.path.exists(S+k+'.stl')}
if not ext: ext={k:trimesh.load(S+k+'.stl') for k in('f_hood_inner','f_hood_mat','f_washer_nozzle')}
for t in ext.values(): t.apply_translation([0,0,10])
hit={}
for a in only:
    ba=new[a].bounds
    for n,f in list(old.items())+[(k,None) for k in ext]+[(k,0) for k in new if k!=a and k>a]:
        b=np.array(B[n]) if f else (ext[n].bounds if f is None else new[n].bounds)
        if (ba[0]>b[1]).any() or (ba[1]<b[0]).any(): continue
        try:
            m2=sk.man(trimesh.load(f)) if f else (sk.man(ext[n]) if f is None else ms[n]);v=(ms[a]^m2)
            if v.volume()>1: q=v.bounding_box();print(f'{a:26s} {n:32s} {v.volume():9.0f} mm3  box',np.round(q,0).tolist())
        except Exception as e: print(a,n,'error',str(e)[:60])
