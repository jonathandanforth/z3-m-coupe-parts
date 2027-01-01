"""Part registry, draft 3: parts are drawn straight in the car's axes (mm)."""
R={}
def part(name,title,area,color,mat,level,src,side='one',group='',note='',bmw='',pr=False):
    def d(f):R[name]=dict(name=name,title=title,area=area,color=color,material=mat,level=level,source=src,side=side,group=group,note=note,bmw=bmw,printable=pr,fn=f);return f
    return d
preg_pieces={}
SN='second engine bay LiDAR scan of this car, 27 December'
A1='Engine bay sheet metal';A2='Air intake';A3='Cooling';A4='Engine';A5='Charging and belts';A6='Wiring and small parts'
