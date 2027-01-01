"""Engine bay page, 4.6.3: rewrites only the parts and groups that changed, in the page's own folder (argument)."""
import sys,os,json,base64,re,numpy as np,trimesh,io
sys.path[:0]=['project/w/s3','work/t2','work'];import big as big_,notes463 as N
from multiprocessing import Pool
P=sys.argv[1] if len(sys.argv)>1 else 'project/w/0224a615/project/';D='project/w/d3/light/';R=json.load(open('work/R463.json'));g=json.load(open('work/groups46.json'));g={k:(v.split() if isinstance(v,str) else list(v)) for k,v in g.items()}
g['bolts-front']=[n for n in g['bolts-front'] if n!='exhaust-manifold-nuts'];g['bolts-hidden']=[n for n in g['bolts-hidden'] if n!='exhaust-flange-bolts'];g['copper-front']=g['copper-front']+['exhaust-manifold-nuts','exhaust-manifold-plug-rings']
for k in g:g[k]=[n for n in g[k] if n not in N.DROP]
g['valve-cover-fasteners']+=['valve-cover-washers','coil-plate-studs','coil-ground-screw'];g['copper-front']+=['cylinder-head-rear-plug-ring']
g['bolts-hidden']+=['timing-chain-tensioner','cylinder-head-front-plug','cylinder-head-side-plug','cylinder-head-rear-plug','cylinder-head-core-plug','oxygen-cable-shield-bolt']
g['valve-cover-rubber']=['valve-cover-bolt-seals','valve-cover-gasket','valve-cover-plug-gaskets','coil-plate-mounts','coil-ground-strap']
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
        if n in inv or os.path.exists(P+f+'.part.txt') or n=='oxygen-cable-shield':J[f]=g[u] if u in g else [n]
        else:print('hidden, not on the page:',n)
    print(len(J),'meshes')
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
        if len(ids)==1 and u!='oxygen_cable_shield' and ids[0].replace('-','_')==u:text(u,title=None,note=q(ids[0]))
        else:
            f=P+u+'.part.txt'
            if os.path.exists(f):s=open(f).read();s=re.sub(r'\d+ separate parts in the files','%d separate parts in the files'%len(ids),s);open(f,'w').write(s)
    text('oxygen_cable_shield',title=R['oxygen-cable-shield']['title']+' (approximate)',color=R['oxygen-cable-shield']['color'],mat='"Steel"',note=q('oxygen-cable-shield'),new='exhaust_fittings')
    text('valve_cover_rubber',title='Rubber gaskets and mounts of the valve cover, ground strap',color='#2b2c2e',mat=re.search(r'(?m)^  material (.*)$',open(P+'heater_hoses.part.txt').read())[1],note='Shape from: the groove of the modeled cover and three photos of an S52 with its stock cover (link only). One gasket in the rim, six rings at the spark plug wells, eleven rings under the bolts, two mounts of the coil plate, one ground strap. The way of the gasket and all cross-sections are estimated. 5 separate parts in the files.',new='exhaust_fittings')
    text('valve_cover_fasteners',title='Bolts and washers of the valve cover, nuts and studs of the coil plate',note='Shape from: three photos of an S52 with its stock cover, one matched camera each (link only). Eleven bolts with dished washers; the screw of the ground strap. 5 separate parts in the files.')
    text('bolts_hidden',title='Bolts of the hidden engine parts, chain tensioner, caps and plugs of the cylinder head (approximate)')
    text('cast_brackets',title='Belt tensioner, pump bracket, engine mount arms, heater outlet (approximate)')
    text('coil_plate_set',note=q('coil-plate')+' 2 separate parts in the files.')
    s=open(P+'cowl_all.part.txt').read();s=re.sub(r'(?m)^  // .*$',lambda _:'  // '+q('cowl-cover')+' %d separate parts in the files.'%len(g['cowl-all']),s,count=1);open(P+'cowl_all.part.txt','w').write(s)
    s=open(P+'main.asm.txt').read();a='  use timing_cover = part("timing_cover.part")\n';b='  joint timing_cover_place = fixed(car, timing_cover.car, same_way: true)\n'
    if a in s:
        s=s.replace(a,a.replace('timing_cover','valve_cover_rubber')+a.replace('timing_cover','oxygen_cable_shield')).replace(b,b.replace('timing_cover','valve_cover_rubber')+b.replace('timing_cover','oxygen_cable_shield'));open(P+'main.asm.txt','w').write(s)
    for e in('.part.txt','.stl.txt'):
        if os.path.exists(P+'timing_cover'+e):os.remove(P+'timing_cover'+e)
    assert 'timing_cover' not in s;json.dump(g,open('work/groups463.json','w'));json.dump({"title":"Cylinder head, valve cover, cowl redrawn","reason":""},open(P+'change.json','w'));print(len(os.listdir(P)),'files',[f for f in os.listdir(P) if os.path.getsize(P+f)>4.08e6])
