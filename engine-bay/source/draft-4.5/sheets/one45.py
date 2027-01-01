"""one45.py module name... : build CAD parts of a part module into work/n45 (print mesh, fine mesh, STEP)"""
import sys,os;a=sys.argv[1:]
sys.argv=['front45.py','none']
import runpy;G=runpy.run_path('project/w/cad3/sheets/front45.py',run_name='x')
import importlib,preg
importlib.import_module(a[0])
for n in a[1:]:
    w=preg.R[n]['fn']();w=w if hasattr(w,'vals') else __import__('cadquery').Workplane(obj=w);G['out'](n,w)
