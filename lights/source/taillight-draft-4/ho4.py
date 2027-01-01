"""Draft 4 taillight into its own new folder; nothing existing is changed."""
import sys,os,csv,shutil,glob; sys.path.insert(0,'work/w')
import trimesh, cadquery as cq
from concurrent.futures import ProcessPoolExecutor
N='work/lights/taillight-draft-4/'; W='work/w/t4/car'; T=[]
def a(n,t,c,m,d='approximate',s='photos of 30 December with matched cameras, measured steel'): T.append((n,t,c,m,d,s))
LS='photos with matched cameras, scan of the rear for the pattern; bent to the corrected body by the car model'; LD='detailed, outline from photos'
a('lens_red','Red lens','#b3121b','PMMA',LD,LS); a('lens_clear_turn','Clear turn signal window','#e9eef0','PMMA',LD,LS); a('lens_clear_reverse','Clear reversing light window','#e9eef0','PMMA',LD,LS)
a('gasket','Gasket to the body','#1b1c1e','EPDM',LD,LS); a('gasket_strip','Edge seal strip','#1b1c1e','EPDM',LD,LS)
a('housing','Housing, back follows the measured steel','#17181a','ABS','back from photos, depth and ribs approximate'); a('back_gasket','Gasket between housing and steel, 3 mm','#1b1c1e','EPDM foam')
for k,t in (('reverse','Reversing light'),('turn','Turn signal'),('brake','Brake light'),('tail','Tail light'),('inner','Inner red field')): a('reflector_'+k,t+', bright lining of the chamber','#d7d9d8','ABS, metallized')
for k,t in (('reverse','Reversing light'),('brake','Brake light'),('turn','Turn signal'),('tail','Tail light')):
    a('socket_'+k,t+', bulb holder','#9ea3a1' if k=='brake' else '#d9cfa8','PA66','detailed, outline from photos'); a('contact_'+k,t+', holder contacts','#b8b39c','CuZn37 brass')
    a('turn_bulb_glass' if k=='turn' else f'bulb_{k}_glass',t+(', bulb, amber glass' if k=='turn' else ', bulb glass'),'#e08a1e' if k=='turn' else '#eef3f4','Glass'); a(f'bulb_{k}_base',t+', bulb base','#b8b39c','CuZn37 brass'); a(f'bulb_{k}_filament',t+', bulb filament','#8d8478','Tungsten')
a('blank_cover','Black cover of the inner lower hole, which has no bulb','#17181a','ABS',LD); a('blank_screw','Small screw of the black cover','#a9adb2','Steel, zinc plated')
a('connector_collar','Connector, lamp side','#17181a','PA66 GF30'); a('connector_pins','Connector, eight pins','#b8b39c','CuZn37 brass'); a('connector_plug','Connector, plug on the wiring','#17181a','PA66 GF30','detailed, outline from photos'); a('connector_hook','Hook above the connector','#17181a','ABS')
for k,t,c in (('gray_yellow','gray with yellow stripe','#a8a46a'),('blue_red_1','blue with red stripe, first','#2a5bb0'),('blue_red_2','blue with red stripe, second','#2a5bb0'),('blue_yellow','blue with yellow stripe','#2a5bb0'),('blue_brown','dark blue with brown stripe','#34429a'),('brown','brown','#5a3326'),('yellow','yellow, beside the reversing light','#e2a714')): a('wire_'+k,'Wire, '+t,c,'PVC on copper','colors and first 50 mm from photos')
a('wire_clip','Clip of the yellow wire','#a9adb2','Spring steel')
for i,p in ((1,'upper'),(2,'inner')): a(f'stud_{i}',f'Mounting stud, {p}','#a9adb2','Steel, zinc plated','place and length from photos'); a(f'washer_{i}',f'Black washer 17.5 mm, {p} stud','#1b1c1e','Rubber on steel','size from photos'); a(f'nut_{i}',f'Hex nut M5, {p} stud','#b8b39c','Steel, zinc plated','size from photos')
def one(n):
    n='taillight_'+n; s='work/w/t4/full/'+n+'.stl'; shutil.copy(s,f'{W}/{n}_left.stl'); m=trimesh.load(s); ok=m.is_watertight; m.apply_transform([[-1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]])
    if m.volume<0: m.invert()
    m.export(f'{W}/{n}_right.stl'); ok&=trimesh.load(f'{W}/{n}_right.stl').is_watertight; p=f'work/w/t4/step/{n}.step'; st=os.path.exists(p)
    if st: shutil.copy(p,f'{W}/{n}_left.step'); v=cq.importers.importStep(p).val().mirror('YZ'); cq.exporters.export(cq.Workplane(obj=v),f'{W}/{n}_right.step')
    return n,ok,st
if __name__=='__main__':
    have={os.path.basename(f)[10:-4] for f in glob.glob('work/w/t4/full/*.stl')}; print('diff',have^{t[0] for t in T}); os.makedirs(W,exist_ok=True)
    with ProcessPoolExecutor(4) as p: r=list(p.map(one,[t[0] for t in T]))
    print(len(r),'open',[x[0] for x in r if not x[1]],'no step',[x[0] for x in r if not x[2]])
    os.makedirs(N+'car',exist_ok=True)
    for f in os.listdir(W): shutil.copyfile(W+'/'+f,N+'car/'+f)
    w=csv.writer(open(N+'parts.csv','w')); w.writerow('name,title,lamp,side,color,material,detail,version,source,note'.split(',')); w.writerows([['taillight_'+n,t,'taillight','left with a mirrored right',c,m,d,'draft 4',s,''] for n,t,c,m,d,s in T]); print(len(T),len(os.listdir(N+'car')))
