"""Front edge of the headliner: straight in the middle, curving back at the sides to stay behind the windshield's upper edge."""
import trimesh,numpy as np
_W=trimesh.load('m-coupe-master/body-update-2026-12-27/windshield.stl'); XJ=505.
def topedge(x):      # rearmost point of the glass at this X, and the lowest height there (inner face)
    v=np.array(_W.section([1,0,0],[min(abs(x),XJ),0,0]).vertices); v=v[v[:,1]>v[:,1].max()-3]; return v[:,1].max(),v[:,2].min()
_q=np.linspace(5,XJ,26); _e=np.polyfit(_q/500,[topedge(x)[0] for x in _q],4)
def YF(x): a=float(np.polyval(_e,abs(x)/500)); return float(6*np.logaddexp(1300.5/6,(a+20)/6))
