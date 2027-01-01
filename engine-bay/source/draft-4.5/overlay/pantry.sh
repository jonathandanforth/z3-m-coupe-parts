cd work; export DISPLAY=:98
python3 -c "
import trimesh,sys;sys.path[:0]=['work','project/w/cad3/sheets'];from pan5 import tocar
t=tocar(trimesh.load('work/lo_pan5.stl'));t.vertices=t.vertices-(11,0,-27);t.export('work/pan_try_dir/pan_try.stl')"
(python3 ovc.py camdru.npy web/dru.png fx1.png 1150,250,2000,700 1.1 pan_try:#b9b4a6) & python3 ovc.py camunp.npy web/uf.png fx2.png 640,60,990,240 2.67 pan_try:#b9b4a6; wait; python3 -c "
from PIL import Image
a=Image.open('work/fx1.png');b=Image.open('work/fx2.png');o=Image.new('RGB',(max(a.size[0],b.size[0]),a.size[1]+b.size[1]+6));o.paste(a,(0,0));o.paste(b,(0,a.size[1]+6));print(o.size);o.save('work/fx.png')"
