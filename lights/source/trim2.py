"""last fit: where two parts share the same space, the softer or simpler one gives way"""
from lib import *
import glob
P={os.path.basename(f)[10:-4]:M(trimesh.load(f)) for f in glob.glob(OUTDIR+'/headlight_*.stl') if not f.endswith('_right.stl')}
R=[('cover_floor','cover_roof'),('cover_seal','cover cover_roof clip_1 clip_2 clip_6 clip_7'),('beam_lens_low','turn_lens turn_reflector'),('housing','turn_lens turn_reflector turn_screw_1 turn_screw_2 turn_screw_3 adjusting_screw_outer turn_bulb_glass turn_socket_seal clip_1 clip_2 clip_3 clip_4 clip_5 clip_6 clip_7 cover cover_floor cover_roof cover_seal label level_cover mount_screw_1 mount_screw_2'),('housing_rear','housing pivot_cap vent_high vent_low wires clip_4 beam_lens_low'),
('beam_lens_low','beam_lens_high housing shield_low'),('beam_lens_high','housing'),('reflector','beam_lens_high beam_lens_low housing housing_rear ball_socket_inner ball_socket_outer ball_socket_lower beam_ring_high cover'),
('ball_socket_outer','beam_lens_low'),('beam_ring_low','reflector housing beam_lens_low'),('beam_ring_high','housing beam_lens_high'),('vent_high','housing housing_rear reflector seal_high'),('vent_low','housing housing_rear'),('vent_turn','housing'),
('seal_high','housing_rear plug_high plug_lock_high wires bulb_high_base'),('seal_low','housing_rear plug_low plug_lock_low wires bulb_low_base'),('plug','cable'),('side_scale','adjusting_drive_outer'),('turn_reflector','turn_lens turn_screw_1 turn_screw_2 turn_screw_3'),('turn_socket','turn_bulb_base'),('turn_socket','housing')]
# beside the high bowl's inner edge the vent port and ribs give way to the bowl
if 'reflector' in P: P['housing_rear']=P['housing_rear']-(P['reflector']^m3.Manifold.cube([45,100,100]).translate([300,-560,515]))
if 'LR' in os.environ: P['beam_lens_low']=M(trimesh.load(OUTDIR+'/headlight_beam_lens_low_right.stl')); R=[r for r in R if r[0]=='beam_lens_low']
for a,bs in R:
    k=P[a]; v=k.volume()
    for b in bs.split(): k=k-P[b]
    if abs(k.volume()-v)<.5 and a!='housing_rear': continue
    n='headlight_'+a+('_right' if 'LR' in os.environ else ''); k0=k
    for e in ((.0005,) if 'beam_lens' in a else ())+(.006,.012,.02,.03,.0005):
        k=k0.simplify(e); ps=sorted(T(k).split(only_watertight=False),key=lambda q:-abs(q.volume)); m=ps[0]; m.export(f'{OUTDIR}/{n}.stl'); r=trimesh.load(f'{OUTDIR}/{n}.stl')
        if r.is_watertight: break
    P[a]=M(m); print(a,'gave',round(v-k.volume()),'mm3, dropped bits',round(sum(abs(q.volume) for q in ps[1:]),1),'largest bit',round(abs(ps[1].volume),1) if len(ps)>1 else 0,'tight',r.is_watertight,[(round(q.volume),q.bounds.round().tolist()) for q in ps[1:] if abs(q.volume)>90])
