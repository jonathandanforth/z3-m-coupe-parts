"""The two airboxes, taken from their own finished models and placed on the car's air meter, dome, tab and duct."""
import sys;sys.path.insert(0,'/tmp')
from lib import *
from preg import *
from parts_scan import A2,A6
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
G='/home/user/w/growl/growl-airbox/cad/'
def mv(w,R,t):
    T=gp_Trsf();T.SetValues(*[float(x) for i in range(3) for x in(*R[i],t[i])]);return cq.Workplane(obj=cq.Shape.cast(BRepBuilderAPI_Transform(w.val().wrapped,T,True).Shape()))
GT=np.load('growl_place.npz');CAR=np.array([371,-207.5,468.5])
for n,ti in dict(tub='lower half',lid='lid',horn='inlet horn',runner='inlet runner (swappable)',outlet='outlet adapter',leg='leg to the rubber dome',bracket='side bracket').items():
    @part('growl-'+n,'Growl airbox, '+ti,A2,'#3a3d42' if n not in('runner',) else '#e8c11c','ASA','detailed','growl airbox design, placed on the scanned mounts',group='airbox: growl',pr=True)
    def _(n=n):return mv(cq.importers.importStep(G+n+'.step'),np.eye(3),CAR)  # the STEP files are already in the airbox's own assembly axes
B=np.load('/home/user/w/box.npz');M0=np.array([[0,-1,0],[1,0,0],[0,0,1.]]);RO=B['R']@M0;TO=B['R']@np.array([0,0,183.])+B['t']
@__import__('functools').lru_cache(None)
def oem():
    import oemread;return oemread.out
for i,(n,nm,ti,c,mt,lv) in enumerate([('front-half','Front half','front half','#232427','plastic','detailed'),('back-half','Back half','back half','#232427','plastic','detailed'),('inlet-tube','Inlet tube','inlet tube inside','#1b1c1e','plastic','detailed'),('outlet-trumpet','Outlet trumpet','outlet trumpet inside','#1b1c1e','plastic','detailed'),('sensor-socket','Air sensor socket','socket for the air meter','#232427','plastic','detailed'),('resonator','Resonator arm','resonator arm','#232427','plastic','detailed'),('leg','Leg to','leg to the rubber dome','#232427','plastic','detailed'),('filter-cover','Filter cover','filter cover','#1f2022','plastic','detailed'),('panel-filter','Panel air filter','panel filter','#d8d2bd','paper and rubber','detailed'),('seal-ring','Sensor seal','seal ring','#111213','rubber','detailed'),('rubber-mount','Rubber mount','rubber mount','#111213','rubber','detailed'),('clip-1','Spring clip','spring clip 1',"#c9cbc8",'steel','detailed'),('clip-2','Spring clip','spring clip 2',"#c9cbc8",'steel','detailed')]):
    @part('stock-airbox-'+n,'Stock airbox, '+ti,A2,c,mt,lv,'stock airbox model from its own scan, placed on the scanned mounts',group='airbox: stock',pr=mt=='plastic')
    def _(nm=nm,n=n):
        k=[x for a,x in oem() if a.startswith(nm)];x=k[1] if n=='clip-2' else k[0];return mv(cq.Workplane(obj=x.Solids()[0]),RO,TO)
