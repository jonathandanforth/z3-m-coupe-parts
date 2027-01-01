import re
s=open('work/w/src/check.py').read()
s=s.replace("for i,a in enumerate(N):","for i,a in enumerate(['door_hem','door_sealant']):").replace("for b in N[i+1:]:","for b in [q for q in N if q!=a]:")
exec(s)
