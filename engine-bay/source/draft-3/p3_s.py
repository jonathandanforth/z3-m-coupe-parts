"""Draft 3: pressed sheets, built by sheets3.py and sheets4.py straight on the scan; loaded here."""
from sc import *
from preg import *
import trimesh
D=os.path.dirname(os.path.abspath(__file__))+'/sheets/'
def ld(n):
    MESH[n]=trimesh.load(D+n+'.stl');return cq.importers.importStep(D+n+'.step')
@part('front-panel','Front panel over the radiator',A1,'#e8c11c','sheet steel','detailed',SN,note='Both halves scanned and evened out; ledge and spot welds from a photo of a like car.')
def _():return ld('front-panel')
@part('front-apron','Strut tower and inner fender panel, left',A1,'#e8c11c','sheet steel','detailed',SN)
def _():
    # round opening for the rubber dome under the airbox: the scan shows the dome here, level with the sheet
    import sys;sys.path.insert(0,'/home/user/w/s2');import fit31,manifold3d as M
    x,y,z=fit31.DOME;w=ld('front-apron');m=MESH['front-apron'];k=M.Manifold(M.Mesh(np.asarray(m.vertices,'f4'),np.asarray(m.faces,'u4')))
    k=k-M.Manifold.cylinder(60,20,20,128).translate((float(x),float(y),float(z-30)));p=max(k.decompose(),key=lambda q:q.volume()).to_mesh();MESH['front-apron']=trimesh.Trimesh(p.vert_properties[:,:3],p.tri_verts)
    q=w.cut(cq.Workplane('XY').circle(20).extrude(60).translate((x,y,z-30)));return cq.Workplane(obj=max(q.solids().vals(),key=lambda s:s.Volume()))
@part('front-apron-right','Strut tower and inner fender panel, right',A1,'#e8c11c','sheet steel','detailed',SN,note='The strip under the wiring and behind the air pump hoses is hidden and follows the left side.')
def _():return ld('front-apron-right')
@part('paint-plate','Paint color plate on the strut tower',A6,'#1a1a1b','aluminum','detailed',SN,pr=True)
def _():return ld('paint-plate')
@part('paint-plate-text','Lettering of the paint color plate',A6,'#cfd2d3','aluminum','detailed',SN,pr=True,note='Letters and frame stand on a thin sheet and show on top of the black plate.')
def _():return ld('paint-plate-text')
