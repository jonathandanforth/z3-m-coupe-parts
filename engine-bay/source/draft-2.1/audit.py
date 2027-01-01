import preg,run,trimesh,cadquery as cq,os
from multiprocessing import Pool
def f(n):
    v=cq.importers.importStep(f'out/{n}.step').val();m=trimesh.load(f'out/{n}.stl');s=v.Solids();b=v.BoundingBox()
    e=max(abs(m.bounds[0]-[b.xmin,b.ymin,b.zmin]).max(),abs(m.bounds[1]-[b.xmax,b.ymax,b.zmax]).max())
    r=[len(s)==1,s[0].isValid(),v.Volume()>0,m.is_watertight,m.volume>0,len(m.faces)<20000,abs(m.volume/v.Volume()-1)<.03,e<1.5]
    return n,r,len(m.faces),e
if __name__=='__main__':
    bad=0
    with Pool(3) as p:
        for n,r,k,e in p.imap_unordered(f,list(preg.R)):
            if not all(r):bad+=1;print(n,r,k,round(e,2))
    print(len(preg.R),'parts,',bad,'with a failed check')
