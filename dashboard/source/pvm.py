"""The source photo above the model, same camera, with the parts the photo lacks left out."""
from t3 import *
SKIP=('side_vent_left','side_vent_right','light_switch','light_switch_rim','light_switch_symbols','switch_panel_left','center_vent','vent_marks','instrument_cluster','cluster_face','cluster_markings','cluster_rings','cluster_needles','cluster_blue_marks','cluster_lens','aim_control_cover','fog_switch_cover','side_duct_left','side_duct_right','center_duct','window_duct_left','window_duct_right','front_panel','side_vent_seal','center_vent_seal')
ph=cv2.imread(PHOTO)[...,::-1]; z=shot(acts(SKIP))
cv2.imwrite('dashboard/photo-vs-model.png',np.vstack([ph[430:930,80:1880],z[430:930,80:1880]])[...,::-1])
