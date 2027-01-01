import json,csv,os,shutil,glob,trimesh
from slim import slim
from OCP.BRep import BRep_Builder
from OCP.TopoDS import TopoDS_Shape
from OCP.BRepTools import BRepTools
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
from OCP.Interface import Interface_Static
D='dashboard/'; O=json.load(open('gout/parts.json')); N=json.load(open('cb/parts.json'))
nm=lambda n:'dash_'+n; F=json.load(open('fin/parts.json'))
MA={'steel':'steel','rubber':'rubber'}
R=list(csv.reader(open(D+'parts.csv'))); H,R=R[0],R[1:]; ix={r[0]:i for i,r in enumerate(R)}
INT=set() and {'glove_box','glove_box_handle','glove_box_lock','dash_lower_end','dash_lower_end_button','dash_lower_end_outer','dash_lower_closing'}
for f in glob.glob('gout/cluster_plug_sockets.*')+glob.glob(D+'s*/*cluster_plug_sockets.*'): os.remove(f)
O.pop('cluster_plug_sockets',None); O.pop('dash_cluster_plug_sockets',None); R=[r for r in R if r[0]!='dash_cluster_plug_sockets']; ix={r[0]:i for i,r in enumerate(R)}
for n,m in N.items():
    if n in F:                                  # dash parts live in fin/
        shutil.copy(f'cb/{n}.0.stl',f'fin/{n}.0.stl'); q=trimesh.load(f'cb/{n}.0.stl'); q.export(f'{D}stl/{n}.stl')
        w=STEPControl_Writer(); Interface_Static.SetIVal_s('write.surfacecurve.mode',0); c=TopoDS_Shape(); assert BRepTools.Read_s(c,f'cb/{n}.0.brep',BRep_Builder()); w.Transfer(c,STEPControl_AsIs); w.Write(f'{D}step/{nm(n)}.step'); slim(f'{D}step/{nm(n)}.step')
        r=R[ix[nm(n)]]; r[7]=m['src'] or r[7]
        if n=='instrument_tunnel': r[7]+="; pockets and lugs for the cluster's screw ears are estimates"
        continue
    [os.remove(f) for f in glob.glob(f'gout/{n}.*')]; [shutil.copy(f,'gout/') for f in glob.glob(f'cb/{n}.*')]
    O[n]=dict(title=m['title'],n=m['n'],col=m['col'],src='listing' if m['det']=='detailed' else 'estimate',**({'num':O[n]['num']} if n in O and 'num' in O[n] else {}))
    w=STEPControl_Writer(); Interface_Static.SetIVal_s('write.surfacecurve.mode',0); ms=[]
    for i in range(m['n']):
        c=TopoDS_Shape(); assert BRepTools.Read_s(c,f'gout/{n}.{i}.brep',BRep_Builder()); w.Transfer(c,STEPControl_AsIs); q=trimesh.load(f'gout/{n}.{i}.stl'); q.merge_vertices(digits_vertex=4)
        if not(BRepCheck_Analyzer(c).IsValid() and q.is_watertight): print('CHECK',n,i,BRepCheck_Analyzer(c).IsValid(),q.is_watertight)
        ms.append(q)
    w.Write(f'{D}step/{nm(n)}.step'); slim(f'{D}step/{nm(n)}.step'); t=trimesh.util.concatenate(ms); t.export(f'{D}stl/{n}.stl'); b=t.bounds
    row=[nm(n),m['title'],m['area'],'left' if b[0][0]>60 else 'right' if b[1][0]<-60 else '','#'+m['col'],m['mat'],m['det'],m['src'],n if n in INT else '','',m['n'],f'stl/{n}.stl',f'step/{nm(n)}.step']
    if nm(n) in ix: o=R[ix[nm(n)]]; row[8]=o[8] or row[8]; row[9]=o[9]; row[7]=row[7] or o[7]; R[ix[nm(n)]]=row
    else: R.append(row)
json.dump(O,open('gout/parts.json','w'),indent=1); assert all(len(r)==len(H) for r in R); csv.writer(open(D+'parts.csv','w')).writerows([H]+R); print(len(R),'rows',len(N),'parts written')
for r in R:
    if r[0] in('dash_center_gauge_bodies','dash_center_gauge_bulb_holders'): r[6]='approximate'; r[7]="estimate, sized from the gauges and the console: BMW's photo R62 0028, used before, shows the digital clock of other Z3s"
csv.writer(open(D+'parts.csv','w')).writerows([H]+R)
shutil.copy('gbx/clus.py',D+'source/cluster_back.py'); shutil.copy('gbx/ears.py',D+'source/cluster_ears.py')
