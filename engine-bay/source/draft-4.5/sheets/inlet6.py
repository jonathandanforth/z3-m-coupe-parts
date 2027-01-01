"""small parts at the intake flange (photo 5): six port seals, seven sleeves, seven studs with nuts"""
import sys;sys.path[:0]=['project/w/cad3','project/w/cad3/sheets','work']
import numpy as np,trimesh,manifold3d as M,cadquery as cq
from sdfkit import *
from pan5 import tocar
from pump5 import many
src=open('manifold45.py').read();i=src.index('STUD=[');STUD=eval(src[i+5:src.index(']',i)+1])
QF=83.9;WP=lambda u,h,q:cq.Workplane(cq.Plane(origin=(u,q,h),xDir=(1,0,0),normal=(0,1,0)))
many([WP(143.4-91*i,268,QF+.05).slot2D(31+2*17.75,2*17.75).slot2D(31+2*14.95,2*14.95).extrude(3.1).edges().fillet(.9) for i in range(6)],'intake-port-seals',14000)
many([WP(a,b,QF+.1).circle(6.75).circle(4.1).extrude(12.2).edges('>Y').chamfer(.4) for a,b in STUD],'intake-stud-sleeves',9000)
N=[]
for a,b in STUD:
    q1=QF+12.45;N.append(WP(a,b,q1).circle(8.4).extrude(1.6).union(WP(a,b,q1).polygon(6,14.6).extrude(7.8)).cut(WP(a,b,q1-2).circle(3.98).extrude(20)))
many(N,'manifold-nuts',12000)
