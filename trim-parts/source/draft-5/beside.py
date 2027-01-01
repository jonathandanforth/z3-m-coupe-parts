"""model seen through the photo's own camera, beside the photo"""
import rows,vtk,glob,os,sys,numpy as np,cv2,trimesh
import mc,cams2; cams2.fix(mc.J)
from vtk.util.numpy_support import numpy_to_vtk
RW=rows.rows(); C={}
for r in RW: 
    for s in('','_left','_right'): C[r['name']+s]=tuple(int(r['color'][i:i+2],16)/255 for i in(1,3,5))
def ren(v,out,skip=(),only=None,W=1288,H=724,lift=.16):
    c=mc.J[v]; R=np.array(c['R']); E=np.array(c['C']); k=W/2576; f=c['f']*k; r=vtk.vtkRenderer(); r.SetBackground(.80,.80,.78)
    for p in sorted(glob.glob('car/*.stl')):
        n=os.path.basename(p)[:-4]
        if n in skip or (only and n not in only): continue
        g=vtk.vtkSTLReader(); g.SetFileName(p); N=vtk.vtkPolyDataNormals(); N.SetInputConnection(g.GetOutputPort()); N.SetFeatureAngle(28); m=vtk.vtkPolyDataMapper(); m.SetInputConnection(N.GetOutputPort()); a=vtk.vtkActor(); a.SetMapper(m); q=a.GetProperty(); q.SetColor(*[min(1,x+lift) for x in C[n]]); q.SetSpecular(.25); q.SetSpecularPower(18); q.SetAmbient(.15); r.AddActor(a)
    w=vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetMultiSamples(8); w.AddRenderer(r); w.SetSize(W,H); cam=r.GetActiveCamera(); cam.SetPosition(*E); cam.SetFocalPoint(*(E+R[2])); cam.SetViewUp(*(-R[1])); cam.SetViewAngle(np.degrees(2*np.arctan(H/2/f))); cam.SetWindowCenter(-2*(c['cx']*k-W/2)/W,2*(c['cy']*k-H/2)/H); cam.SetClippingRange(15,4000)
    l=vtk.vtkLight(); l.SetLightTypeToSceneLight(); l.SetPosition(0,2950,2500); l.SetFocalPoint(0,2950,500); l.SetIntensity(.7); r.AddLight(l); h=vtk.vtkLight(); h.SetLightTypeToHeadlight(); h.SetIntensity(.55); r.AddLight(h)
    w.Render(); i=vtk.vtkWindowToImageFilter(); i.SetInput(w); i.Update(); o=vtk.vtkPNGWriter(); o.SetFileName(out); o.SetInputConnection(i.GetOutputPort()); o.Write()
if __name__=='__main__':
    for v in('0948','0946','0941','0944'):
        ren(v,f'work/b{v}.png',skip=() if v!='0948' else ('corner_flap_carpet','corner_flap_strap','corner_flap_strap_screw')); ph=cv2.resize(cv2.imread(f'project/w/ph/{v}o.png'),(1288,724),interpolation=cv2.INTER_AREA); cv2.imwrite(f'work/bs{v}.png',np.vstack([ph,cv2.imread(f'work/b{v}.png')]))
