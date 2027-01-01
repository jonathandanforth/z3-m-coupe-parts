"""one.py module name... : build CAD parts of a p3 module into work/n45"""
import sys;sys.path[:0]=['project/w/cad3','project/w/cad3/sheets','project/w/s2']
import importlib,preg,trimesh,cadquery as cq,inspect
m=importlib.import_module(sys.argv[1]);print([k for k in dir(preg) if not k.startswith('_')][:30])
