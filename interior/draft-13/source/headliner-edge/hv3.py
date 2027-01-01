from hv import *
N=lambda n:trimesh.load('new/'+n+'.stl')
e=N('headliner_side_edge'); h=N('coat_hook'); cp=N('roof_handle_caps'); g=N('roof_grab_handle')
R_=lambda m:(lambda q:(q.invert(),q)[1])(trimesh.Trimesh(m.vertices*[-1,1,1],m.faces))
draw('0442',C4,[(R_(e),(0,255,0),.5),(R_(h),(0,0,255),.5),(g,(255,255,0),.5)],'work/priv13/hv1.png',1130,20,1940,140,2)
draw('0484',cam('0484'),[(e,(0,255,0),.5),(h,(0,0,255),.5),(cp,(255,255,0),.5)],'work/priv13/hv2.png',740,20,1440,150,2.3)
