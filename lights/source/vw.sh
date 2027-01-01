# vw.sh view out samples W H [extra]
/opt/cad/bin/python - "$1" <<'P' > work/w/v_$1.txt
import numpy as np,sys
from scipy.spatial.transform import Rotation as R
d=np.load('work/w/ba2.npz'); p=d['cam'][list(d['V']).index(sys.argv[1])]; M=R.from_rotvec(p[1:4]).as_matrix(); c=-M.T@p[4:7]; g=c+M[2]*600; f=lambda a:'('+','.join(f'{x:.3f}' for x in a)+')'; print(f(c),f(g),f(-M[1]))
P
read a b u < work/w/v_$1.txt; v=$1; o=$2; s=$3; w=$4; h=$5; shift 5; /opt/bl/bin/python work/w/ren.py $o "$a" "$b" 27 $w $h $s H "up=$u" "$@" 2>&1 | grep -E "rror|Trace"
