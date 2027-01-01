"""Last step for everything on the door card (30 Dec 2026). The straight-on photo gave the card 1.5 % too short from front to back: with y' = 1820 + 1.0147 (y - 1820) all seven clips land on the
steel's holes within 3 mm (they were up to 13 mm off), the inner handle's frame agrees with the bare door's opening, and the steel strip in front of the card is 16 mm wide (17 in a photo of a yellow
coupe, 19 in the owner's scan, was 29). Skins are stretched; clips, screws, loudspeakers and other hard parts keep their size and only move."""
from build123d import *
import numpy as np, trimesh
K,Y0=1.0147,1820.
M=Matrix([[1,0,0,0],[0,K,0,Y0*(1-K)],[0,0,1,0]])
d=lambda y:(K-1)*(y-Y0)
SKIN={'door_panel_main','door_map_pocket','door_coin_box','door_molding','door_insert_rear','door_insert_front','door_grab_handle','door_handle_foam','door_handle_core','door_handle_bezel','door_panel_upper','door_tweeter_grille','door_handle_wrap','door_panel_mesh','door_clip_brackets','door_panel_seam'}
EACH={'door_handle_inner','door_panel_studs','door_panel_dots','door_handle_staples','door_handle_insert','door_handle_screws','door_panel_clips','door_airbag_tag','door_lock_button','mirror_switch','mirror_switch_cap'}
AT={'door_tweeter_carrier':(-1.6,d(1143),0),'door_window_triangle':(0,d(1143),0),'door_window_triangle_right':(0,d(1143),0),'door_trim_bush':(0,d(1271.6),0),'door_handle_bracket':(0,d(1220.6),0),
 **{n:(0,d(1114.7),0) for n in('door_midrange','door_midrange_cone','door_midrange_magnet')},**{n:(0,d(1172.6),0) for n in('door_tweeter','door_tweeter_dome','door_tweeter_capacitor')}}
MODS=('doors','doors2','doorback','hidden','small','place')
def has(n): return n in SKIN or n in EACH or n in AT
def sol(n,s):
    if n in AT: return Pos(*AT[n])*s
    q=s.solids(); q=[x.transform_geometry(M) for x in q] if n in SKIN else [Pos(0,d(x.center().Y),0)*x for x in q]
    return q[0] if len(q)==1 else Compound(children=q)
def mesh(n,m):
    m=m.copy(); v=np.array(m.vertices)
    if n in AT: v+=np.array(AT[n])
    elif n in SKIN: v[:,1]=Y0+K*(v[:,1]-Y0)
    else:
        from scipy.sparse.csgraph import connected_components as cc; from scipy.sparse import coo_matrix; e=m.edges_unique; k,l=cc(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(v),)*2),directed=False)
        lo=np.full(k,1e9); hi=np.full(k,-1e9); np.minimum.at(lo,l,v[:,1]); np.maximum.at(hi,l,v[:,1]); v[:,1]+=d((lo+hi)/2)[l]
    return trimesh.Trimesh(v,m.faces,process=False)
if __name__=='__main__':       # python3 doorstretch.py NAME..: finished files in out/ are moved once; the drawn ones stay in raw/
    import sys,os,json,glob,shutil; O,R='work/w/out/','work/w/raw/'
    for n in sys.argv[1:]:
        if not os.path.exists(R+n+'.step') or os.environ.get('AGAIN'): 
            if not os.environ.get('AGAIN'): [shutil.copy(O+n+e,R) for e in('.step','.stl')]
        s=sol(n,import_step(R+n+'.step')); m=mesh(n,trimesh.load(R+n+'.stl')); s.label=n; export_step(s,O+n+'.step'); m.export(O+n+'.stl'); print(n,all(x.is_valid for x in s.solids()),m.is_watertight,m.bounds[:,1].round(1),round(s.volume/m.volume,3),flush=True)
