"""casting look: take a rough solid, round its inner corners by r_in and its outer edges by r_out (closing, then opening, on a distance field)"""
import sys; sys.path[:0]=['project/w/cad3/sheets','project/w/s3']
import numpy as np,trimesh,vtk
from vtk.util.numpy_support import numpy_to_vtk,vtk_to_numpy
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter
import sdfkit as sk
def sdf(m,lo,h,n,level,w=2.1):
    """signed distance; exact within w cells of the wanted level, rough elsewhere"""
    pd=vtk.vtkPolyData();p=vtk.vtkPoints();p.SetData(numpy_to_vtk(np.asarray(m.vertices,'f8'),deep=1));pd.SetPoints(p)
    c=vtk.vtkCellArray();f=np.c_[np.full(len(m.faces),3),m.faces].astype('i8').ravel();c.SetCells(len(m.faces),vtk.util.numpy_support.numpy_to_vtkIdTypeArray(f,deep=1));pd.SetPolys(c)
    im=vtk.vtkImageData();im.SetOrigin(lo);im.SetSpacing(h,h,h);im.SetDimensions(*n);im.AllocateScalars(vtk.VTK_UNSIGNED_CHAR,1);vtk_to_numpy(im.GetPointData().GetScalars())[:]=1
    s=vtk.vtkPolyDataToImageStencil();s.SetInputData(pd);s.SetOutputOrigin(lo);s.SetOutputSpacing(h,h,h);s.SetOutputWholeExtent(im.GetExtent());s.Update()
    q=vtk.vtkImageStencil();q.SetInputData(im);q.SetStencilConnection(s.GetOutputPort());q.ReverseStencilOff();q.SetBackgroundValue(0);q.Update()
    o=vtk_to_numpy(q.GetOutput().GetPointData().GetScalars()).reshape(n[2],n[1],n[0]).transpose(2,1,0)>0
    D=((edt(~o)-.5)*(~o)-(edt(o)-.5)*o)*h;k=np.abs(D-level)<w*h+.5*h;I=np.argwhere(k);P=I*h+np.array(lo)
    L=vtk.vtkStaticCellLocator();L.SetDataSet(pd);L.BuildLocator();cp=[0.,0.,0.];ci=vtk.reference(0);si=vtk.reference(0);d2=vtk.reference(0.);g=vtk.vtkGenericCell()
    from scipy.spatial import cKDTree
    # closest point through the locator, sign from the filled grid
    im2=vtk.vtkPolyData();pp=vtk.vtkPoints();pp.SetData(numpy_to_vtk(P,deep=1));im2.SetPoints(pp);pr=vtk.vtkImplicitPolyDataDistance();pr.SetInput(pd);out=vtk.vtkDoubleArray();pr.FunctionValue(numpy_to_vtk(P,deep=1),out);v=vtk_to_numpy(out)
    F=D.astype('f4');sg=np.where(np.abs(v)<.9*h,np.sign(v),np.sign(D[k]));F[k]=sg*np.abs(v);return F
def cast(m,rin=3.,rout=1.,h=.6,sm=0.,say=True):
    import time;t0=time.time();lo=m.bounds[0]-rin-4*h;n=(np.ceil((m.bounds[1]+rin+4*h-lo)/h).astype(int)+1).tolist();lo=lo.tolist()
    a=sk.mesh(sdf(m,lo,h,n,rin)-rin,lo,h,n);F=sdf(a,lo,h,n,-rin)+rin
    if rout: b=sk.mesh(F,lo,h,n);c=sk.mesh(sdf(b,lo,h,n,-rout)+rout,lo,h,n);F=sdf(c,lo,h,n,rout)-rout
    if sm: F=gaussian_filter(F,sm)
    t=sk.mesh(F,lo,h,n)
    if say: print('grid',n,'triangles',len(t.faces),'s',round(time.time()-t0))
    return t
