"""rb.py photo out samples : left parts mirrored into the owner's photo camera"""
import bpy,sys,glob,os,math,json
from mathutils import Vector,Matrix
n,out,S=sys.argv[1],sys.argv[2],int(sys.argv[3]); sc=(bpy.ops.wm.read_factory_settings(use_empty=True),bpy.context.scene)[1]
def mat(nm,c,r=.45,m=0,sss=0):
    q=bpy.data.materials.new(nm); q.use_nodes=True; b=q.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m; b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Scale'].default_value=.002; return q
Y=mat('y',(.8,.58,.06),.3); BL=mat('b',(.014,.014,.016),.5); MK=mat('m',(.72,.62,.38),.4,0,.4); GR=mat('g',(.42,.45,.44),.5); ZN=mat('z',(.5,.47,.4),.35,.8); BR=mat('br',(.11,.05,.03),.4); BU=mat('bu',(.03,.1,.45),.4); GY=mat('gy',(.5,.48,.2),.4); YW=mat('yw',(.85,.5,.01),.35); RB=mat('rb',(.02,.02,.02),.8); WH=mat('wh',(.8,.8,.8),.2)
def pick(k):
    for a,v in (('tail_panel',Y),('socket_brake',GR),('socket',MK),('contact',ZN),('stud',ZN),('nut',ZN),('washer',RB),('blank_screw',ZN),('blank',BL),('connector_pins',ZN),('connector',BL),('wire_gray',GY),('wire_brown',BR),('wire_yellow',YW),('wire_clip',ZN),('wire',BU),('gasket',RB),('housing',BL),('glass',WH),('bulb',ZN)):
        if a in k: return v
    return BL
SRC='work/m-coupe-master/for-other-threads-2027-01-01/taillight/'
for f in [SRC+'tail_panel.stl']+sorted(glob.glob('work/w/t4/out/*.stl')):
    bpy.ops.wm.stl_import(filepath=f,global_scale=.001); o=bpy.context.object; k=os.path.basename(f); o.data.materials.clear(); o.data.materials.append(pick(k))
    if 'tail_panel' not in k: o.data.transform(Matrix.Scale(-1,4,Vector((1,0,0)))); o.data.flip_normals()
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(30))
c=json.load(open('work/overlay-check/cameras/right-rear-corner-3.json'))['cameras'][n]; R=Matrix(c['R']); M=R.transposed()@Matrix(((1,0,0),(0,-1,0),(0,0,-1)))
cam=bpy.data.cameras.new('c'); cam.sensor_width=36; cam.lens=c['f']/2576*36; cam.clip_start=.005; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); co.matrix_world=Matrix.Translation(Vector(c['C'])/1000)@M.to_4x4(); sc.camera=co
l=bpy.data.lights.new('l','AREA'); l.energy=.5; l.size=.02; lo=bpy.data.objects.new('l',l); sc.collection.objects.link(lo); lo.matrix_world=co.matrix_world@Matrix.Translation(Vector((-.02,.03,.01)))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.12
sc.render.engine='CYCLES'; sc.cycles.samples=S; sc.cycles.use_denoising=True; sc.render.resolution_x=1717; sc.render.resolution_y=966; sc.view_settings.view_transform='Standard'; sc.render.filepath=out; bpy.ops.render.render(write_still=True)
