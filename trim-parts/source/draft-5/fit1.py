"""only the tool tray's pockets (last part of fit.py)"""
import fit,shutil
from fit import *
n='tool_tray'; shutil.copy(CAR+n+'.step',RAW+n+'.step'); shutil.copy(CAR+n+'.stl',RAW+n+'.stl')
for t in('tool_pliers','tool_hex_key','tool_plug_wrench','tool_screwdriver','tool_spanner','tool_tow_eye','tool_wheel_pin','tool_small_sleeve'): nest(n,t)
s,m=export1(n,I[n]); print(n,len(s),[q.isValid() for q in cq.importers.importStep(CAR+n+'.step').solids().vals()],m.is_watertight)
