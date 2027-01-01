# close views of the edges, plain clay look so shape shows: edges.sh TAG
cd work/w; B=/opt/bl/bin/python; S="skip=headlight_beam_lens_low_right"; mkdir -p ren/$1
r(){ timeout 280 $B ren.py ren/$1/$2.jpg "$3" "$4" $5 960 640 14 H sky=1.5 key=8 $S 2>&1 | grep -i "error"; }
(r $1 tip "(150,-1150,640)" "(320,-640,560)" 150; r $1 top "(380,-1000,1050)" "(430,-560,605)" 130) &
(r $1 bottom "(560,-1050,420)" "(500,-560,525)" 130; r $1 outer "(1050,-900,700)" "(690,-430,565)" 150) & wait
/opt/cad/bin/python -c "
from PIL import Image
b=Image.new('RGB',(2000,1334))
for i,n in enumerate(('tip','top','bottom','outer')): b.paste(Image.open('ren/$1/'+n+'.jpg').resize((1000,667)),(1000*(i%2),667*(i//2)))
b.save('ren/$1/sheet.jpg')"
