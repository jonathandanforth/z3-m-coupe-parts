from clay import *
D='project/w/d3/stl/'
ms=[(D+'stock-airbox-back-half.stl','#8b8d91'),(D+'stock-airbox-front-half.stl','#b0a890'),(D+'stock-airbox-outlet-trumpet.stl','#7090b0'),(D+'stock-airbox-resonator.stl','#90b070'),(D+'stock-airbox-filter-cover.stl','#c08080')]
c=np.array([330.,-215,640])
clay('work/web/ab1.png',ms,[((0,0,1),(0,1,0),c,200,150),((0,-1,0),(0,0,1),c,200,140),((-1,0,0),(0,0,1),c,170,140)],3)
from PIL import Image
i=Image.open('work/web/ab1.png');print(i.size)
