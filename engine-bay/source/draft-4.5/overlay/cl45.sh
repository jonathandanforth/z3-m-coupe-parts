python3 -c "
import sys;sys.path.insert(0,'work')
from clay import *
F='work/n45/fine/';N='cowl-cover cowl-grille cowl-grille-right cowl-pattern-left cowl-pattern-right cowl-intake-rim-left cowl-intake-rim-right cowl-glass-lip'.split()+sys.argv[1:]
clay('work/web/cl.png',[(F+n+'.stl','#7c7e82' if n!='cowl-seal' else '#404448') for n in N],[((-.2,-.5,.9),(0,1,0),(-230,600,800),500,160),((.2,-.5,.9),(0,1,0),(330,620,800),400,150)],s=1.9)" $@
