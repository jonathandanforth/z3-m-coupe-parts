from t3 import *; import trimesh
A=[]
for n in[q for q in('driver_cover','instrument_tunnel','instrument_cluster','cluster_face','cluster_markings','cluster_rings','cluster_needles','cluster_blue_marks','light_switch_rim','light_switch_symbols','spring_nuts','side_vent_left','light_switch') if q in man]:
    m=man[n]
    for i in range(m['n']): s=trimesh.load(f'out/{n}.{i}.stl'); A.append(actor(s.vertices,s.faces,{'232528':'54585e','1b1c1f':'3a3d42'}.get(m['col'],m['col'])))
cv2.imwrite('work/ph/clu.png',shot(A,((330,1750,960),(330,1000,815)),(1400,800),fov=26)[...,::-1])
