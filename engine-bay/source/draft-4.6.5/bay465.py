"""Engine bay page, 4.6.5: rewrites only the parts and groups that changed, in the page's own folder (argument)."""
import sys,os,json,base64,re,numpy as np,trimesh,io
sys.path[:0]=['project/w/s3','work/t2','work'];sys.path.insert(0,'project/w/s6');import big as big_,notes465 as N
from multiprocessing import Pool
P=sys.argv[1] if len(sys.argv)>1 else 'project/w/0224a615/project/';D='project/w/d3/light/';R=json.load(open('work/R465.json'));g=json.load(open('work/groups464.json'));g={k:(v.split() if isinstance(v,str) else list(v)) for k,v in g.items()}
for n in('engine-mount-arm-left','engine-mount-arm-right'):
    if n in g['cast-brackets']:g['cast-brackets'].remove(n);g['engine-mount-heat-shield-set'].insert(0,n)
CAP={'head-gasket':7000,'lower-timing-case-gasket':5000,'lower-timing-case':30000}
CAST={'valve-cover','cylinder-head','intake-manifold','lower-timing-case','cowl-cover','engine-block'}
def L(n):return trimesh.load(D+n+'.stl')
def thin(m,n):
    import pymeshlab as ml
    if len(m.faces)<=n:return m
    for k in(n,n*.97,n*.93,n*.88):
        q=ml.MeshSet();q.add_mesh(ml.Mesh(np.asarray(m.vertices),np.asarray(m.faces)));q.meshing_decimation_quadric_edge_collapse(targetfacenum=int(k),preservetopology=True,preservenormal=True,preserveboundary=True,optimalplacement=True,planarquadric=True,planarweight=.002,qualitythr=.4)
        c=q.current_mesh();r=trimesh.Trimesh(c.vertex_matrix(),c.face_matrix())
        if r.is_watertight and abs(r.volume/m.volume-1)<.006:return r
    return m
def one(a):
    n,cap=a;m=thin(L(n),cap)
    if n in CAST:
        x,y=big_.split(np.asarray(m.vertices),np.asarray(m.faces),70.,.02);w=trimesh.Trimesh(x,y,process=False);m=w if w.is_watertight else m
    return m
def group(a):
    u,ids=a;LIM=58000;c={n:CAP.get(n,len(L(n).faces)) for n in ids};M={n:one((n,c[n])) for n in ids}
    for it in range(8):
        t={n:len(M[n].faces) for n in ids};s=sum(t.values())
        if s<=LIM:break
        b=sorted(ids,key=lambda n:-t[n])[:max(1,len(ids)//3)];f=max(.45,(LIM-(s-sum(t[n] for n in b)))/sum(t[n] for n in b)*.97)
        for n in b:c[n]=int(c[n]*f);M[n]=one((n,c[n]))
    m=trimesh.util.concatenate([M[n] for n in ids]);b=io.BytesIO();m.export(b,file_type='stl');open(P+u+'.stl.txt','w').write(base64.b64encode(b.getvalue()).decode());return u,len(ids),len(m.faces),round(os.path.getsize(P+u+'.stl.txt')/1e6,2),{n:len(M[n].faces) for n in ids if c[n]<len(L(n).faces)}
if __name__=='__main__':
    inv={n:k for k,v in g.items() for n in v};J={}
    for n in N.CH:
        u=(inv.get(n) or n);f=u.replace('-','_')
        if n in inv or os.path.exists(P+f+'.part.txt'):J[f]=g[u] if u in g else [n]
        else:print('hidden, not on the page:',n)
    J['cast_brackets']=g['cast-brackets'];print(len(J),'meshes')
    with Pool(4) as p:
        for r in p.imap_unordered(group,sorted(J.items(),key=lambda a:-len(a[1]))):print(*r,flush=True)
    q=lambda n:('Approximate. ' if R[n]['level']=='approximate' else '')+'Shape from: '+R[n]['source']+'. '+R[n]['note']
    def text(u,title=None,color=None,note=None,mat=None,new=None):
        f=P+u+'.part.txt'
        s=open(f).read() if os.path.exists(f) else open(P+new+'.part.txt').read().replace(new+'.stl',u+'.stl')
        if title:s=re.sub(r'part "[^"]*"',lambda _:'part "%s"'%title,s,count=1)
        if color:s=re.sub(r'color "[^"]*"','color "%s"'%color,s,count=1)
        if mat:s=re.sub(r'(?m)^  material .*$',lambda _:'  material '+mat,s,count=1)
        if note:s=re.sub(r'(?m)^  // .*$',lambda _:'  // '+note,s,count=1)
        open(f,'w').write(s)
    for u,ids in J.items():
        if len(ids)==1 and ids[0].replace('-','_')==u:text(u,title=None,note=q(ids[0]))
        else:
            f=P+u+'.part.txt'
            if os.path.exists(f):s=open(f).read();s=re.sub(r'\d+ separate parts in the files','%d separate parts in the files'%len(ids),s);open(f,'w').write(s)
    Q='Shape from: %s. %s'
    text('cast_brackets',title='Belt tensioner, pump bracket, heater outlet (approximate)')
    text('engine_mount_heat_shield_set',title='Engine mount arms, heat shield over the right mount, bolt of the belt guide pulley',color='#a4a4a2',note='Shape from: left arm, three product photos of this part number, within 2 to 4 mm. Right arm, two photos of a used one and a BMW parts drawing, overall size good to about 10 mm; its place on the block is estimated. Heat shield after a BMW drawing, sizes estimated. 4 separate parts in the files.')
    text('engine_mounts',note='Approximate. '+Q%(R['engine-mount']['source'],R['engine-mount']['note'])+' 3 separate parts in the files.')
    json.dump(g,open('work/groups465.json','w'));json.dump({"title":"Engine mount arms redrawn","reason":""},open(P+'change.json','w'));print(len(os.listdir(P)),'files',[f for f in os.listdir(P) if os.path.getsize(P+f)>4.08e6])
