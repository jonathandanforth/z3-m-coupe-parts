"""Parts that follow the dash shell, the console or the steering column: moved with what they are fixed to."""
from wcad import *
import ffd; sys.modules['__main__'].Lat=ffd.Lat
import trimesh
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
L=pickle.load(open('ffd.pkl','rb')); OFF=np.array([0,26.,-4]); WH=np.array([12.,-16,-30])
S=lambda y,a,b:(lambda t:t*t*(3-2*t))(np.clip((y-a)/(b-a),0,1))[:,None]
con=lambda P:P+OFF; cab=lambda P:P+OFF*S(P[:,1],880,1050)
def rigid(c): d=L(np.array([c]))[0]-np.array(c); return lambda P:P+d
B=lambda n:trimesh.load(f'dashboard/stl/{n}.stl')
JOB={**{n:L for n in('airbag_lid_frame','screw_cap','switch_pocket_1','panel_turn_locks','panel_turn_lock_inserts','trim_screw_caps')},**{n:con for n in('radio_frame','radio_support_pin','radio_blank_cover','blower_switch','heater_control_microswitch')},**{f'heater_cable_{n}':cab for n in('temperature','defroster','footwell')},'steering_column_holder':lambda P:P+WH*S(P[:,1],955,1010),'steering_column_body_holder':lambda P:P+WH*S(P[:,1],720,980)}
kn=trimesh.load('n6/light_switch.stl').bounds.mean(0); lb=rd  # light switch body: behind the knob's axis
for n in list(JOB)+['light_switch_body']:
    f=next(f for f in(f'dashboard/step/{p}{n}.step' for p in('dash_','')) if os.path.exists(f)); s=rd(f)
    if n=='light_switch_body':
        old=trimesh.load(next(q for q in(f'dashboard/stl/{p}light_switch.stl' for p in('','dash_')) if os.path.exists(q))).bounds.mean(0); d=kn-old; print('knob moved',d.round(1)); fn=lambda P,d=d:P+d
    else: fn=JOB[n]
    r=warp(s,fn,14. if fn not in(con,) else 1e9); r,ok=fixed(r); w=STEPControl_Writer(); w.Transfer(r,STEPControl_AsIs); w.Write(f'h7/{n}.step')
    from seal import one
    M=[one(x) for x in smap(r,TopAbs_SOLID)]; m=trimesh.util.concatenate([a for a,_ in M]); m.export(f'n6/{n}.stl'); print(n,ok,[k for _,k in M if k is not True],m.bounds.round(0).tolist(),flush=True)
