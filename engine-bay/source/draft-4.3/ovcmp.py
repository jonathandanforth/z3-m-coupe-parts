import trimesh,glob,os,numpy as np,manifold3d as M,sys,itertools,json
from multiprocessing import Pool
K=json.load(open('kind43.json'))
def load(D):
    k={};b={}
    for f in glob.glob(D+'stl/*.stl'):
        n=os.path.basename(f)[:-4];m=trimesh.load(f);q=M.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4'));q.merge();k[n]=M.Manifold(q);b[n]=m.bounds
        if D.endswith('d4/') and (not m.is_watertight or m.volume<=0 or k[n].status()!=M.Error.NoError):print('BAD',n,m.is_watertight,m.volume,k[n].status())
    return k,b
def run(D):
    k,b=load(D);o={}
    for x,y in itertools.combinations(sorted(k),2):
        if K.get(x,'B')==K.get(y,'B') and K.get(x) in('B','E'):continue
        if x.split('-')[0] in('growl','stock') and y.split('-')[0] in('growl','stock'):continue
        if (b[x][0]<b[y][1]).all() and (b[y][0]<b[x][1]).all():
            v=(k[x]^k[y]).volume()/1e3
            if v>.02:o[x+' | '+y]=v
    return o
if __name__=='__main__':
    with Pool(2) as p:a,b=p.map(run,['/home/user/w/d3/','/home/user/w/d4/'])
    r=sorted(((v-a.get(n,0),v,a.get(n,0),n) for n,v in b.items() if v-a.get(n,0)>.15),reverse=True);print(len(r))
    for d,v,o,n in r:print(f'{v:7.2f} was {o:6.2f}  {n}')
