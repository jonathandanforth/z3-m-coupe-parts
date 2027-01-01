"""4.6.7: print and page meshes of the firewall"""
import sys;sys.path[:0]=['project/w/s4']
import trimesh,numpy as np,fin464 as F
src=open(F.__file__).read().split("if __name__")[0].replace('work/n464/','work/n467/');exec(src)
out(trimesh.load('work/raw_FW.stl'),'firewall',(('light',56000),('stl',19900)))
