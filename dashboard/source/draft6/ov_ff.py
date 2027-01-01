from ovl import *
im=cv2.imread('work/ov/ffqfbq.png'); z=lambda X,Y:(380+X/3,60+Y/3)
K=[((65.2,1129.5,633.3),z(431,1188)),((0,1129.5,633.3),z(754,1192)),((-65.2,1129.5,633.3),z(1077,1195)),((65.2,1150.2,570.5),z(417,1516)),((0,1150.2,570.5),z(740,1518)),((-65.2,1150.2,570.5),z(1062,1527)),((109.6,1111,736),z(192,683)),((-109.6,1111,736),z(1335,683)),((101.3,1165,540),z(240,1688)),((-101.3,1165,540),z(1232,1692))]
X=[k[0] for k in K]; U=[k[1] for k in K]
p,e,mm=solve(X,U,(1211,810),(30,2050,900),(0,1140,640),1500); print(p.round(3)); print('px',e.round(1),'mm',mm.round(1))
np.save('work/ov/ff.npy',p)
DN=named('dashboard',['driver_cover','passenger_cover','body','center_vent','vent_marks','instrument_cluster','instrument_tunnel','cluster_','airbag_lid','side_vent','light_switch','switch_','dash_body','glove_box','dash_lower']); DN={k:v for k,v in DN.items() if 'lens' not in k}
IN=named('interior',['gauge','heater_','radio','console_side','steering_wheel','shift','switch','turn_signal','wiper_st','ignition','console'])
if __name__=='__main__':
    P=load([*DN.values(),*IN.values()]); overlay(im,p,P,'work/ov/ff.png')
