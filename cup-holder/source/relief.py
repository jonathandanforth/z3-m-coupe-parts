"""Cup holder lid 0.13.1: the 13.0 lid with a shallow relief, 0.3 mm clear, around the small upright tab on the insert."""
# Usage: python3 relief.py FOLDER, where FOLDER holds cupholder_lid.step and console_insert.step from interior/draft-13 on dev/drafts
import cadquery as cq, math, sys, os
D=sys.argv[1]
A=cq.importers.importStep(os.path.join(D,'cupholder_lid.step')).val(); B=cq.importers.importStep(os.path.join(D,'console_insert.step')).val()
TH=math.atan(.0393); P=cq.Plane(origin=(-43.9,1590.8,500.2),xDir=(.0045,math.cos(TH),math.sin(TH)),normal=(0,-math.sin(TH),math.cos(TH)))   # the insert's own axes
c=.3; x0,x1,y0,y1=119.1-c,121.7+c,-39.3-c,-35.3+c
k=cq.Workplane(P).center((x0+x1)/2,(y0+y1)/2).rect(x1-x0,y1-y0).extrude(7.1+c).union(cq.Workplane(P).center((x0+x1)/2,(y0+y1)/2).rect(x1-x0,y1-y0).extrude(-4)).val()
N=A.cut(k); S=N.Solids(); print('lid',N.isValid(),len(S),round(A.Volume()-N.Volume(),2),'mm3 removed')
print('overlap with insert',round(S[0].intersect(B).Volume(),3),'gap',round(S[0].distance(B),3))
w=cq.Workplane(obj=S[0]); cq.exporters.export(w,'cup-holder-lid-51168398250-51168413622.step'); cq.exporters.export(w,'cup-holder-lid-51168398250-51168413622.stl',tolerance=.01,angularTolerance=.15)
