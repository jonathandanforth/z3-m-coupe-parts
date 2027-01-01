from PIL import Image,ImageDraw,ImageFont
import os
D='interior/private-overlays/'; F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
V=dict(b01y='console close-up',b17='passenger footwell',b14w='steering wheel',b04='driver seat',b12='both seats',b02='pedals and mat',b16='cargo area, black car',b11w='seats and console',cc77='dash and wheel, red car',cc78='shifter, red car',cc79='from the passenger side, red car',cc84='passenger seat, red car',cc85='driver seat, red car',cc93='driver side, red car',yL='door card, yellow car',n3L='loose door cards, front',n2L='loose door cards, back',r3='pull handle with mirror switch',r4='steering wheel, new photo',s1='cargo area, silver car',h5='sill cover, roadster')
for n,t in V.items():
    if not os.path.exists(f'z_{n}_b.jpg'): print('missing',n); continue
    a,b=Image.open(f'z_{n}_a.jpg'),Image.open(f'z_{n}_b.jpg'); w=a.size[0]//3; h=a.size[1]; o=Image.new('RGB',(w*3+12,h+28),'white'); d=ImageDraw.Draw(o)
    for i,(q,c,s) in enumerate(((a,0,'photo: '+t),(a,2,'draft 11.5 on the photo'),(b,2,'draft 12 on the photo'))): o.paste(q.crop((c*w,0,c*w+w,h)),(i*(w+6),28)); d.text((i*(w+6)+6,4),s,fill='black',font=F)
    o.save(D+t.replace(',','').replace(' ','-')+'.jpg',quality=88)
print(len(os.listdir(D)))
