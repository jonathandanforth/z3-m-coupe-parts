# auto.sh "part for the box" margin names... : photos R, T over the box of a part
cd work; export DISPLAY=:98
read B1 B2 <<< $(python3 - "$1" "$2" <<'P'
import sys,os,numpy as np,trimesh;sys.path[:0]=['work']
from tri2 import cam
from PIL import Image
n,mg=sys.argv[1],int(sys.argv[2]);f=f'work/n45/{n}.stl';f=f if os.path.exists(f) else f'project/w/d3/stl/{n}.stl';v=trimesh.load(f).vertices
for c,p in(('project/w/s2/camr2p.npy','web/ru.png'),('work/camtdvp.npy','web/tdv.png')):
    F,R,e,pp=cam(c);q=(v-e)@R.T;x=pp+F*q[:,:2]/q[:,2:];w,h=Image.open('work/'+p).size;a=np.maximum(x.min(0)-mg,0).astype(int);b=np.minimum(x.max(0)+mg,(w,h)).astype(int);print('%d,%d,%d,%d'%(*a,*b),end=' ')
P
)
shift 2; echo $B1 $B2
s(){ python3 -c "b=[int(x) for x in '$1'.split(',')];print(round(min(8,900/(b[2]-b[0])),2))"; }
python3 ovc.py project/w/s2/camr2p.npy web/ru.png fx2.png $B1 $(s $B1) "$@" & python3 ovc.py camtdvp.npy web/tdv.png fx3.png $B2 $(s $B2) "$@" & wait
python3 -c "
from PIL import Image
a=[Image.open('work/fx%d.png'%i) for i in(2,3)];o=Image.new('RGB',(max(x.size[0] for x in a),sum(x.size[1]+6 for x in a)));y=0
for x in a:o.paste(x,(0,y));y+=x.size[1]+6
o.save('work/fx.png');print(o.size)"
