import sys; sys.path[1:1]=['work/w/build']
from build123d import *; import doorstretch as S
K,Y0=S.K,S.Y0; I=Matrix([[1,0,0,0],[0,1/K,0,Y0*(1-1/K)],[0,0,1,0]])
m=import_step('work/w/b137/raw/main_joined.step').solids()[0].transform_geometry(I); export_step(m,'work/w/b137/raw/door_panel_main.step'); open('work/w/b137/raw/door_panel_main.ok','w').write('1'); print(m.is_valid,round(m.volume/1e3,1),m.bounding_box().min.Y,m.bounding_box().max.Y)
