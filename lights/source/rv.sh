# rv.sh crop out samples [args]: render from a solved photo camera (crop names from crops.py)
/opt/cad/bin/python - "$1" <<'P' > work/w/v_$1.txt
import sys; sys.path[:0]=['work/ov','work/w']
from crops import *
p,im=cc(sys.argv[1]); R=Ro.from_rotvec(p[:3]).as_matrix(); s=-1 if sys.argv[1] in ('r40R','r38R','r51R','b53','b2') or CR[sys.argv[1]][0]!='17' and (sys.argv[1] in('z49a','z49b','z23','z63','z49m')) or sys.argv[1]=='z17a' else 1
W,H=im.size; d=np.array([(W/2-p[7])/p[6],(H/2-p[8])/p[6],1])@R; d/=np.linalg.norm(d); u=-R[1]; c=p[3:6].copy(); m=np.array([s,1,1]); f=lambda a:'('+','.join(f'{x:.5f}' for x in a)+')'
g=c+d*7000; print(f(c*m),f(g*m),f(u*m),p[6]/W*36,W,H,s)
P
read a b u l W H s < work/w/v_$1.txt; W=$((W*${Q:-6}/10)); H=$((H*${Q:-6}/10)); v=$1; o=$2; n=$3; shift 3; /opt/bl/bin/python work/w/ren.py $o "$a" "$b" $l $W $H $n ${K:-H} "up=$u" "$@" 2>&1 | grep -E "rror|Trace"; [ "$s" = -1 ] && /opt/cad/bin/python -c "from PIL import Image,ImageOps;ImageOps.mirror(Image.open('$o')).save('$o')"; true
