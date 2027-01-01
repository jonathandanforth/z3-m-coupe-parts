from r7 import *
c=lambda y:(lambda x,z:np.full(np.shape(x),float(y)))
print('low: left edge, right (bright/dark) edge, ring outer')
for nm,z,a,b,e in (('L',550,471,472,493),('L',530,482,484,502),('L',518,490,491,509.5),('R',570,604,605,616),('R',550,602,603,615),('Rr',570,614,614,625),('Rr',540,608,609,620),('Rr',600,609,610,620)):
    q,m=tri([ray('z49a' if a>520 else 'z49b',-1,a,z,c(-485)),ray('z50b' if b>520 else 'z50a',1,b,z,c(-485)),ray('z23',-1,e,z,c(-485))]); print(nm,q.round(1),np.round(m,1))
print('high')
for nm,z,a,b,e in (('L',550,323,322,334),('L',530,331,331,342),('L',520,342,341,350.5),('R',560,454,453.5,460),('R',530,440,440,447)):
    q,m=tri([ray('z49b',-1,a,z,c(-536)),ray('z50a',1,b,z,c(-536)),ray('z23',-1,e,z,c(-536))]); print(nm,q.round(1),np.round(m,1))
for x in (300,360,420,470,500,540,580,600,640,700): print(x,Yn(x,np.array([510,560,610])).round())
