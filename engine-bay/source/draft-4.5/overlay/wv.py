import sys;sys.path.insert(0,'work')
from cvv import *
from PIL import ImageEnhance
n=[a for a in sys.argv[1:] if os.path.exists('work/n45/'+a+'.stl')]
M=scene(n,fine='fine' in sys.argv)
a=panels(*T,(585,810,925,1155),3.6,1.,M=M);b=panels(*R,(20,555,190,768),5.83,.9,M=M)
x=list(a[1:3])+list(b[1:3]);h=min(q.height for q in x);o=Image.new('RGB',(sum(q.width for q in x)+18,h));p=0
for q in x:o.paste(q,(p,0));p+=q.width+6
o.save('work/web/c1.png');print(o.size)
