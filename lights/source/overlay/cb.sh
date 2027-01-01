cd work/ov; /opt/cad/bin/python hbo.py out/hb1.jpg; for b in b1 b2; do Q=${Q:-5} bash work/w/rv.sh $b work/ov/out/$b.png ${S:-32} "skip=headlight_wires,headlight_plug_low,headlight_plug_high,headlight_plug_lock_low,headlight_plug_lock_high,headlight_cable,headlight_plug" sky=1.6 key=20; done; /opt/cad/bin/python - <<'P'
from PIL import Image
W=Image.new('RGB',(1840,1660))
for i in (1,2):
    W.paste(Image.open(f'work/ov/hl/{i}.png').convert('RGB').resize((920,414)),((i-1)*920,0)); W.paste(Image.open(f'work/ov/out/b{i}.png').convert('RGB').resize((920,414)),((i-1)*920,414))
o=Image.open('work/ov/out/hb1.jpg'); W.paste(o.crop((0,0,2048,922)).resize((920,414)),(0,828)); W.paste(o.crop((0,926,2048,1848)).resize((920,414)),(920,828)); W.crop((0,0,1840,1242)).save('work/ov/out/cb.png')
P
