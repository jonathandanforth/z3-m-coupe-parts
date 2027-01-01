from PIL import Image,ImageDraw,ImageFont
import glob
F=ImageFont.truetype(glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)[0],26); o='work/ov/out/'
b=Image.new('RGB',(2010,1210)); 
for i,(f,t) in enumerate((('s_marker','Front side marker'),('s_rep','Side turn signal'),('s_plate','Plate light'),('s_high','High brake light'))):
    im=Image.open(o+f+'.png').convert('RGB'); ImageDraw.Draw(im).text((14,10),t,(255,255,255),F,stroke_width=2,stroke_fill=(0,0,0)); b.paste(im,(i%2*1010,i//2*610))
b.save(o+'small.jpg',quality=90)
