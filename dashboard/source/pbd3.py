"""Pictures of the draft 5.3 parts, with the engine bay's blower."""
from gshot import *
from view import *
import glob,sys
G=json.load(open('g3/parts.json'))
def acts(names=None,skip=(),op={}):
    a=[]
    for n,q in G.items():
        if (names and n not in names) or n in skip: continue
        for i in range(q['n']): s=trimesh.load(f'g3/{n}.{i}.stl'); a.append(actor(s.vertices,s.faces,col(q['col']),**({'op':op[n]} if n in op else {})))
    return a
if __name__=='__main__':
    bl=[]
    for f in glob.glob('engine-bay/stl/blower-*.stl'): s=trimesh.load(f); bl.append(actor(s.vertices-[0,0,10],s.faces,'5a5f66'))
    wp=[actor(s.vertices-[0,0,10],s.faces,'9aa0a6') for f in glob.glob('engine-bay/stl/wiper-*.stl') for s in [trimesh.load(f)]]
    S=(900,650); a=acts(); X=acts(op={'heater_housing':.25})
    V=[shot(a+bl+wp,((700,-300,1250),(20,760,680)),S,fov=36),shot(a,((500,150,1250),(-30,740,650)),S,fov=26),shot(X,((-900,250,900),(-60,740,600)),S,fov=30),shot(a,((750,300,700),(140,690,570)),S,fov=22)]
    W=[shot(acts(skip=('heater_housing',)),((-620,330,820),(-240,690,610)),S,fov=26),shot(acts(),((-420,60,760),(320,1010,835)),S,fov=20),shot(acts(('heater_control_base','heater_control_drums','blower_switch','heater_control_microswitch','heater_control_bulb','center_gauge_bodies','center_gauge_bulb_holders','heater_cable_temperature','heater_cable_defroster','heater_cable_footwell')),((330,640,600),(20,1030,615)),S,fov=30),shot(acts(('relay_bracket','relay_carriers','relay_orange','relay_white','relay_violet','relay_blue','relay_grey','airbag_box','airbag_box_brackets','support_tube','support_bolts','support_bracket_right')),((-750,450,500),(-400,870,700)),S,fov=40)]
    cv2.imwrite('v1.png',np.vstack([np.hstack(V[:2]),np.hstack(V[2:])])[...,::-1]); cv2.imwrite('v2.png',np.vstack([np.hstack(W[:2]),np.hstack(W[2:])])[...,::-1])
