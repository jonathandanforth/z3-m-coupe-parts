from pick import *
A=lambda u,v:(640+u/4,1000+v/4)
for n,L in dict(slot=[(745,770),(650,770),(740,690)],dark=[(400,850),(330,885),(400,885)],clipslot=[(755,1035),(855,1040),(860,955)],frame=[(365,250),(735,300),(700,730),(430,790)],scr=[(470,775)]).items(): print(n,plane('a',[A(*p) for p in L],[1,0,.054],[690,0,640]).tolist())
import trimesh,glob
for n in('door_handle_inner','door_handle_bracket','door_handle_bezel','door_panel_clips','door_wiring'):
    m=trimesh.load(f'interior/stl/{n}.stl');print(n,m.bounds.round(1).tolist())
