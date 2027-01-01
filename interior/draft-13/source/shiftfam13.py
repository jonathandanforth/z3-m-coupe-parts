import sys,os,shutil; sys.path.insert(0,'work/w/build')
from build123d import *; import trimesh
DX=-1.3; O='work/w/c13/out/'; B='work/w/c13/out130/'
N='gauge_backs gauge_bulb_sockets gauge_bulbs gauge_clamp gauge_hubs gauge_lenses gauge_markings gauge_needles gauge_panel gauge_rings gauge_terminals panel_felt heater_dials heater_knobs heater_markings heater_markings_blue heater_markings_red radio radio_display radio_knob switch_bodies switch_label switch_pads switch_springs switch_symbols window_switch_bodies window_switch_caps window_switch_feet window_switch_pins window_switch_symbols lighter_contact_ground lighter_contact_plus lighter_insulator lighter_light_ring lighter_socket lighter_spring shifter_boot shifter_boot_stitching'.split()
i=int(sys.argv[1])
for n in N[i::4]:
    for e in('.step','.stl'):
        if not os.path.exists(B+n+e): shutil.copy2(O+n+e,B+n+e)
    s=import_step(B+n+'.step'); L=[q.moved(Location((DX,0,0))) for q in s.solids()]; c=L[0] if len(L)==1 else Compound(L); export_step(c,O+n+'.step'); m=trimesh.load(B+n+'.stl'); m.apply_translation([DX,0,0]); m.export(O+n+'.stl'); a=import_step(O+n+'.step'); print(n,len(L),round(a.bounding_box().min.X-s.bounding_box().min.X,3),round(a.volume-s.volume,4),flush=True)
