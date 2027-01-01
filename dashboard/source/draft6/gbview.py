from t3 import *; import numpy as np,json,glob,sys,cv2
from scipy.spatial.transform import Rotation as Ro
P=np.load('gbcam.npy'); R=Ro.from_rotvec(P[:3]).inv(); c=P[3:6]; fw=R.apply([0,0,1.]); up=R.apply([0,-1.,0])
J=json.load(open('gbo/parts.json')); LT={'28292b':'5a5d63','1c1d1f':'8a6d3b','191a1b':'33353a','1f2023':'9aa0a8','17181a':'c03030','232528':'54585e','2c2f32':'d0d0d0','2c2d30':'b0b0b0'}
def A(sel=None,ctx=True,al=1):
    o=[]
    for n,m in J.items():
        if sel and n not in sel: continue
        for i in range(m['n']): s=trimesh.load(f'gbo/{n}.{i}.stl'); o.append(actor(s.vertices,s.faces,LT.get(m['col'],m['col'])))
    if ctx:
        for f,k in [(g,'54585e') for g in('fin/passenger_cover.0.stl','fin/airbag_lid.0.stl','fin/side_vent_right.0.stl')]+[('interior/stl/console_side_panel_right.stl','46484d'),('interior/stl/console_body.stl','3a3c40'),('interior/stl/console_side_panel_caps.stl','aaaaaa')]: s=trimesh.load(f); o.append(actor(s.vertices,s.faces,k))
    return o
if __name__=='__main__':
    v=shot(A(),(tuple(c),tuple(c+fw*500),tuple(up)),(1366,1024),fov=54.1); cv2.imwrite('work/gb/r1.png',v[...,::-1])
    v=[shot(A(ctx=k),(q,t,(0,0,1)),(900,700),fov=32) for k,q,t in((True,(-400,1500,420),(-410,960,640)),(False,(-150,420,980),(-400,930,630)),(False,(-400,300,1100),(-400,930,630)),(True,(-60,1420,900),(-260,1010,670)))]
    cv2.imwrite('work/gb/r2.png',np.vstack([np.hstack(v[:2]),np.hstack(v[2:])])[...,::-1])
