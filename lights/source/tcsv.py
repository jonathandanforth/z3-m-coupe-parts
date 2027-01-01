import csv; from tl_dims import *
D='lights/draft-3/for-car-model/'
p=OPEN.exterior; n=int(p.length/2)
with open(D+'taillight_opening_xyz.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['x','y','z']); [w.writerow([round(q[0],2),round(float(TL.y(*q)),2),round(q[1],2)]) for q in (p.interpolate(i*p.length/n).coords[0] for i in range(n))]
with open(D+'taillight_lens_face_grid.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['x','y','z']); [w.writerow([x,round(float(TL.y(float(x),float(z))),2),z]) for x in range(376,730,6) for z in range(564,764,6) if OPEN.contains(Point(x,z))]
print(n,OPEN.bounds)
