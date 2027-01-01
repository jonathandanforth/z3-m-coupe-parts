import sys,numpy as np
exec(open('v0.py').read().split("if __name__")[0])
p=np.load('p2.npy')+np.array([7,0,-6,0,0,0,0]);N='project/w/case/out/cargo_cover_case'
J=[i for i in I[:len(I)]]
def keep():
  o=[]
  for q,c,a in S:
    for m in load(q): o.append((m,c,a))
  return o
base=[x for x in keep()]
new=[(pv.read(N+n+'.stl'),c,1) for n,c in(('','#c9cf86'),('_screws','#ffffff'),('_bracket_right','#9ccfbd'),('_rollers','#303030'),('_clips','#e8fff6'),('_spacers','#ff0000'),('_nuts','#ff00ff'))]
if len(sys.argv)>1 and 'cap' in sys.argv: new.append((pv.read(N+'_end_right.stl'),'#3a4a6a',1))
# leave the old trim surface out where the pocket has to be cut
im=draw(p,[b for b in base if b[1]!='#c9a070']+new+[(pv.read(T+n+'.stl'),c,1) for n,c in(('cover_lip','#e8e8b0'),('cover_lip_bar','#aaaaaa'),('net_bar','#222222'))],4)
ph=Image.open(PH).convert('RGB').resize((2880,3840),3)
b=(1120,1560,1920,2240)
P=ph.crop(b);M=im.crop(b)
E=Image.fromarray(np.asarray(M)).convert('L');import cv2
e=cv2.Canny(cv2.cvtColor(np.asarray(M),cv2.COLOR_RGB2GRAY),30,80)>0;e=cv2.dilate(e.astype(np.uint8),np.ones((2,2)))>0
Q=np.asarray(P).copy();Q[e]=(255,40,40)
w=Image.new('RGB',(2400,680));w.paste(P,(0,0));w.paste(Image.fromarray(Q),(800,0));w.paste(M,(1600,0));w.save('v4.png')
