"""exhaust manifold gaskets: two thin steel sheets with the outline, ports and stud holes of the manifold flanges, beads round the ports"""
import sys;sys.path[:0]=['project/w/cad3/sheets','work']
import numpy as np,trimesh,manifold3d as M
from ef2 import *
from sdfkit import man,unman
q0,q1=-100.05,-101.35;out=[]
for n in('front','rear'):
    m=trimesh.load(f'work/lo_exhaust-manifold-{n}.stl');R=np.array([[1.,0,0],[0,0,1],[0,-1,0]])      # (u,q,h) -> (u,h,-q)
    P=man(trimesh.Trimesh(m.vertices@R.T,m.faces));cs=P.slice(104.);print(n,'contours',[ (len(c),round(M.CrossSection([c]).area())) for c in cs.to_polygons()])
    CS=M.CrossSection;FR=M.FillRule.EvenOdd if hasattr(M,'FillRule') else None
    def one(c):
        c=np.asarray(c,float);x,y=c.T;ar=.5*np.sum(x*np.roll(y,-1)-y*np.roll(x,-1));return abs(ar),(c if ar>0 else c[::-1])
    A=sorted([one(c) for c in cs.to_polygons()],key=lambda t:-t[0]);print([round(a) for a,_ in A]);outer=[c for a,c in A if a>2500];hl=[c for a,c in A if a<=2500]
    o=CS()
    for c in outer:o=o+CS([c])
    ce=[c.mean(0) for c in outer];xs=[c[0] for c in ce];ym=np.mean([c[1] for c in ce]);o=o+CS.square((max(xs)-min(xs),15.)).translate((min(xs),ym-7.5));o=o.offset(-.5,M.JoinType.Round).offset(4.,M.JoinType.Round).offset(-3.8,M.JoinType.Round)
    H_=CS();big_=CS()
    for c in hl:H_=H_+CS([c])
    for a,c in A:
        if 300<a<=2500:big_=big_+CS([c])
    s=(o-H_.offset(.5,M.JoinType.Round)).simplify(.03)
    g=s.extrude(.7).translate((0,0,100.35));bd=(big_.offset(4.2,M.JoinType.Round)-big_.offset(2.4,M.JoinType.Round))^s;g=g+bd.simplify(.03).extrude(1.3).translate((0,0,100.05));out.append(g);print(n,'vol',round(g.volume()/1e3,2),'pieces',len(g.decompose()))
t=trimesh.util.concatenate([unman(g) for g in out]);v=t.vertices@R;t=trimesh.Trimesh(W(v[:,0],v[:,1],v[:,2]) if 0 else np.array(O)+v@np.array([Fw,Q,H]),t.faces);t.invert() if t.volume<0 else None
print(t.is_watertight,len(t.faces),t.bounds.round().tolist());[t.export(f) for f in('work/n45/exhaust-gaskets.stl','work/n45/fine/exhaust-gaskets.stl')]
