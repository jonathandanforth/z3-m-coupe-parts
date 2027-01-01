"""Door sill set of draft 13.4: the scan of 29 December had put it 24 mm too far forward, and the strip 62 mm too short. Two photos through the open doors of a 1997 M Coupe (cameras solved on the body, read by the master thread) give the strip's ends at Y 992 and 1785 and the middle of the M field at Y 1388.
Cross-sections are unchanged (scan and eight photos of a loose pair); only the length along the car is drawn out evenly."""
import sys; sys.path.insert(0,'work/w/build')
import re,numpy as np
from surfmesh import fmesh
D='work/w/c13/new/'; val=lambda s:s.is_valid if isinstance(s.is_valid,bool) else s.is_valid(); DX,DZ=-3.,3.; which=sys.argv[1]
src=open('work/w/build/sill.py').read()
K=793/731.; M=lambda y:992+(y-1022)*K if y<1757 else 992+(1757-1022)*K+(y-1757)
src=src.replace("SH=(5.7,-53.5,-34.)",f"SH=({5.7+DX},0.,{-34.+DZ}); K_=793/731.\ndef M_(y):\n    y=np.asarray(y,float); return np.where(y<1757,992+(y-1022)*K_,992+735*K_+y-1757)")
src=src.replace("G=np.array([prof(s) for s in ST]); ","G=np.array([prof(s) for s in ST]); G[:,:,1]=M_(G[:,:,1])")
src=src.replace("c=np.array([677.4,1775.3,381.])","c=np.array([677.4,float(M_(1775.3)),381.])").replace("for a,b in seg: R+=","for a,b in [tuple(map(float,M_(q))) for q in seg]: R+=").replace("ym=(a+b)/2; R+=","w_=(b-a)/2; ym=float(M_((a+b)/2)); a,b=ym-w_,ym+w_; R+=")
src=src.replace("for y,x in((1241,719.7),(1455.7,717.3)): R+=","for y,x in((float(M_(1241)),719.7),(float(M_(1455.7)),717.3)): R+=").replace("in((1481,1517,12),(1645,1682,12))","in((float(M_(1481)),float(M_(1481))+36,12),(float(M_(1645)),float(M_(1645))+37,12))")
src=src.replace("for y,x,r in((1379.9,727.5,4.6),(1357.,711.,4.4)): R.append(Pos(x,y,","for y,x,r in((1379.9,727.5,4.6),(1357.,711.,4.4)): R.append(Pos(x,y+O_,").replace("s=s+rib(x0,x1,y0,y1,.4)","s=s+rib(x0,x1,y0+O_,y1+O_,.4)").replace("Plane(origin=(x,y,zu+.2)","Plane(origin=(x,y+O_,zu+.2)").replace("    R=[]\n","    R=[]; O_=float(M_(1373.))-1373.\n",1)
src=src.replace("bx(701,715,1857.6,1864,404,413)-bx(704,712,1860.4,1865,402,414)","Pos(0,float(M_(1857.))-1857.,0)*(bx(701,715,1857.6,1864,404,413)-bx(704,712,1860.4,1865,402,414))").replace("if y>1753: break","if y>float(M_(1753)): break")
src=src.replace("1753,","float(M_(1753)),").replace("(1500,float(M_(1753)),","(1500,1753,")
def out(n,S):
    from build123d import Compound,export_step
    S=S if isinstance(S,list) else [S]; c=S[0] if len(S)==1 else Compound(children=S); export_step(c,D+n+'.step'); m=fmesh(c,.05,.3); m.merge_vertices(digits_vertex=5); m.export(D+n+'.stl'); print(n,len(S),[val(s) for s in S][:3],len(c.faces()),'faces closed',m.is_watertight,m.bounds.round(1).tolist(),round(m.volume),flush=True)
if which=='tread':
    ns={}; exec(compile(src,'sill','exec'),ns); ns['parts'](lambda n,t,a,q,*r,**k:out(n,q),'x')
else:
    from base import *
    Q=[(631.4,190.4),(631.4,194.6),(633.4,196.2),(636.8,200.6),(641.4,220),(645.8,240),(648.2,255),(648.8,290),(650.4,310),(654.4,309.6),(652.8,290),(652.2,254.6),(649.7,239),(645.3,219),(640.4,198),(637,190.4)]
    X=lambda x,z:x+DX*min(1,max(0,(z-196)/50.)); Zf=lambda z:z+DZ*min(1,max(0,(z-196)/50.))
    out('sill_carpet',one(polyloft([[(X(x,z),y,Zf(z)) for x,z in Q] for y in(977,1300,1803)])))
    q_=[(648,308),(649.2,314),(651.4,322),(656,335),(662,349),(665,353.6),(668.6,357),(672,358.8),(675,359.5),(684,359.5),(687,358.4),(688.2,356),(688.4,344)]
    from ccad import *
    def ofs(P,t): P=np.array(P,float); d=np.gradient(P,axis=0); n=np.c_[d[:,1],-d[:,0]]; n/=np.linalg.norm(n,axis=1)[:,None]; return P+n*t
    i_=ofs(q_,2.2); a=Edge.make_spline([Vector(x,976.6,z) for x,z in q_]); b=Edge.make_spline([Vector(float(x),976.6,float(z)) for x,z in i_[::-1]]); w=Wire([a,Edge.make_line(a@1,b@0),b,Edge.make_line(b@1,a@0)]); st=Solid.extrude(Face(w),Vector(0,1626-976.6,0)); st=st if st.volume>0 else -st
    for y in(1032,1172,1312,1452,1582): st=st+(bx(659,661.4,y-9,y+9,318,346)&prx([(900,300),(1700,300),(1700,345),(900,345)],655,665))
    out('sill_inner_trim',Pos(DX,0,DZ)*max(st.solids(),key=lambda s:s.volume))
    import silltext as TX
    TX.XS+=DX; TX.ZS+=DZ; TX.YC=1386.; XS,ZS=TX.XS,TX.ZS
    out('door_sill_insert',Pos(XS,1388.5,ZS-.83)*extrude(RectangleRounded(23.2,793,1.2),.83))
    def tp(sg): n=np.array([.14,0,.99]); n/=np.linalg.norm(n); return Plane(origin=(sg*(752.9+DX),1355.2+27.2,287.1+DZ-(752.9-747.3)*.14-.02),x_dir=(0,sg,0),z_dir=(sg*n[0],0,n[2])).location
    for sfx,sg in(('',1),('_right',-1)):
        f=TX.strip_plane(sg,TX.YC); out('door_sill_lines'+sfx,[f*s for s in TX.lines(sg,992.,1785.)])
        for k,v in TX.mmark().items(): out('door_sill_m_'+k+sfx,[f*s for s in v])
        out('door_sill_script'+sfx,[tp(sg)*s for s in TX.coupe()])
