#!/bin/bash
# builds every part, in parallel groups; usage: run.sh [part,part ...]
cd project/dash; v/bin/python -m py_compile build_src.py || exit 1; v/bin/python - <<'P'
import ast
t=ast.parse(open('build_src.py').read())
class T(ast.NodeTransformer):
    def visit_Call(s,n):
        s.generic_visit(n)
        if isinstance(n.func,ast.Name) and n.func.id=='put': n.args[2]=ast.Lambda(ast.arguments([],[],None,[],[],None,[]),n.args[2])
        return n
open('build_par.py','w').write(ast.unparse(ast.fix_missing_locations(T().visit(t))))
P
G=("dash_body,cover_flange,defrost_strip_left" "driver_cover,switch_pocket_1,aim_control_cover,fog_switch_cover,switch_pocket_2,instrument_tunnel,instrument_plate,spring_nuts,clip_legs,clip_sockets,gauge_backing,instrument_cluster,cluster_lens,cluster_face,cluster_rings,cluster_markings,cluster_needles,cluster_blue_marks" "center_duct,center_vent_seal,side_duct_left,side_duct_right,window_duct_left,window_duct_right,side_vent_left,side_vent_right,side_vent_seal,vent_marks,cover_brackets,front_panel" "passenger_cover,airbag_lid,airbag_lid_frame,window_outlet_left,window_outlet_right,light_switch,switch_panel_left,light_switch_rim,light_switch_symbols,center_vent,dash_screw_cap" "defrost_strip_center,defrost_strip_right")
[ -n "$1" ] && G=("$@")
for g in "${G[@]}"; do ONLY=$g v/bin/python build_par.py > "log.${g%%,*}" 2>&1 & done; wait
v/bin/python - <<'P'
import json,glob; m={}
O='dash_body driver_cover passenger_cover airbag_lid airbag_lid_frame cover_flange defrost_strip_left defrost_strip_center defrost_strip_right dash_screw_cap window_outlet_left window_outlet_right side_vent_left side_vent_right center_vent vent_marks light_switch switch_panel_left light_switch_rim light_switch_symbols instrument_tunnel instrument_plate aim_control_cover fog_switch_cover switch_pocket_1 switch_pocket_2 clip_legs clip_sockets spring_nuts gauge_backing instrument_cluster cluster_face cluster_lens cluster_rings cluster_markings cluster_needles cluster_blue_marks center_duct center_vent_seal side_duct_left side_duct_right window_duct_left window_duct_right side_vent_seal cover_brackets front_panel'.split()
for n in O:
  if __import__("os").path.exists(f"out/{n}.json"): m[n]=json.load(open(f'out/{n}.json'))
json.dump(m,open('out/parts.json','w'),indent=1); print(len(m),'parts',sum(x['n'] for x in m.values()),'solids')
P
