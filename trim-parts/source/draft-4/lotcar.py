from lib import *
import lot, trimesh, numpy as np
PH="the owner's photo of the loose part, camera matched to the floor tiles"
SUP=(682,-421.4,454); PLA=(0,-793,327); STR=(675.5,1038.6,317.8)
def frame(w,o,xd,n): return w.newObject([w.val().moved(cq.Location(cq.Plane(origin=o,xDir=xd,normal=n)))])
@part('trim_front_bumper_side_support','Front bumper side support','Exterior trim','left with a mirrored right','#1d1e20','polypropylene, matte','detailed','',PH+' (fit 0.9 mm); depth about 14 mm, estimated','inside the front bumper corner','','','')
def a(): return frame(lot.support(),SUP,(0,1,0),(1,0,0))
@part('trim_front_plate_base','Front plate base','Exterior trim','one','#1d1e20','ABS, fine grain','detailed','',PH+' (fit 0.9 mm)','on the bumper face, bent at its six folds to follow the bumper; the loose part lies flatter','','','')
def b():
    lot.BEND=40.
    return frame(lot.plate(),PLA,(1,0,0),(0,-1,0))
@part('trim_sill_inner_strip','Inner sill strip','Doors, sills and roof','left with a mirrored right','#1d1e20','PVC, fine grain','detailed','',PH+' (fit 1.7 mm)','on the door sill','','','')
def c(): return frame(lot.strip(),STR,(1,0,0),(0,0,1))
if __name__=='__main__':
    import sys; save(sys.argv[1:])
