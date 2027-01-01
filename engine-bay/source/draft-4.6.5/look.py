import sys; sys.path[:0]=['work','project/w/s3']
import numpy as np,trimesh,vtk,cv2
from vtk.util.numpy_support import numpy_to_vtk,vtk_to_numpy
def shots(items,views,out,wh=(620,620),parallel=True,bg=(.13,.14,.16)):
    """items: [(mesh,(r,g,b),opacity)]"""
    R=[]
    for (eye,up,ctr,scale) in views:
        rn=vtk.vtkRenderer();rn.SetBackground(*bg);w=vtk.vtkRenderWindow();w.SetOffScreenRendering(1);w.SetSize(*wh);w.SetMultiSamples(8);w.AddRenderer(rn)
        for m,c,op in items:
            pd=vtk.vtkPolyData();p=vtk.vtkPoints();p.SetData(numpy_to_vtk(np.asarray(m.vertices,'f8'),deep=1));pd.SetPoints(p);ca=vtk.vtkCellArray();f=np.c_[np.full(len(m.faces),3),m.faces].astype('i8').ravel();ca.SetCells(len(m.faces),vtk.util.numpy_support.numpy_to_vtkIdTypeArray(f,deep=1));pd.SetPolys(ca)
            n=vtk.vtkPolyDataNormals();n.SetInputData(pd);n.SetFeatureAngle(30);mp=vtk.vtkPolyDataMapper();mp.SetInputConnection(n.GetOutputPort());mp.ScalarVisibilityOff();a=vtk.vtkActor();a.SetMapper(mp);q=a.GetProperty();q.SetColor(*c);q.SetOpacity(op);q.SetAmbient(.18);q.SetDiffuse(.75);q.SetSpecular(.2);q.SetSpecularPower(20);rn.AddActor(a)
        cam=rn.GetActiveCamera();cam.SetFocalPoint(*ctr);cam.SetPosition(*(np.array(ctr)+np.array(eye,float)/np.linalg.norm(eye)*900));cam.SetViewUp(*up);cam.ParallelProjectionOn();cam.SetParallelScale(scale);rn.ResetCameraClippingRange()
        w.Render();g=vtk.vtkWindowToImageFilter();g.SetInput(w);g.ReadFrontBufferOff();g.Update();im=g.GetOutput();a=vtk_to_numpy(im.GetPointData().GetScalars()).reshape(wh[1],wh[0],-1)[::-1,:,:3];R.append(a[:,:,::-1].copy());w.Finalize()
    n=len(R);c=min(3,n);rows=[np.hstack(R[i:i+c]+[np.zeros_like(R[0])]*(c-len(R[i:i+c]))) for i in range(0,n,c)];cv2.imwrite(out,np.vstack(rows))
if __name__=='__main__':
    m=trimesh.load(sys.argv[1]);c=m.bounds.mean(0);G=(.78,.79,.8);s=np.linalg.norm(m.extents)*.42
    shots([(m,G,1)],[((.0,.25,1),(0,-1,0),c,s),((.0,-.15,-1),(0,-1,0),c,s),((.5,1,.8),(0,0,1),c,s),((1,-.3,.5),(0,0,1),c,s),((1,.2,.0),(0,0,1),c,s),((-1,.2,.35),(0,0,1),c,s)],sys.argv[2])
