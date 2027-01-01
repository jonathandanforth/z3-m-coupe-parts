from ov import *
from sv2 import Q
Q=[q for q in Q if not q[0].startswith('cap')]
v=np.load('v1.npy')
g=lambda p:sorted(glob.glob(p))
ms=[]
def a(p,c): 
    for f in g(p): ms.append((f,c))
N='project/w/case/out/cargo_cover_case';T='trim-parts/car/'
for n in ['','_end_left','_end_right','_bracket_left','_bracket_right']: ms.append((N+n+'.stl','#8090c0'))
for n in ['trim_amplifier_cover','trim_subwoofer_cover','trim_luggage_cover_lip','trim_luggage_net_bar']: ms.append((T+n+'.stl','#a0a080'))
for p,c in [('m/Padded*','#a08080'),('m/Cargo_side*','#80a080'),('m/Rear_side_carp*','#70b070'),('m/Cargo_floor*','#606060'),('m/Upper_side_trim_rear_end*','#c0a0a0'),('m/Loading*','#aaaaaa'),('m/Tail_trim*','#999999'),('m/Latch*','#d0d0d0'),('m/Water*','#7799aa'),('m/Taillight_housing*','#c07070'),('m/Rear_pillar_trim*','#b0a0c0'),('m/Heater*','#eeeeee'),('m/Gauge*','#ffffff'),('m/Center_g*','#777777'),('m/Tie*','#222222'),('m/Side_carpet*','#88aa66'),('m/B_pillar_trim_l*','#9090a0'),('m/B_pillar_trim_r*','#9090a0'),('m/Rubber_edge*','#555555'),('m/Taillight_red*','#d02020'),('m/Cargo_cover_holder*','#ffff00'),('m/Screw_of_the_cargo*','#ff00ff')]: a(p,c)
G=ren(v,ms);cv2.imwrite('g1.png',G);cv2.imwrite('o1.png',over(G))
