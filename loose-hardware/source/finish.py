"""Writes the 3D page's design files, parts.csv and copies everything to the project folder."""
import csv,os,shutil,json,trimesh,numpy as np,sys
D=sys.argv[1]; O='loose-hardware'
BL,GO,ZN='#2b2c2e','#b79a52','#a9adb0'
# name,no,qty,title,color,material,made,bmw,place,replaces,measured,guessed,orientation
K=[
('slotted_knob',1,5,'Slotted locking knob',BL,'PA66','injection_mold','51468401895','right and left cargo side flaps','trim_floor_mat_lock_button; cargo_tool_flap_knobs','head 18.4 x 3.2, 24.2 long, 8 teeth a side at 1.72 pitch','slot depth, split through the teeth','flip'),
('push_rivet_sleeve',2,7,'Expanding rivet, sleeve',BL,'PA66','injection_mold','51488353567','amplifier and CD changer cover','trim_cover_rivets (sleeve)','flange 11.7, legs 7.6 across, 12.4 long','hole inside the sleeve','flip'),
('push_rivet_screw',2,5,'Expanding rivet, screw',BL,'PA66','injection_mold','51488353567','in the sleeve','trim_cover_rivets (screw)','head 8.2 x 2.6, thread 3.75, 12.6 long, pitch 1.7','cross recess, depth of the four grooves','lie'),
('storage_box_cap',3,1,'Storage box cap',BL,'ABS','injection_mold','51468401861 (molded 8 401 812)','back of the storage box panel, over the joining screws','trim_storage_box_caps (drawn 23 mm, real 26.3)','26.3 across, 18 mm recess','thickness; the two tabs are broken off and not drawn; other side not seen','up'),
('roller_cover_clip',4,1,'Roller case spring clip',ZN,'spring steel','stamp','51478410040','end cover of the cargo cover roller case','cargo_cover_case_clips','9.9 wide, about 13.5 x 14.6, bent shape','sheet 0.55 thick; the leaf behind the hook','side'),
('plate_nut_m6',5,3,'M6 nut with plate',GO,'1018 steel','stamp','07129904553 or 07129905542','storage box and amplifier brackets, likely','','plate 17.7, hex 10, M6','height of the hex part','up'),
('gold_trim_screw',6,3,'Gold trim screw with washer',GO,'1018 steel','form','07119906765 (ST4.8 x 19)','side trims, storage box, sill trim, likely','','thread 4.65, 18.3 long, pitch 1.6, head 9.7, washer 11.9','cross recess','lie'),
('sheet_metal_nut',7,1,'Sheet metal nut',GO,'spring steel','stamp','07129904150 (ST4.8)','side trims, storage box, likely','','16.8 x 10.9 x 5.6, slot 4.8 wide','sheet 0.6 thick, inside of the thread, whether the collar stands out or in','up'),
('grained_screw_cap',8,1,'Grained screw cap',BL,'ABS','injection_mold','51161949793','tailgate trim, console, dashboard','trim_tailgate_screw_caps; trim_console_screw_caps; dash_trim_screw_caps (drawn 14 mm, real 11.7)','11.7 across, 5.5 high','grain not drawn; underside not seen','up'),
('black_pan_screw',9,1,'Black screw with small washer',BL,'1018 steel','form','51181835719 (ST4.8 x 20)','storage box panels, probable','','thread 4.65, 18.9 long, head 9.0 x 3.5, washer 9.3','cross recess','lie'),
('black_washer_screw',10,1,'Black hex screw with large washer',BL,'1018 steel','form','07147129161 or 07119916949, both ST4.8 with a hex head','air ducts, lower covering or wheel arch trim, a guess','','thread 4.65, 19.8 long, washer 14.4','hex 8 across the flats, washer height','lie'),
('locknut_m6',11,3,'M6 locknut with nylon ring',GO,'1018 steel','form','','unknown','','hex 10, 8.3 high, M6','ring thickness','up'),
('short_bolt_m5',12,1,'Short bolt with washer',GO,'1018 steel','form','','unknown','','M5, about 10.5 long, hex 8, washer 11.3','length within 1 mm (photo out of focus), thread pitch 0.8','stand'),
('blunt_gold_screw',13,1,'Blunt gold screw with washer',GO,'1018 steel','form','','unknown','','thread 3.2, 11.3 long, pitch 1.4, head 7.1, washer 8.5','cross recess','lie'),
('tiny_screw',14,4,'Tiny black screw for plastic',BL,'1018 steel','form','','unknown','','thread 2.6, 7.9 long, pitch 1.42, head 5.5','cross recess','lie')]
os.makedirs(D+'/project',exist_ok=True)
asm=['partdown 3','assembly "M Coupe loose screws, clips and caps" {'];J=[];rows=[]
dens={'PA66':'(density: 1140 kg/m3)','spring steel':'(density: 7850 kg/m3)'}
for i,(n,no,q,t,c,m,mk,b,pl,rep,mea,gu,o) in enumerate(K):
    f='loose_'+n; V=trimesh.load(f'stl/{f}.stl').vertices
    R={'up':np.eye(3),'stand':np.diag([1.,-1,-1]),'flip':np.diag([1.,-1,-1]),'lie':np.array([[1,0,0],[0,0,-1],[0,1,0]],float),'side':np.array([[1,0,0],[0,0,-1],[0,1,0]],float)}[o]
    W=V@R.T; lo,hi=W.min(0),W.max(0); col,row=i%5,i//5
    p=[(col-2)*34-(lo[0]+hi[0])/2,(1-row)*34-(lo[1]+hi[1])/2,-lo[2]]
    s=lambda v:'['+', '.join(f'{a:.3f} mm' for a in v)+']'; u=lambda v:'['+', '.join(f'{a:g}' for a in v)+']'
    open(f'{D}/project/{n}.part.txt','w').write(f'''partdown 3
part "{no}. {t} (x{q})" {{
  material "{m}" {dens.get(m,'')}
  color "{c}"
  made by {mk}
  // rough: {gu}
  // Measured from the grid sheet: {mea} mm
  body = import("{f}.step")
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}
''')
    asm.append(f'  use {n} = part("{n}.part")')
    J.append(f'  joint place_{n} = fixed(world, {n}.seat, same_way: true, offset_a: place(origin: {s(p)}, z: {u(R[:,2])}, x: {u(R[:,0])}))')
    e=trimesh.load(f'stl/{f}.stl').extents
    rows.append([f,t,'Small hardware','','%s'%c,m,'detailed','1',"the owner's two photos of 2026-12-30 on the printed grid sheet; overlays in overlays/",rep,pl,'','',b,no,q,' x '.join(f'{a:.1f}' for a in e),mea,gu])
open(D+'/project/main.asm.txt','w').write('\n'.join(asm+['']+J+['}',''])) 
with open(O+'/parts.csv','w',newline='') as h:
    w=csv.writer(h);w.writerow('name,title,area,side,color,material,detail,version,source,replaces,position,catalog_folder,switch,bmw_numbers,photo_number,quantity_found,size_mm,measured_mm,guessed'.split(','));w.writerows(rows)
for s in('step','stl'):
    for k in K: shutil.copyfile(f'{s}/loose_{k[0]}.{s}',f'{O}/{s}/loose_{k[0]}.{s}')
os.makedirs(O+'/overlays',exist_ok=True)
for s in('parts.py','cam.py','fit.py','fit2.py','finish.py','straight.py','nut.py'): shutil.copyfile(s,f'{O}/source/{s}')
