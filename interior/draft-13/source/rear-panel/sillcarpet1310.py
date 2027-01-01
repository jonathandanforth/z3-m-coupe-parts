"""Draft 13.10: sill carpet as in sill134.py, its upper edge 3 mm lower so that it still ends just inside the inner sill trim."""
import sys; sys.path[:0]=['work/w/build']
from base import *
DX,DZ=-3.,3.
Q=[(631.4,190.4),(631.4,194.6),(633.4,196.2),(636.8,200.6),(641.4,220),(645.8,240),(648.2,255),(648.8,290),(650.4,306.6),(654.4,306.2),(652.8,290),(652.2,254.6),(649.7,239),(645.3,219),(640.4,198),(637,190.4)]
f=lambda z:min(1,max(0,(z-196)/50.)); s=one(Solid.extrude(Face(Wire.make_polygon([Vector(x+DX*f(z),977,z+DZ*f(z)) for x,z in Q],close=True)),Vector(0,826,0))); s=s if s.volume>0 else -s; print(s.is_valid,s.bounding_box()); export_step(s,'sill_carpet.step')
