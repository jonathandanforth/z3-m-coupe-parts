import lm16; from lm16 import *; lm16.SRC='n8'
import lm16 as L; L.SH[:]=[7,-14,-25]
T=np.array([555,1040,750.]); s=.27
def V(n,up,T,w,h):
    a,_=depth([actor(P,z['f'],z['uv'],'work/s29b.png')],T,n,up,w,h,s); A=[]
    C=dict(driver_cover='54585d',side_vent_left='3a3d42',vent_tabs='6a6d72',vent_wheels='6a6d72',vent_marks='ffffff',switch_panel_left='3a3d42',light_switch='2c2f34',light_switch_rim='d4d6d8',light_switch_symbols='ffffff',light_switch_body='202226',window_outlet_left='26282c',side_duct_left='1c1d20',dash_body='54585d')
    for k,c in C.items(): m=trimesh.load(f'n8/{k}.stl'); A.append(VA(m.vertices,m.faces,c))
    m=trimesh.load('interior/stl/knee_panel.stl'); A.append(VA(m.vertices,m.faces,'5f6469'))
    b,_=depth(A,T,n,up,w,h,s); return a,b
a,b=V((0,1,0),(0,0,1),T,230,230); c,d=V((.75,.6,.3),(0,0,1),np.array([590,1020,755.]),230,230)
o=np.vstack([np.hstack([a,b]),np.hstack([c,d])]); 
for t,(x,y) in {'Your car (scan)':(14,30),'Model, draft 7':(a.shape[1]+14,30)}.items(): cv2.putText(o,t,(x,y),0,.9,(255,255,255),5); cv2.putText(o,t,(x,y),0,.9,(20,20,20),2)
cv2.imwrite('work/sheet.jpg',o,[1,90])
