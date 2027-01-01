import numpy as np, trimesh, flapsurf as F, flapbuild as FB, sys, cv2, vtk, os
def quick(which): # coarse mesh straight from the block grid
    c=FB.cellset(which); fs={}
    for i,j,k in c:
        for key in(('v',i,j,k),('v',i+1,j,k),('t',j,i,k),('t',j+1,i,k),('d',k,i,j),('d',k+1,i,j)): fs[key]=fs.get(key,0)+1
    M=[]
    for (ax,q,a,b),n in fs.items():
        if n!=1: continue
        lv=lambda i:np.linspace(FB.V[i],FB.V[i+1],FB.NV[i]); lt=lambda j:np.linspace(j,j+1,FB.NT[j]); ld=lambda k:np.array([FB.D[k],FB.D[k+1]])
        if ax=='v': A,B=np.meshgrid(lt(a),ld(b),indexing='ij'); X=F.P(np.full(A.shape,float(FB.V[q])),A,B)
        elif ax=='t': A,B=np.meshgrid(lv(a),ld(b),indexing='ij'); X=F.P(A,np.full(A.shape,float(q)),B)
        else: A,B=np.meshgrid(lv(a),lt(b),indexing='ij'); X=F.P(A,B,np.full(A.shape,float(FB.D[q])))
        r,s=A.shape; I=np.arange(r*s).reshape(r,s); t=np.r_[np.c_[I[:-1,:-1].ravel(),I[1:,:-1].ravel(),I[1:,1:].ravel()],np.c_[I[:-1,:-1].ravel(),I[1:,1:].ravel(),I[:-1,1:].ravel()]]; M.append(trimesh.Trimesh(X.reshape(-1,3),t,process=False))
    return trimesh.util.concatenate(M)
def render(meshes,cam,W,H,k,out,light=None):
    r=vtk.vtkRenderer(); r.SetBackground(.55,.55,.57)
    for m,col in meshes:
        m.export('work/_v.stl'); g=vtk.vtkSTLReader(); g.SetFileName('work/_v.stl'); N=vtk.vtkPolyDataNormals(); N.SetInputConnection(g.GetOutputPort()); N.SetFeatureAngle(25); N.Update(); mp=vtk.vtkPolyDataMapper(); mp.SetInputData(N.GetOutput()); a=vtk.vtkActor(); a.SetMapper(mp); q=a.GetProperty(); q.SetColor(*col); q.SetAmbient(.18); q.SetSpecular(.35); q.SetSpecularPower(14); r.AddActor(a)
    w=vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetMultiSamples(8); w.AddRenderer(r); w.SetSize(int(W*k),int(H*k)); c=r.GetActiveCamera(); R=np.array(cam['R']); C=np.array(cam['C'],float); f=cam['f']*k
    c.SetPosition(*C); c.SetFocalPoint(*(C+R[2])); c.SetViewUp(*(-R[1])); c.SetViewAngle(np.degrees(2*np.arctan(H*k/2/f))); c.SetWindowCenter(-2*(cam['cx']-W/2)/W,2*(cam['cy']-H/2)/H); c.SetClippingRange(15,4000)
    l=vtk.vtkLight(); l.SetLightTypeToHeadlight(); l.SetIntensity(.6); r.AddLight(l); l=vtk.vtkLight(); l.SetLightTypeToSceneLight(); l.SetPosition(*(light if light is not None else C+[300,500,600])); l.SetFocalPoint(*(C+R[2]*400)); l.SetIntensity(.6); r.AddLight(l)
    w.Render(); i=vtk.vtkWindowToImageFilter(); i.SetInput(w); i.Update(); o=vtk.vtkPNGWriter(); o.SetFileName(out); o.SetInputConnection(i.GetOutputPort()); o.Write()
def toraw(X): return np.c_[(X[:,0]+F.TB)/F.SC-6.3,X[:,1]/F.SC,X[:,2]/F.SC+F.W0]
if __name__=='__main__':
    import read6 as R6
    I,C=quick('insert'),quick('carpet'); I.export('work/qi.stl'); C.export('work/qc.stl')
    for m in(I,C): m.vertices=R6.f(toraw(m.vertices))
    k=.5
    for n,ph in((0,'0955'),(1,'0956'),(2,'0957')):
        render([(I,(.33,.33,.36)),(C,(.24,.25,.30))],R6.cs[n],1449,2576,k,f'work/fv{ph}.png'); a=cv2.imread(f'project/w/ph/{ph}o.png'); a=cv2.convertScaleAbs(cv2.resize(a,None,fx=k,fy=k,interpolation=3),alpha=1.35,beta=15); b=cv2.imread(f'work/fv{ph}.png'); e=cv2.Canny(cv2.GaussianBlur(b,(3,3),0),25,60); o=a.copy(); o[e>0]=(255,0,255); cv2.imwrite(f'work/fo{ph}.png',np.hstack([a,b,o]))
