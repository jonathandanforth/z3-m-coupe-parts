import re
s=open('work/mstcl.py').read()
s=s.replace("N=open('project/w/s2/names_44.txt').read().split()","N='washer-tank washer-tank-cap washer-tank-mark washer-tank-button washer-tank-strainer washer-pump washer-pump-grommet washer-tank-base washer-hose-guard washer-hose-main washer-hose-rear fuel-lines engine-loom-right engine-loom-right-bellows duct-hose'.split()")
exec(s)
