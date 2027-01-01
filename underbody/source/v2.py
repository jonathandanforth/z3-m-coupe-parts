from rend import *
P=json.load(open('out/meta.json'))
hide=('floor_pan','floor_rail','frame_rail_front','arch_liner_front','wheel_house_rear','heat_shield_muffler','trunk_well','undertray_front')
A=meshes(list(P),P); render(A,look((-2600,-2300,-2100),(0,1250,250)),(1600,1000),yfov=.62).save('w1.png')
B_=meshes([n for n in P if n not in hide],P); render(B_,look((3300,-2100,2300),(0,1230,200)),(1600,1000),yfov=.56).save('w2.png')
render(B_,look((-1500,4400,1300),(0,2100,250)),(1600,1000),yfov=.5).save('w3.png')
