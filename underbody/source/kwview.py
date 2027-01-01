import sys,trimesh,pyrender,numpy as np,json
from PIL import Image
import lview
from lview import *
import wheels,chassis,kw,drive,body
from lib import PARTS
P={k:v for k,v in PARTS.items()}; lview.P=P
F=['coilover_front','coilover_collar_front','spring_front','spring_helper_front','spring_separator_front','spring_plate_front','dust_sleeve_front','bump_stop_front','sway_link_front']
Re=['spring_rear','spring_adjuster_rear','spring_adjuster_ring_rear','shock_rear','shock_eye_bushing_rear','dust_sleeve_rear','bump_stop_rear','shock_mount_rear','shock_nut_rear']
a=shot(scene(F),(.15,-1,.05),(560,10,500),290,(600,900)); b=shot(scene(F+['steering_knuckle','control_arm_front','sway_bar_front','strut_bolt_rear_lower','strut_bolt_front_lower','tie_rod']),(-.8,-1,.35),(560,10,450),330,(700,900)); c=shot(scene(Re),(-.5,1,.3),(520,2430,470),260,(600,900)); d=shot(scene(Re+['trailing_arm_rear','halfshaft_rear','rear_subframe']),(.3,1,.35),(480,2430,440),340,(800,900))
o=Image.new('RGB',(2700,900));x=0
for i in(a,b,c,d): o.paste(i,(x,0)); x+=i.size[0]
o.save('kw.jpg',quality=90)
