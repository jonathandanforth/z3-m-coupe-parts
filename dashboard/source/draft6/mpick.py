"""draw the model through a photo's camera, keep depth so a pixel gives the model point"""
from ov_all import *
import ovl
def depthmap(P,p,size):
    # reuse render, but fetch depth
    W,H=size; R_=mat(p); r=vtk.vtkRenderer(); w=vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetMultiSamples(0); w.SetSize(W,H); w.AddRenderer(r)
    for V,F_,c in P: r.AddActor(actor(V,F_,c))
    k=r.GetActiveCamera(); k.SetPosition(*p[3:6]); k.SetFocalPoint(*(p[3:6]+R_[2]*1000)); k.SetViewUp(*(-R_[1])); k.SetViewAngle(np.degrees(2*np.arctan(H/2/p[6]))); k.SetWindowCenter(-2*(p[7]-W/2)/W,2*(p[8]-H/2)/H)
    r.ResetCameraClippingRange(); w.Render(); g=vtk.vtkWindowToImageFilter(); g.SetInput(w); g.SetInputBufferTypeToZBuffer(); g.ReadFrontBufferOff(); g.Update(); zz=vtk_to_numpy(g.GetOutput().GetPointData().GetScalars()).reshape(H,W)[::-1].copy(); n,f=k.GetClippingRange(); return n*f/(f-zz*(f-n))
def pick(p,D,uv):
    u,v=uv; d=D[int(round(v)),int(round(u))]; R_=mat(p); return p[3:6]+np.array([(u-p[7])/p[6]*d,(v-p[8])/p[6]*d,d])@R_
if __name__=='__main__':
    P=parts()
    for k in sys.argv[1:]:
        im=cv2.imread(f'work/ov/{F[k]}.png'); overlay(im,C[k],P,f'work/ov/O_{k}.png'); H,W=im.shape[:2]
        o=cv2.imread(f'work/ov/O_{k}.png'); cv2.imwrite(f'work/ov/m_{k}.png',cv2.convertScaleAbs(o[2*H:],alpha=2.2,beta=10)); cv2.imwrite(f'work/ov/e_{k}.png',o[H:2*H]); np.save(f'work/ov/d_{k}.npy',depthmap(P,C[k],(W,H)))
