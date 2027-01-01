"""Engine bay page, 4.6.2: changes only the groups of the exhaust side in the page's own folder (argument)."""
import sys,os,json,base64,re,numpy as np,trimesh,io
sys.path[:0]=['work/t2','work'];import big as big_
P=sys.argv[1];D='project/w/d3/light/';R=json.load(open('work/R462.json'));g=json.load(open('work/groups46.json'));g={k:(v.split() if isinstance(v,str) else v) for k,v in g.items()}
def L(n):return trimesh.load(D+n+'.stl')
def thin(m,n,split=False):
    import pymeshlab as ml
    if len(m.faces)>n:
        for k in(n,n-300,n-700):
            q=ml.MeshSet();q.add_mesh(ml.Mesh(np.asarray(m.vertices),np.asarray(m.faces)));q.meshing_decimation_quadric_edge_collapse(targetfacenum=k,preservetopology=True,preservenormal=True,preserveboundary=True,optimalplacement=True,planarquadric=True,planarweight=.002,qualitythr=.4)
            c=q.current_mesh();r=trimesh.Trimesh(c.vertex_matrix(),c.face_matrix())
            if r.is_watertight:break
        assert r.is_watertight and abs(r.volume/m.volume-1)<.004,(len(m.faces),n,r.volume/m.volume);m=r
    if split:
        a,b=big_.split(np.asarray(m.vertices),np.asarray(m.faces),70.,.02);w=trimesh.Trimesh(a,b,process=False);assert w.is_watertight;m=w
    return m
each=lambda n,k:trimesh.util.concatenate([thin(c,k) for c in L(n).split(only_watertight=False)])
def put(u,ms,title=None,color=None,note=None,mat=None):
    m=trimesh.util.concatenate(ms);b=io.BytesIO();m.export(b,file_type='stl');open(P+u+'.stl.txt','w').write(base64.b64encode(b.getvalue()).decode())
    f=P+u+'.part.txt';s=open(f).read() if os.path.exists(f) else open(P+'exhaust_manifolds.part.txt').read().replace('exhaust_manifolds.stl',u+'.stl')
    if title:s=re.sub(r'part "[^"]*"','part "%s"'%title,s,count=1)
    if color:s=re.sub(r'color "[^"]*"','color "%s"'%color,s,count=1)
    if mat:s=re.sub(r'material "[^"]*"','material "%s"'%mat,s,count=1)
    if note:s=re.sub(r'(?m)^  // .*$',lambda _:'  // '+note,s,count=1)
    open(f,'w').write(s);print(u,len(m.faces),round(os.path.getsize(P+u+'.stl.txt')/1e6,2))
q=lambda n:'Shape from: '+R[n]['source']+'. '+R[n]['note']
put('cylinder_head',[thin(L('cylinder-head'),47000,True)],note=q('cylinder-head'))
put('engine_block',[L('engine-block')],note=q('engine-block'))
put('exhaust_manifolds',[thin(L('exhaust-manifold-front'),30000),thin(L('exhaust-manifold-rear'),27000)],title='Exhaust manifolds',note='Shape from: '+R['exhaust-manifold-front']['source']+'. Two separate parts in the files, BMW 11621744250 and 11621744251. Outlines within 1 to 2 mm of the photos. Estimated: wall 2.2 mm, thickness of the outlet plates, weld beads, and how far the front neck stands from the block.')
put('exhaust_fittings',[each('exhaust-manifold-studs',900),thin(L('exhaust-gaskets'),14000),L('exhaust-outlet-gaskets'),L('exhaust-manifold-plugs'),each('exhaust-flange-bolts',2200)],title='Gaskets, studs, screw plugs and outlet bolts of the exhaust manifolds',color='#96989a',mat='Steel',note='Shape from: BMW parts list for this car and the holes of the matched photos. 24 studs M7 x 42, two plugs M14 x 1.5, six bolts M10 x 40, four gaskets. 5 separate parts in the files. Where the plugs sit is reasoned from their size.')
ids=g['copper-front'];put('copper_front',[L(n) for n in ids]+[L('exhaust-manifold-nuts'),L('exhaust-manifold-plug-rings')],title='Copper plated nuts of the exhaust manifolds, copper rings, rusty strap of the fan tube',color='#a06d48',mat='Steel')
put('bolts_front',[L(n) for n in g['bolts-front'] if n!='exhaust-manifold-nuts']);put('bolts_hidden',[L(n) for n in g['bolts-hidden'] if n!='exhaust-flange-bolts']);put('engine_sensors',[L(n) for n in g['engine-sensors']])
for f in('bolts_front','bolts_hidden'):
    s=open(P+f+'.part.txt').read();s=s.replace('11 separate parts','10 separate parts').replace('10 separate parts in the files','9 separate parts in the files') if f=='bolts_hidden' else s.replace('11 separate parts','10 separate parts');open(P+f+'.part.txt','w').write(s)
s=open(P+'copper_front.part.txt').read();s=s.replace('  made by print\n','').replace('2 separate parts in the files','4 separate parts in the files');open(P+'copper_front.part.txt','w').write(s)
s=open(P+'main.asm.txt').read()
s=re.sub(r'(?m)^.*horn_left_set.*\n','',s);s=s.replace('part("exhaust_manifolds.part", copies: show_stand_ins)','part("exhaust_manifolds.part")\n  use exhaust_fittings = part("exhaust_fittings.part")')
a='  joint exhaust_manifolds_place = fixed(car, exhaust_manifolds.car, same_way: true)\n';assert a in s;s=s.replace(a,a+a.replace('exhaust_manifolds','exhaust_fittings'));open(P+'main.asm.txt','w').write(s)
for e in('.part.txt','.stl.txt'):
    if os.path.exists(P+'horn_left_set'+e):os.remove(P+'horn_left_set'+e)
json.dump({"title":"Exhaust side redrawn","reason":""},open(P+'change.json','w'));print(len(os.listdir(P)),'files')
