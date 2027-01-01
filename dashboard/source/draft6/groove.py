import os; os.environ['ONLY']='nothing'
s=open('build_par.py').read(); i=s.index("fa, fs = frame_(p, vP"); exec(s[:i])
c=TopoDS_Shape(); BRepTools.Read_s(c,'out/passenger_cover.0.brep',BRep_Builder()); v0=mvol(c); print(v0/1e3,flush=True)
pl=Plane(vP,(0,1,0)); w=rnd(Polygon(pl.to(vP)),5); L=w.buffer(4.6).exterior
q=onskin(p,pl,np.array([L.interpolate(x).coords[0] for x in np.linspace(0,L.length,161)])[:-1],.35); n=len(q)//2
for r in(.66,.72,.58):
    for o in(2,4,0):
        x=pipe(np.r_[q[n-1-o::2],q[:2+o]],r); R=main(cut(c,[x])); R=max(R,key=vol) if R else None; v1=mvol(R) if R is not None else 0; print(r,o,v1/1e3,flush=True)
        if R is not None and 5<v0-v1<900 and BRepCheck_Analyzer(R).IsValid():
            BRepTools.Write_s(R,'out/passenger_cover.0.brep'); BRepMesh_IncrementalMesh(R,.25,False,.2,True); W_=StlAPI_Writer(); W_.ASCIIMode=False; W_.Write(R,'out/passenger_cover.0.stl'); print('ok'); raise SystemExit
