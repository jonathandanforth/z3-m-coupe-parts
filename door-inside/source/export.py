from more import *
import json
O='work/w/out';os.makedirs(O+'/stl',exist_ok=True);os.makedirs(O+'/step',exist_ok=True)
rows=[]
for n,t,c,mt,s,det,src,rep,num,side,area in PAR:
    cq.exporters.export(W(s),f'{O}/step/{n}.step'); v,f=s.tessellate(*((.15,.4) if n in('door_loom','door_loom_boot','handle_rod_end') else (.08,.2))); m=trimesh.Trimesh([p.toTuple() for p in v],f); m.merge_vertices(); m.export(f'{O}/stl/{n}.stl')
    ok=m.is_watertight and s.isValid(); print('' if ok else 'BAD ',n,len(m.faces),end='; ')
    rows.append([n,t,area,side,'#'+c,mt,det,src,rep,num,len(s.Solids()),len(m.faces)])
json.dump(rows,open(O+'/rows.json','w'))
