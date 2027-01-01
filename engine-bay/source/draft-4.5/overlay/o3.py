from ortho import *
m=trimesh.load('project/w/d3/stl/timing-cover.stl');b=trimesh.load('project/w/d3/stl/timing-cover-bolts.stl')
D=(F+UE)/2**.5;SV=(UE-F)/2**.5
im,rt,up=view('',D,SV,O+LE*-65+SV*15+D*100,175,95,5,meshes=[(m,'#66686c'),(b,'#c9c0a6')],tex=False);gridon(im,175,95,5,-65,15).save('work/web/om2.png')
im,rt,up=view('',-UE,F,O+LE*-65+F*30-UE*50,175,95,5,meshes=[(m,'#66686c')],tex=False);im.save('work/web/om3.png')
