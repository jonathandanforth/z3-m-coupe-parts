"""photo R above the model, extra parts with colors"""
import sys;sys.path.insert(0,'work')
from vw import *
b=tuple(map(int,sys.argv[2].split(',')));EX=[(n,c) for n,c in(('cowl-intake-hood','#4a4d52'),('cowl-glass-lip','#6a6c6e')) if os.path.exists('work/n45/fine/'+n+'.stl')]
pairp('work/web/_p.png',b,float(sys.argv[3]),extra=EX,skip=tuple(sys.argv[4].split('+')) if len(sys.argv)>4 else ())
i=Image.open('work/web/_p.png');w=(i.width-6)//2;o=Image.new('RGB',(w,i.height*2+4));o.paste(i.crop((0,0,w,i.height)),(0,0));o.paste(i.crop((w+6,0,i.width,i.height)),(0,i.height+4));o.save(sys.argv[1])
