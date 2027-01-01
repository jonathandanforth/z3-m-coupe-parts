from wcad import *
s=rd('dashboard/step/dash_passenger_cover.step'); q=BRepBuilderAPI_NurbsConvert(s,True).Shape()
e=TopoDS.Edge_s(smap(q,TopAbs_EDGE)[18])
for f in smap(q,TopAbs_FACE):
    f=TopoDS.Face_s(f)
    if any(x.IsSame(e) for x in smap(f,TopAbs_EDGE)):
        S=BRep_Tool.Surface_s(f); ku=[S.UKnot(i) for i in range(1,S.NbUKnots()+1)]; kv=[S.VKnot(i) for i in range(1,S.NbVKnots()+1)]
        print('deg',S.UDegree(),S.VDegree(),'poles',S.NbUPoles(),S.NbVPoles(),'knots',len(ku),len(kv),'per',S.IsUPeriodic(),S.IsVPeriodic(),'rat',S.IsURational(),S.IsVRational(),np.round(ku[:4],4),np.round(ku[-3:],4),np.round(kv[:4],4),np.round(kv[-3:],4))
        p=BRep_Tool.CurveOnSurface_s(e,f,0.,0.); print([ (round(p.Value(t).X(),4),round(p.Value(t).Y(),4)) for t in(0,.33,.66,1)])
        for v in np.linspace(kv[0],kv[-1],5): print([[round(c) for c in xyz(S.Value(u,v))] for u in np.linspace(ku[0],ku[-1],5)])
print('refine'); 
a=np.array(xyz(S.Value(.3,-300.)))
S.IncreaseDegree(7,3); print(np.linalg.norm(a-xyz(S.Value(.3,-300.))),S.NbUPoles(),S.NbVPoles())
sv=np.linspace(kv[0],kv[-1],7); addk(ku,lambda t:np.array([xyz(S.Value(t,float(v))) for v in sv]),14.,lambda A,M:S.InsertUKnots(A,M,1e-9,False)); print(np.linalg.norm(a-xyz(S.Value(.3,-300.))),S.NbUPoles(),S.NbVPoles())
su=np.linspace(0,1,7); addk(kv,lambda t:np.array([xyz(S.Value(float(u),t)) for u in su]),14.,lambda A,M:S.InsertVKnots(A,M,1e-9,False)); print(np.linalg.norm(a-xyz(S.Value(.3,-300.))),S.NbUPoles(),S.NbVPoles())
P=np.array([[xyz(S.Pole(i,j)) for j in range(1,S.NbVPoles()+1)] for i in range(1,S.NbUPoles()+1)]); print(np.linalg.norm(np.diff(P,axis=0),axis=2).max(),np.linalg.norm(np.diff(P,axis=1),axis=2).max())
import ffd,sys,pickle; sys.modules['__main__'].Lat=ffd.Lat; L=pickle.load(open('ffd.pkl','rb')); b=L(a[None])[0]
W=L(P.reshape(-1,3)).reshape(P.shape)
for i in range(P.shape[0]):
    for j in range(P.shape[1]): S.SetPole(i+1,j+1,gp_Pnt(*map(float,W[i,j])))
print('after warp',b,xyz(S.Value(.3,-300.)))
