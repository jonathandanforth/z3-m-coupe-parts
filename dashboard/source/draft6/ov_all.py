from ovl import *
import pickle,sys
C,X,R=pickle.load(open('work/ov/ba.pkl','rb')); F=dict(ff='ffqfbq',sj='sjans1',qx='qxcb13',dv='4k7bmy',ri='riycz7',bd='bd')
DW=['driver_cover','passenger_cover','body','center_vent','vent_marks','instrument_cluster','instrument_tunnel','cluster_','airbag_lid','side_vent','light_switch','switch_','dash_body','window_outlet','glove_box','dash_lower','lower','defrost','aim','fog','trim_screw','screw_cap']
IW=['gauge','heater_','radio','console_side','steering_wheel','shift','switch','turn_signal','wiper_st','ignition','console']
def parts(src=None):
    DN=named('dashboard',DW); DN={k:v for k,v in DN.items() if 'lens' not in k and 'blank' not in k and 'cluster_back' not in k and 'duct' not in k}
    return load([*DN.values(),*named('interior',IW).values()])
if __name__=='__main__':
    P=parts()
    for k in sys.argv[1:] or F: overlay(cv2.imread(f'work/ov/{F[k]}.png'),C[k],P,f'work/ov/O_{k}.png')
