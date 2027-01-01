"""Draft 4: pressed sheets, redrawn by panel4.py as clean pressings (scan for size and place only); loaded here."""
from sc import *
from preg import *
import trimesh
D=os.path.dirname(os.path.abspath(__file__))+'/sheets/'
def ld(n):
    MESH[n]=trimesh.load(D+n+'.stl');return cq.importers.importStep(D+n+'.step')
@part('front-panel','Front panel over the radiator',A1,'#e8c11c','sheet steel','detailed',SN,note='Both halves scanned and evened out; ledge and spot welds from a photo of a like car.')
def _():return ld('front-panel')
@part('front-apron','Strut tower and inner fender panel, left',A1,'#e8c11c','sheet steel','detailed',SN)
def _():return ld('front-apron')
@part('front-apron-right','Strut tower and inner fender panel, right',A1,'#e8c11c','sheet steel','detailed',SN,note='The strip under the wiring and behind the air pump hoses is hidden and follows the left side.')
def _():return ld('front-apron-right')
@part('paint-plate','Paint color plate on the strut tower',A6,'#1a1a1b','aluminum','detailed',SN,pr=True)
def _():return ld('paint-plate')
@part('paint-plate-text','Lettering of the paint color plate',A6,'#cfd2d3','aluminum','detailed',SN,pr=True,note='Letters and frame stand on a thin sheet and show on top of the black plate.')
def _():return ld('paint-plate-text')
