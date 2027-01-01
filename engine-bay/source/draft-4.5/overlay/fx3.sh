cd work; export DISPLAY=:98; L="$*"
python3 ovc.py camhdp.npy web/b8f58793.png fx1.png 1180,1000,1440,1152 3.6 $L & python3 ovc.py project/w/s2/camr2p.npy web/ru.png fx2.png 660,120,860,330 3.6 $L & python3 ovc.py camtdvp.npy web/tdv.png fx3.png 1500,180,1840,480 2.6 $L & wait; python3 -c "
from PIL import Image
a=[Image.open('work/fx%d.png'%i) for i in(1,2,3)];o=Image.new('RGB',(max(x.size[0] for x in a),sum(x.size[1]+6 for x in a)));y=0
for x in a:o.paste(x,(0,y));y+=x.size[1]+6
o.save('work/fx.png')"
