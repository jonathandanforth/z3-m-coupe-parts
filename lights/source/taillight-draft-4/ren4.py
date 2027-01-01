"""render: ren.py out.png cam(x,y,z) target(x,y,z) focal W H samples lamp(H/T) [skip=a,b] [only=..]"""
import bpy,sys,glob,os,math
from mathutils import Vector
a=sys.argv[1:]; out=a[0]; C=eval(a[1]); G=eval(a[2]); foc=float(a[3]); W,H,S=map(int,a[4:7]); pre={'H':'headlight','T':'taillight','M':'side_marker','S':'side_repeater','B':'high_brake','P':'plate_light'}[a[7]]; o=dict(q.split('=',1) for q in a[8:]); skip=o.get('skip','').split(',') if 'skip' in o else []; only=o.get('only','').split(',') if 'only' in o else None
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def mat(n,col,rough=.4,metal=0,trans=0,ior=1.5,coat=0,emit=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Transmission Weight'].default_value=trans; b.inputs['IOR'].default_value=ior; b.inputs['Coat Weight'].default_value=coat; return m
MT=dict(clear=mat('clear',(.97,.98,.98),.02,0,1,1.5),red=mat('red',(.82,.008,.006),.03,0,1,1.5),black=mat('black',(.016,.016,.018),.42),gloss=mat('gloss',(.01,.01,.012),.18),chrome=mat('chrome',(.88,.88,.9),.08,1),rubber=mat('rubber',(.012,.012,.012),.75),steel=mat('steel',(.55,.55,.57),.3,1),zinc=mat('zinc',(.72,.68,.55),.35,1),glass=mat('glass',(1,1,1),0,0,1,1.45),amber=mat('amber',(1.,.52,.05),.02,0,1,1.5),grey=mat('grey',(.1,.1,.105),.5),white=mat('white',(.75,.75,.74),.35),wire=mat('wire',(.25,.2,.17),.3,1),yellow=mat('yellow',(.85,.62,.01),.25,0,0,1.5,1),satin=mat('satin',(.78,.76,.72),.42,.35),house=mat('house',(.034,.034,.036),.4),under=mat('under',(.02,.019,.018),.12),resin=mat('resin',(.9,.38,.06),.12,0,.75,1.6),dim=mat('dim',(.2,.21,.19),.4,.2),blue=mat('blue',(.03,.12,.5),.4))
def pick(n):
    if n.startswith(('side_','high_','plate_')):
        for k,v in (('lens_red','red'),('lens','clear'),('gasket','rubber'),('housing','dim' if 'marker' in n else 'satin' if 'side' in n else 'grey'),('reflector','dim' if 'marker' in n else 'satin'),('bulb_glass','amber' if 'side' in n else 'glass'),('filament','wire'),('contacts','steel'),('socket_seal','rubber'),('socket_pins','zinc'),('socket','grey'),('clip','steel'),('plug','black'),('seal','rubber'),('cap','black'),('cable','rubber'),('body','yellow'),('screw','steel'),('board','grey')):
            if k in n: return MT[v]
    if n.startswith('taillight_reflector'): return MT['white']
    if n.startswith('taillight_wire'): return MT['rubber']
    if n=='taillight_housing' or 'blank' in n or 'connector' in n or 'washer' in n: return MT['house']
    if 'socket_brake' in n: return MT['grey']
    if 'socket' in n: return MT['satin']
    if n.startswith('headlight_'):
        for k,v in (('cover_floor','under'),('cover_roof','clear'),('cover_seal','grey'),('mount_screw','steel'),('_cover','clear'),('level_cover','clear'),('beam_ring','satin'),('level_scale','black'),('level_vial','glass'),('beam_lens','clear'),('turn_lens','clear'),('bulb_seat','resin'),('plug_lock','blue'),('ball_socket','white'),('label','white'),('seat_screw','steel'),('turn_screw','steel'),('adjusting_screw','steel'),('adjusting','grey'),('side_scale','grey'),('pivot','grey'),('vent','rubber'),('wires','rubber'),('housing','house'),('plug','grey')):
            if k in n: return MT[v]
    for k,v in (('lens_red','red'),('lens','clear'),('filament','wire'),('turn_bulb_glass','amber'),('glass','glass'),('reflector','chrome'),('chamber','chrome'),('bezel','gloss'),('shield','gloss'),('bulb_low_base','grey'),('bulb_high_base','grey'),('bulb','zinc'),('clip','steel'),('seal','rubber'),('gasket','rubber'),('ring','rubber'),('nut','zinc'),('stud','zinc'),('spacer','white'),('cable','rubber'),('contact','zinc'),('socket_yellow','yellow')):
        if k in n: return MT[v]
    return MT['black']
for f in sorted(glob.glob(o.get('dir','work/w/out')+'/'+pre+'_*.stl')):
    n=os.path.basename(f)[:-4]
    if n in skip or (only and n not in only): continue
    bpy.ops.wm.stl_import(filepath=f,global_scale=.001); ob=bpy.context.object; ob.data.materials.clear(); ob.data.materials.append(pick(n))
    if not n.startswith('taillight') or 'lens' not in n:
        bpy.ops.object.shade_smooth_by_angle(angle=math.radians(22 if ('lens' in n or n in ('headlight_cover','headlight_cover_roof')) else 32))
if 'extra' in o:
    for q in o['extra'].split(','):
        f,m=q.split(':'); bpy.ops.wm.stl_import(filepath=f,global_scale=.001); ob=bpy.context.object; ob.data.materials.clear(); ob.data.materials.append(MT[m]); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(30))
C=Vector(C)/1000; G=Vector(G)/1000
cam=bpy.data.cameras.new('c'); cam.lens=foc; cam.clip_start=.01; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); co.location=C; co.rotation_euler=(G-C).to_track_quat('-Z','Y').to_euler(); sc.camera=co
if 'up' in o:
    from mathutils import Matrix
    f=(G-C).normalized(); u=Vector(eval(o['up'])); rr=f.cross(u).normalized(); u=rr.cross(f); co.matrix_world=Matrix(((rr.x,u.x,-f.x,C.x),(rr.y,u.y,-f.y,C.y),(rr.z,u.z,-f.z,C.z),(0,0,0,1)))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']
tc=nt.nodes.new('ShaderNodeTexCoord'); sep=nt.nodes.new('ShaderNodeSeparateXYZ'); rp=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'],sep.inputs[0]); nt.links.new(sep.outputs['Z'],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0]); e=rp.color_ramp.elements; e[0].position=0; e[0].color=(.13,.13,.13,1); e[1].position=.55; e[1].color=(.85,.9,1,1); k=e.new(.02); k.color=(.42,.42,.42,1); bg.inputs[1].default_value=float(o.get('sky','.8'))
d=(C-G).normalized()
def area(p,s,pw):
    l=bpy.data.lights.new('a','AREA'); l.size=s; l.energy=pw; q=bpy.data.objects.new('a',l); sc.collection.objects.link(q); q.location=p; q.rotation_euler=(G-q.location).to_track_quat('-Z','Y').to_euler(); q.visible_glossy='soft' not in o; q.visible_transmission='soft' not in o
side=d.cross(Vector((0,0,1))).normalized()
area(G+d*.9+side*.8+Vector((0,0,1.0)),.5,float(o.get('key','14'))); area(G+d*.7-side*1.1+Vector((0,0,.3)),.8,5)
sc.render.engine='CYCLES'; sc.cycles.samples=S; sc.cycles.use_denoising=True; sc.cycles.max_bounces=16; sc.cycles.transmission_bounces=14; sc.cycles.glossy_bounces=8; sc.cycles.caustics_refractive=True; sc.cycles.sample_clamp_indirect=4
sc.render.resolution_x=W; sc.render.resolution_y=H; sc.view_settings.view_transform='AgX' if 'agx' in o else 'Standard'; sc.render.filepath=out; sc.render.image_settings.file_format='JPEG' if out.endswith('jpg') else 'PNG'; bpy.ops.render.render(write_still=True)
