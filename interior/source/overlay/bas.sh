# bas.sh NAME x0 y0 x1 y1 H [cmpd]: before (11.5) and after (12)
export DISPLAY=:99; T=${7:-cmpc.py}
BPKL=work/w/d11/B_old.pkl OUT=z_$1_a.jpg timeout 85 python3 $T $1 $2 $3 $4 $5 $6 >/dev/null 2>&1
OUT=z_$1_b.jpg timeout 85 python3 $T $1 $2 $3 $4 $5 $6 >/dev/null 2>&1
