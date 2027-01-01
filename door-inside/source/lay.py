from view import *
from scipy.spatial.transform import Rotation as R
import sys
def mat(p):
    M=np.eye(4); M[:3,:3]=R.from_rotvec(p[:3]).as_matrix()*p[6]*1000; M[:3,3]=p[3:6]; return M
import json
M=np.array(json.load(open('interior/source/overlay/scan-2026-12-29-1907.json'))['matrix'],float)
a_=np.radians(46.2); c_,s_=np.cos(a_),np.sin(a_); T=np.eye(4); T[:2,:2]=[[c_,-s_],[s_,c_]]; T[:2,3]=np.array([755,846])-T[:2,:2]@[755,846]; M=T@M; t=vtk.vtkTransform(); t.SetMatrix(M.ravel().tolist()); A.SetUserTransform(t)
def car(eye,at,par,size):
    w.SetSize(*size); c=ren.GetActiveCamera(); c.SetPosition(*eye); c.SetFocalPoint(*at); c.SetViewUp(0,0,1); c.SetParallelProjection(1); c.SetParallelScale(par); c.SetClippingRange(1,4000); w.Render(); f=vtk.vtkWindowToImageFilter(); f.SetInput(w); f.ReadFrontBufferOff(); f.Update(); o=f.GetOutput(); d=o.GetDimensions(); return vtk_to_numpy(o.GetPointData().GetScalars()).reshape(d[1],d[0],-1)[::-1,:,2::-1].copy()
if __name__=='__main__':
    at=(690,1050,600); a=car((400,1050,600),at,250,(1100,1000))
    # clip: hide things inboard of the card
    A.VisibilityOff(); I='interior/stl/'; L=[]
    for n,c in(('door_panel_main',(.35,.33,.3)),('door_panel_upper',(.5,.45,.4)),('door_insert_front',(.45,.4,.35)),('door_map_pocket',(.2,.2,.2)),('door_grab_handle',(.3,.3,.35)),('door_tweeter_grille',(.1,.1,.1)),('door_molding',(.6,.2,.2)),('S',(.9,.75,.05)),('door_hinge_door_half',(.9,.7,.1)),('door_check_strap',(.5,.5,.5)),('door_loom_boot',(.1,.1,.1)),('door_check_bolts',(.75,.75,.8)),('door_check_bracket',(.8,.7,.1)),('door_check_cover',(.12,.12,.12)),('door_hinge_post_half',(.9,.7,.1)),('door_hinge_nuts',(.8,.8,.85)),('door_handle_wrap',(.3,.3,.4))):
        import os
        fn='work/w/out/door_shell.stl' if n=='S' else I+n+'.stl' if os.path.exists(I+n+'.stl') else f'work/w/out/stl/{n}.stl'
        r=vtk.vtkSTLReader(); r.SetFileName(fn); m=vtk.vtkPolyDataMapper(); m.SetInputConnection(r.GetOutputPort()); x=vtk.vtkActor(); x.SetMapper(m); x.GetProperty().SetColor(*c); ren.AddActor(x)
    b=car((400,1050,600),at,250,(1100,1000))
    for im in(a,b):
        for y in range(850,1300,50): u=int(550-(y-1050)*2); cv2.line(im,(u,0),(u,999),(255,255,0),1); cv2.putText(im,str(y),(u+2,12),0,.4,(255,255,255),1)
        for z in range(400,850,50): v=int(500-(z-600)*2); cv2.line(im,(0,v),(1099,v),(255,255,0),1); cv2.putText(im,str(z),(2,v-2),0,.4,(255,255,255),1)
    cv2.imwrite('lay.png',np.hstack([a,b]))
