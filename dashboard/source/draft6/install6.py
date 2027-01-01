"""Draft 6: collect the finished parts, write STL, STEP and parts.csv."""
from wcad import *
from OCP.Interface import Interface_Static
import glob,re,csv,trimesh,shutil
from OCP.STEPControl import STEPControl_Writer,STEPControl_AsIs
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.gp import gp_Trsf,gp_Vec
from OCP.TopoDS import TopoDS_Compound
D='dashboard/'; sh=lambda n:n.replace('dash_','',1) if n!='dash_body' else n
def move(s,v): t=gp_Trsf(); t.SetTranslation(gp_Vec(*map(float,v))); return BRepBuilderAPI_Transform(s,t,True).Shape()
def comp(L):
    c=TopoDS_Compound(); B=BRep_Builder(); B.MakeCompound(c); [B.Add(c,s) for s in L]; return c
def src(n):
    for d,v in(('h7',0),('g6',0),('sw6',(0,26,-4)),('h6',(0,26,-4)),('v6',0)):
        if os.path.exists(f'{d}/{n}.step'): s=rd(f'{d}/{n}.step'); return (move(s,v) if v else s),d
    for d,p in(('gb6',''),('gb6','dash_'),('cb6','')):
        L=sorted(glob.glob(f'{d}/{p}{n}.*.brep'),key=lambda f:int(f.split('.')[-2]))
        if L: return comp([rd(f) for f in L]),d
    if os.path.exists(f'c6/{n}.step'): return rd(f'c6/{n}.step'),'c6'
    if n in('driver_cover','passenger_cover') and os.path.exists(f'f6_{n}.brep'): return rd(f'f6_{n}.brep'),'f6'
    b='w6/dash_body.brep' if n=='dash_body' else f'w6/dash_{n}.brep'; assert os.path.exists(b),b
    s=rd(b); return (move(s,(0,-24,0)) if n in('clip_legs','clip_sockets') else move(s,(0,-10,-27)) if n=='instrument_plate' else s),'w6'
R=list(csv.DictReader(open(D+'parts.csv'))); K=list(R[0]); R=[r for r in R if r['name']!='dash_gauge_backing']; by={sh(r['name']):r for r in R}
COL={}; [COL.update(json.load(open(f))) for f in('c6/col.json','g6/col.json','gb6/col.json','h6/col.json','sw6/col.json','v6/col.json')]
J=json.load(open('cb6/parts.json'))
SW="photo of the console switches and of a pulled-out switch, matched camera; the owner's console scan for order and pitch"; HC='photo of a pulled-out Z3 heater panel (64 11 8 397 702), sized by its 65.2 mm knob pitch'; CL='matched photo of a 1999 M Coupe instrument cluster'
NEW=dict(cluster_display=('Odometer window','Dashboard and vents','plastic','detailed',CL),cluster_display_digits=('Odometer digits, zeros as placeholders','Dashboard and vents','light','detailed',CL),cluster_display_marks=('Odometer unit marks','Dashboard and vents','print','detailed',CL),
 heater_control_bulb_socket=('Heater panel bulb socket','Cabin details','plastic','detailed',HC),heater_control_filament=('Heater panel bulb filament (61138353797)','Cabin details','steel','detailed',HC),heater_control_label=('Heater panel label','Cabin details','paper','detailed',HC),heater_control_label_print=('Heater panel label, print (readable part)','Cabin details','print','detailed',HC),heater_control_panel=('Heater control panel (64118398898)','Cabin details','ABS','detailed',HC),
 switch_bulb_sockets=('Console switch bulb sockets','Cabin details','plastic','approximate',SW),switch_bulbs=('Console switch bulbs','Cabin details','glass','approximate',SW),switch_housings=('Console switch housings','Cabin details','ABS','detailed',SW),switch_plugs=('Console switch plugs','Cabin details','plastic','detailed',SW),switch_rear_housings=('Console switch rear housings, yellow','Cabin details','ABS','detailed',SW),switch_row=('Console switches: seat heaters, A/C and recirculation, rear defrost, ASC','Cabin details','ABS','detailed',SW),switch_springs=('Console switch springs','Cabin details','steel','detailed',SW),switch_symbols=('Console switch symbols','Cabin details','print','detailed',SW),
 vent_tabs=('Air vent direction tabs','Dashboard and vents','ABS','detailed','matched photos of 1999 M Coupe vents'),vent_wheels=('Air vent thumb wheels','Dashboard and vents','ABS','detailed','matched photos of 1999 M Coupe vents'))
AP=('shape from BMW repair manual photos; ','')
log=[]
for f in sorted(glob.glob('n6/*.stl')):
    n=os.path.basename(f)[:-4]; s,d=src(n); k=len(smap(s,TopAbs_SOLID)); m=trimesh.load(f)
    if n in by: r=by[n]
    else: t=NEW[n]; r=dict.fromkeys(K,''); r.update(name='dash_'+n,title=t[0],area=t[1],material=t[2],detail=t[3],source=t[4],stl=f'stl/{n}.stl',step=f'step/dash_{n}.step'); R.append(r); by[n]=r
    if n in COL: r['color']='#'+COL[n]
    r['solids']=str(k)
    if n not in NEW and 'overlays' not in r['source'] and d in('gb6','v6','c6','w6','f6','g6'): r['source']=r['source']+'; redrawn 2026-12-29 from photo overlays (camera matched, see ../overlay-check/views/dashboard.csv)'
    q=trimesh.Trimesh(); w=STEPControl_Writer(); Interface_Static.SetIVal_s('write.surfacecurve.mode',0); w.Transfer(s,STEPControl_AsIs); o=D+r['step']; w.Write('work/one.step'); shutil.copy('work/one.step',o); shutil.copy(f,D+r['stl'])
    BB=[]
    from OCP.Bnd import Bnd_Box; from OCP.BRepBndLib import BRepBndLib; b=Bnd_Box(); BRepBndLib.AddOptimal_s(s,b,False,False) if k<30 else BRepBndLib.Add_s(s,b); g=b.Get(); e=np.abs(np.array([g[:3],g[3:]])-m.bounds).max(); log.append((e,n,d,k)); 
with open(D+'parts.csv','w',newline='') as fo: w=csv.DictWriter(fo,K); w.writeheader(); w.writerows(R)
for p in('stl/gauge_backing.stl','step/dash_gauge_backing.step'):
    if os.path.exists(D+p): os.remove(D+p)
log.sort(reverse=True); print(len(R),'rows'); print('STEP and STL differ most:',[(round(float(e),1),n,d,k) for e,n,d,k in log[:14]])
miss=[r['name'] for r in R if not(os.path.exists(D+r['stl']) and os.path.exists(D+r['step']))]; print('missing',miss)
