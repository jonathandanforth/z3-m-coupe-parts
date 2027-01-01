exec(open('work/w/ed23.py').read().split("sub('work/w/h2.py'")[0])
s=open('work/w/h2_house.py').read()
a=s.index("    O=RP.buffer(1.8,quad_segs=10); e_="); b=s.index("    t=2.3; IN=sq(O,t)"); blk=s[a:b]; s=s[:a]+s[b:]
import textwrap
blk=textwrap.dedent(blk).replace("base(x,z)+5.5+3.1*e_(x,z)","base(x,z)+4.+3.1*np.maximum(e_(x,z)-6.,0)").replace("HC,36.5,ZHB,1.35","HC,36.5,ZHB,.95").replace("LC,48.5,-410.,1.3","LC,48.5,-410.,1.05")
i=s.index("if want('housing'):"); s=s[:i]+blk+s[i:]
s=s.replace("O=RP.buffer(1.8,quad_segs=10)\n        y={'turn'","y={'turn'")
s=s.replace("if y is None: y=max(float(YRF(xv))+8.,float(YRF(xv))+10.) ","if y is None: y=float(yo(np.array([xv]),np.array([zv]))[0])+.6")
s=s.replace("web=m3.Manifold.batch_hull","web=m3.Manifold.batch_hull")
open('work/w/h2_house.py','w').write(s)
sub('work/w/ren.py',[("house=mat('house',(.022,.022,.024),.33)","house=mat('house',(.034,.034,.036),.4)")])
