"""page groups: small new parts shown together on the 3D page, which has a limit on files"""
import csv,os,cadquery as cq
G=[('floor_steel_rear','Rear floor steel: side member, side panels, brackets',1,'zinc-coated steel sheet','#b5a44c','rear_side_member trunk_side_panel rear_side_panel_inner shock_tower_brace_rear muffler_bracket_inner muffler_bracket_outer carrier_mount_support_rear sway_bar_support_rear brake_pipe_bracket_rear fender_bracket_rear wheel_house_molded_part'),
('exhaust_rubber_mounts','Muffler rubber mounts',1,'rubber','#17181a','exhaust_mount_inner exhaust_mount_outer'),
('exhaust_mount_steel','Exhaust hanger holder, flange gasket and bolts',1,'steel','#8a8d90','exhaust_hanger_holder exhaust_mount_bolts exhaust_flange_gasket exhaust_flange_bolts exhaust_hanger'),
('chassis_bolts','Suspension bolts, studs and brake hose brackets',1,'zinc plated steel','#a9adb0','crossmember_bolts_front ball_joint_inner_front control_arm_nuts_front trailing_arm_bolts carrier_stud_rear brake_hose_brackets_rear brake_hose_bracket_front'),
('arch_cover_rear','Rear wheel arch cover with screws, parking brake cable clips',1,'plastic','#232528','arch_liner_rear arch_liner_screws_rear parking_brake_cable_clips'),
('floor_brackets_center','Small brackets of the rear floor',0,'zinc-coated steel sheet','#b5a44c','incline_bracket_rear unit_support_bracket_rear latch_bracket_support'),
('clutch','Clutch: disc, pressure plate, release bearing, fork, input shaft',0,'steel','#8c8f92','clutch_disc clutch_pressure_plate clutch_bolts clutch_release_bearing clutch_fork clutch_ball_pin clutch_fork_clip gearbox_input_shaft'),
('gearbox_fittings','Gearbox plugs, light switch and selector rod end',0,'steel','#8d9094','gearbox_plugs gearbox_shift_rod'),
('clutch_hydraulics','Clutch slave cylinder, hose and pipe',0,'cast aluminum','#5a5d60','clutch_slave_cylinder clutch_slave_bolts clutch_hose clutch_pipe'),
('shifter_linkage','Shifter linkage: arm, rod, joint, bushings, tunnel bracket',0,'steel','#9a9da0','shift_arm shift_arm_front_bush shift_arm_pin shift_arm_rear_bush shift_lever_bearing shift_lever_foot shift_selector_rod shift_rod_joint shift_rod_washers shift_arm_bracket'),
('fuel_filter','Fuel filter, changeover valve, cover and hoses',0,'aluminum sheet','#b4b8bb','fuel_filter fuel_filter_band fuel_filter_bracket fuel_valve_unit fuel_valve_cover fuel_filter_hoses'),
('fuel_tank_fittings','Tank pipes, foam pads and filler cap',0,'plastic','#2a2b2d','fuel_tank_pipes fuel_tank_pads fuel_filler_cap fuel_line_cover'),
('vapor_canister','Charcoal canister with strap and vent pipe',0,'plastic','#26292c','vapor_canister vapor_canister_strap vapor_canister_pads vapor_canister_pipe'),
('brake_pipes_rear','Rear brake pipes',0,'steel','#6d7074','brake_pipe_rear_left brake_pipe_rear_right'),
('steering_lines','Steering hoses, cooling pipe, rack bolts and stop buffer',0,'steel','#6d7074','steering_pressure_hose steering_cooling_pipe steering_return_hose steering_rack_bolts x_brace_stop_buffer'),
('valve_stem_set_front','Tire valve stem and the pupils of its cap, front',1,'rubber','#17181a','valve_stem_front valve_cap_pupils_front'),
('valve_stem_set_rear','Tire valve stem and the pupils of its cap, rear',1,'rubber','#17181a','valve_stem_rear valve_cap_pupils_rear'),
('oxygen_sensors','Oxygen sensors before and behind the catalysts, front pipe nuts',0,'steel','#8d9094','oxygen_sensors_front oxygen_sensors_rear exhaust_front_nuts'),
('exhaust_shields','Heat shields beside and over the exhaust',0,'embossed aluminum sheet','#c4c5c2','heat_shield_exhaust_left heat_shield_exhaust_right heat_shield_exhaust_mid_left heat_shield_exhaust_mid_right heat_shield_exhaust_top'),
('tunnel_felt','Tunnel insulation mat, battery well drain',0,'felt and rubber','#1a1b1c','tunnel_insulation battery_well_drain')]
def rows(P):
    """parts list for the page, with the groups in place of their members; writes the group STEP files"""
    os.makedirs('ex/pg',exist_ok=True); T={}; by={p['name']:p for p in P}; O=[]
    for n,t,pair,m,c,L in G:
        L=L.split(); S=[]
        for k in L: assert ('mirr' in by[k]['side'])==bool(pair),k; S+=cq.Shape.importBrep(f'out/{k}.brep').Solids(); T[k]=n
        f=f'ex/pg/{n}.step'
        if not os.path.exists(f) or any(os.path.getmtime(f)<os.path.getmtime(f'out/{k}.brep') for k in L): cq.exporters.export(cq.Workplane(obj=cq.Compound.makeCompound(S)),f)
        O.append((dict(name=n,title=t,side='left, mirrored right' if pair else 'one',material=m,color=c,detail='detailed',),f))
    return [(p,f'ex/step/{p["name"]}.step') for p in P if p['name'] not in T]+O
