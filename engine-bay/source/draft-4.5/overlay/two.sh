python3 -c "
from PIL import Image
a=Image.open('$1');b=Image.open('$2');a=a.resize((int(a.size[0]*900/a.size[1]),900));b=b.resize((int(b.size[0]*900/b.size[1]),900));o=Image.new('RGB',(a.size[0]+b.size[0],900));o.paste(a,(0,0));o.paste(b,(a.size[0],0));o.save('$3')"
