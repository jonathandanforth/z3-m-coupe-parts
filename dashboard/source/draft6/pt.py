import re,time
src=open('build_src.py').read(); i=src.index("OD=outline(d,1,stalk)"); src=src[:i]
j=src.index("def pipe(P,r)"); k=src.index("def onskin",j)
NEW='''def pipe(P,r):   # round bead along points: skinned through circles square to the path
    P=np.asarray(P,float); P=P[np.r_[True,np.linalg.norm(np.diff(P,axis=0),axis=1)>.4]]; T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]
    u=np.cross(T[0],[0,0,1.] if abs(T[0][2])<.8 else [1.,0,0]); t=BRepOffsetAPI_ThruSections(True,False,1e-4); t.CheckCompatibility(False)
    for q,d_ in zip(P,T):
        u=u-d_*(u@d_); u/=np.linalg.norm(u); t.AddWire(BRepBuilderAPI_MakeWire(BRepBuilderAPI_MakeEdge(gp_Circ(gp_Ax2(P3(q),gp_Dir(*map(float,d_)),gp_Dir(*map(float,u))),r)).Edge()).Wire())
    t.Build(); return pos(t.Shape())
'''
src=src[:j]+NEW+src[k:]
if __name__=='__main__':
    exec(src.replace("def put(n,","def put(*a,**k): return\ndef put_(n,"))
    for g,P,rl in((d,vD,(-92,25)),(p,vP,(-36,74))):
        a,b=frame_(g,P,rl)
        for x in a+b: print(round(vol(x)),BRepCheck_Analyzer(x).IsValid(),end=' ')
