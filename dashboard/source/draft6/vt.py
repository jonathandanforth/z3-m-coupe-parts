import re,time
src=open('build_src.py').read(); i1=src.index('# ---------- main pad'); i2=src.index("SVD=["); i3=src.index("def outplane"); i4=src.index('# ---------- louvred vents'); i5=src.index('# ---------- defroster')
pre=src[:i1].replace("dS,pS=layer","dS,pS=None,None#").replace("; dA,pA=layer","#")
exec(pre); G=1.2; dA=pA=None
exec(src[i2:i3]); vD,vP=px(d,SVD),px(p,SVP)
def put(n,t,s,col,pair=False,src='',keep=.02):
    q=main(s,keep); print(n,len(q),[round(vol(x)/1e3,1) for x in q],[BRepCheck_Analyzer(x).IsValid() for x in q],round(time.time()-T0_,1),flush=True)
    for i,x in enumerate(q): BRepMesh_IncrementalMesh(x,.15,False,.2,True); w=StlAPI_Writer(); w.ASCIIMode=False; w.Write(x,f'vt/{n}.{i}.stl')
import os; os.makedirs('vt',exist_ok=True); [os.remove('vt/'+f) for f in os.listdir('vt')]
exec(src[i4:i5])

print('inn',np.array(inn.exterior.coords).round(1)[::6].tolist(),inn.bounds,'wD',wD.bounds,cutx,sgn,plD.u,plD.n)
