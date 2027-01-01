import json,glob,os,csv,shutil
DROP='''console_body storage_box lid_bumper_1 lid_bumper_2 lid_hinge_rod lid_hinge_sleeve hazard_switch_symbol hazard_switch hazard_switch_frame gauge_panel gauge_rings heater_dials heater_knobs heater_markings heater_markings_blue heater_markings_red gauges gauge_markings gauge_needles gauge_hubs gauge_lenses handbrake_boot_pan handbrake_boot_sleeve handbrake_grip_collar handbrake_lever handbrake_button console_rail_stitching handbrake_stitching cupholder_base cupholder_hinge_springs cupholder_lid storage_box_tray rear_coin_tray rear_end_tray obd_cover obd_cover_strap obd_socket
console_side_panel console_side_panel_right console_side_panel_caps console_vent_grille console_rear_cover console_rear_switch_panel console_tray_frames storage_tray_mat console_stiffeners handbrake_base handbrake_cable_ends
shifter_surround shifter_ring shifter_gasket shifter_boot window_switch_left window_switch_right switch_row window_switch_brace_left window_switch_brace_right switch_symbols shift_lever shift_dust_boot tunnel_carpet door_coin_box quarter_trim console_lid
turn_signal_stalk wiper_stalk cruise_control_stalk stalk_markings ignition_lock ignition_lock_cylinder ignition_switch ignition_ring_antenna column_switch_carrier column_switches steering_lock_housing steering_column_bracket column_cover_clips steering_column_cover_upper steering_column_cover_lower
airbag_control_unit airbag_control_unit_label airbag_control_unit_plug general_control_module general_control_module_plugs wiper_control_unit
cargo_tie_down_cup_left cargo_tie_down_cup_right cargo_tie_down_eye_left cargo_tie_down_eye_right cargo_tool_flap cargo_tool_flap_knobs cargo_tool_flap_label cargo_tool_flap_symbols trim_amplifier_cover trim_subwoofer_cover
bulkhead_carpet_center floor_carpet floor_carpet_right footwell_net footwell_net_frame audio_wiring trim_storage_box trim_storage_box_cover trim_storage_box_nuts trim_storage_box_rear trim_storage_box_mat trim_floor_mat_lock_button trim_partition_side_front trim_partition_side_rear trim_partition_center_rear trim_storage_box_caps trim_storage_screw_caps trim_storage_box_bracket knee_panel radio radio_display radio_knob climate_lever glove_box glove_box_handle glove_box_lock dash_lower_end dash_lower_end_button dash_lower_end_outer dash_lower_closing'''.split()
if __name__=='__main__':
    A='work/w/c13/all/'; shutil.rmtree(A,ignore_errors=True); os.mkdir(A)
    old=[r['name'] for f in glob.glob('work/w/out/*.json') for r in json.load(open(f))]; print('unknown in DROP',[d for d in DROP if d not in old])
    for n in old:
        if n in DROP: continue
        for e in('.stl','.step'): os.symlink(f'work/w/out/{n}{e}',A+n+e)
    new=[r['file'] for r in csv.DictReader(open('interior/draft13/parts.csv'))]
    new+='turn_signal_stalk wiper_stalk cruise_control_stalk stalk_markings ignition_lock ignition_lock_cylinder ignition_switch ignition_ring_antenna column_switch_carrier column_switches steering_lock_housing steering_column_bracket column_cover_clips steering_column_cover_upper steering_column_cover_lower bulkhead_carpet_center floor_carpet floor_carpet_right footwell_net footwell_net_frame audio_wiring trim_storage_box trim_storage_box_cover trim_storage_box_nuts trim_storage_box_rear trim_storage_box_mat trim_floor_mat_lock_button trim_partition_side_front trim_partition_side_rear trim_partition_center_rear trim_storage_box_caps trim_storage_screw_caps knee_panel radio radio_display radio_knob'.split()
    for n in new:
        for e in('.stl','.step'):
            s=f'work/w/c13/out/{n}{e}' if os.path.exists(f'work/w/c13/out/{n}{e}') else f'interior/draft13/{e[1:]}/{n}{e}'
            if not os.path.exists(s): print('no',s); continue
            if os.path.lexists(A+n+e): print('clash',n); os.remove(A+n+e)
            os.symlink(s,A+n+e)
    json.dump(dict(new=new,old=[n for n in old if n not in DROP]),open('work/w/c13/all.json','w')); print(len(new),'new',len(old),'old',len(set(old)-set(DROP)),'kept')
