"""The diagnostic cover set into its opening in the console's right wall (obd13.py draws it lying flat, obd_cover_upright is the one for printing)."""
import sys; sys.argv=['x']
from obdsock13 import *
O='work/w/c13/out/'; c=import_step('work/w/c13/obd/obd_cover.step'); c=F13*c; export_step(c,O+'obd_cover.step'); fmesh(c,.03,.15).export(O+'obd_cover.stl'); print(c.bounding_box(),c.is_valid)
