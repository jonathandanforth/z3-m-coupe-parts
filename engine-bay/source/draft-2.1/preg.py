"""Part registry: every engine-bay part is a function that returns one closed solid in car axes (mm)."""
R={}
def part(name,title,area,color,mat,level,src,side='one',group='',note='',bmw='',pr=False):
    def d(f):R[name]=dict(name=name,title=title,area=area,color=color,material=mat,level=level,source=src,side=side,group=group,note=note,bmw=bmw,printable=pr,fn=f);return f
    return d
S='engine bay LiDAR scan';P='photos of an S52 M Coupe, sizes from the photos';G='no scan or photo of it, simple stand-in'

preg_pieces={}
