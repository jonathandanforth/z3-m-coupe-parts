import sys,glob; sys.path.insert(0,'..')
from rend import render
def col(i): 
    c=[(.36,.38,.42),(.52,.54,.58),(.62,.5,.36),(.38,.5,.58),(.55,.42,.46),(.45,.56,.42),(.7,.68,.6)]; return c[i%7]
# rv.py out dx dy dz pattern...
o=sys.argv[1]; d=[float(v) for v in sys.argv[2].split(',')]; fs=[]
for p in sys.argv[3:]: fs+=sorted(glob.glob(p))
render([(f,col(i)) for i,f in enumerate(fs)],o,size=(1200,800),d=d,zoom=1.5,up=(0,0,1) if abs(d[2])<5 else (0,-1,0))
