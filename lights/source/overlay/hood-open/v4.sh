# v4.sh view out samples: model from a removed-lamp photo camera, beside the photo
cd work/oh; /opt/cad/bin/python - $1 > work/oh/v_$1.txt <<'P'
import sys; sys.path.insert(0,'work/oh')
from b4 import *
c=split(np.load('b4.npy'))[0][V.index(sys.argv[1])]; R=Ro.from_rotvec(c[:3]).as_matrix(); f=lambda a:'('+','.join(f'{x:.5f}' for x in a)+')'; print(f(c[3:6]),f(c[3:6]+R[2]*7000),f(-R[1]),c[6]/1600*36)
P
read a b u l < v_$1.txt; /opt/bl/bin/python work/w/ren.py $2 "$a" "$b" $l 1600 1204 ${3:-16} H "up=$u" skip=headlight_beam_lens_low_right sky=1.6 key=6 2>&1 | grep -E "rror|Trace"
/opt/cad/bin/python -c "
from PIL import Image
a=Image.open('$2').convert('RGB');b=Image.open('work/ref/eb/$1.jpg').convert('RGB');o=Image.new('RGB',(1600,1600))
o.paste(b.crop((100,130,1600,880)).resize((1600,800)),(0,0));o.paste(a.crop((100,130,1600,880)).resize((1600,800)),(0,800));o.save('$2')"
