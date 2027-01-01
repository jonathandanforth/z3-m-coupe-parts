"""Puts every part in the car's shared axes: one closed STL and one STEP solid each, plus parts.csv."""
import cadquery as cq,math,csv,os,trimesh,sys,parts as p,parts2 as q
O='/home/user/w/deliver2/car/'; os.makedirs(O,exist_ok=True)
def mat(xd,yd,zd,o): # local x,y,z directions and origin, in car axes
    return cq.Location(cq.Plane(origin=o,xDir=xd,normal=zd))
c,s=math.cos(math.radians(22)),math.sin(math.radians(22))
L={'vent':mat((-1,0,0),0,(0,1,0),(632,3046,347)),'spk':mat((0,-1,0),0,(-1,0,0),(682,1106,768)),'strip':mat((1,0,0),0,(0,0,1),(676,1010,318)),
'sup':mat((0,1,0),0,(1,0,0),(686,-500,455)),'plate':mat((1,0,0),0,(0,-1,0),(-278,-794,315)),'col':mat((-1,0,0),0,(0,s,-c),(370,1080,745)),'tray':mat((-1,0,0),0,(0,0,1),(130,2950,532))}
PH="the owner's photos of the loose parts, scaled from the floor tiles (310 mm, set from the door triangle), about 4%"
R=[ # name,title,fn,loc,mirror,area,catalog folder,replaces,position note
('trim_cabin_air_outlet','Cabin air outlet',p.vent,'vent',True,'Rear body','cabin-air-outlet','cabin_air_outlet','master position'),
('trim_cabin_air_outlet_flap_upper','Cabin air outlet flap, upper',p.vent_flap,'fu',True,'Rear body','cabin-air-outlet','cabin_air_outlet_flap_1','with the outlet'),
('trim_cabin_air_outlet_flap_lower','Cabin air outlet flap, lower',p.vent_flap,'fl',True,'Rear body','cabin-air-outlet','cabin_air_outlet_flap_2','with the outlet'),
('trim_sill_inner_strip','Inner sill strip',p.strip,'strip',True,'Doors, sills and roof','sill-inner-strip','sill_inner_strip','master position'),
('trim_front_bumper_side_support','Front bumper side support',p.support,'sup',True,'Exterior trim','front-bumper-side-support','the front bumper side support','approximate, 5 cm or more'),
('trim_front_plate_base','Front plate base',p.plate,'plate',False,'Exterior trim','plate-base-front','the front plate base','on the bumper face, height approximate'),
('trim_steering_column_cover_lower','Steering column cover, lower',q.column,'col',False,'Interior','steering-column-cover-lower','','approximate, follows the steering shaft angle'),
('trim_tool_tray_deck','Tool tray, tool deck',q.tray_deck,'tray',False,'Trunk rear and floor','tool-tray','the tool tray','approximate, side of trunk not confirmed'),
('trim_tool_tray_side','Tool tray, side panel',q.tray_wing,'tray',False,'Trunk rear and floor','tool-tray','the tool tray','approximate, side of trunk not confirmed'),
('trim_tool_tray_well','Tool tray, jack well',q.tray_basin,'tray',False,'Trunk rear and floor','tool-tray','the tool tray','approximate, side of trunk not confirmed')]
T=p.TILE
# the parts shrank about their own corners: slide each back so its middle (or its mounting face) stays where it was in draft 1
KEEP={'vent':((512.0,639.0),None,(340.0,459.0)),'strip':((634.0,706.0),(1010.0,1698.0),315.),'sup':(None,(-466.0,-350.0),(344.0,458.0)),'plate':((-278.0,278.0),None,(315.0,475.0)),'col':((241.0,457.0),1080.,(672.0,792.0)),'tray':((-394.0,130.0),(2379.0,2962.0),467.)}
FN={'vent':[p.vent],'strip':[p.strip],'sup':[p.support],'plate':[p.plate],'col':[q.column],'tray':[q.tray_deck,q.tray_wing,q.tray_basin]}
for k,(kx,ky,kz) in KEEP.items():
    b=[f().val().moved(L[k]).BoundingBox() for f in FN[k]]; mn=[min(getattr(i,a) for i in b) for a in('xmin','ymin','zmin')]; mx=[max(getattr(i,a) for i in b) for a in('xmax','ymax','zmax')]
    d=[0 if w is None else (w-lo if not isinstance(w,tuple) else sum(w)/2-(lo+hi)/2) for w,lo,hi in zip((kx,ky,kz),mn,mx)]
    L[k]=cq.Location(cq.Vector(*d))*L[k]
L['fu']=L['vent']*cq.Location(cq.Vector(2.9*T,58*T,-25.1*T),cq.Vector(1,0,0),0); L['fl']=L['vent']*cq.Location(cq.Vector(2.9*T,9.5*T,-25.1*T),cq.Vector(1,0,0),0)
if __name__=='__main__':
    rows=[]
    for n,t,f,l,mi,ar,cat,rep,pos in R:
        sh=f().val().moved(L[l]); 
        for side in(('left','right') if mi else('one',)):
            x=sh if side!='right' else sh.mirror('YZ'); nm=n+('' if side=='one' else '_'+side); w=cq.Workplane(x)
            if side!='right':
                cq.exporters.export(w,O+nm+'.step')
            tol=.12
            while True:
                cq.exporters.export(w,O+nm+'.stl',tolerance=tol,angularTolerance=.35); m=trimesh.load(O+nm+'.stl')
                if len(m.faces)<20000 or tol>1: break
                tol*=1.7
            if side=='right': cq.exporters.export(w,O+nm+'.step')
            print(nm,len(m.faces),m.is_watertight,m.bounds.round(0).tolist(),flush=True)
        rows.append(dict(name=n,title=t,area=ar,side='left with a mirrored right' if mi else 'one',color='#3a3c40',material='ASA' if 'flap' not in n else 'TPU',detail='detailed',version='draft 2',source=PH,replaces=rep,position=pos,catalog_folder=cat))
    w=csv.DictWriter(open(O+'../parts.csv','w'),list(rows[0]));w.writeheader();w.writerows(rows)
