from sec import *
def ray(c,px):
    f,r,t=c;R=ovt.Ro.from_rotvec(r).as_matrix();return -R.T@t,R.T@np.array([(px[0]-W/2)/f,(px[1]-H/2)/f,1])
def lineplane(c,a,b): C,d=ray(c,a);_,e=ray(c,b);n=np.cross(d,e);return C,n/np.linalg.norm(n)
def ln(a1,b1,a2,b2):
    C1,n1=lineplane(c1,a1,b1);C2,n2=lineplane(c2,a2,b2);d=np.cross(n1,n2)
    for z in(815,825,833,840,850,860): p=np.linalg.solve([n1,n2,[0,0,1]],[n1@C1,n2@C2,z]);print(z,p.round().tolist(),end=' ')
    print('ang',np.degrees(np.arcsin(np.linalg.norm(d))).round(1))
ln((338,140),(279,202),(236,446),(180,524)); ln((1605,113),(1654,163),(1590,405),(1638,450))
ln((279,202),(339,224),(180,524),(244,543)); ln((1654,163),(1591,186),(1638,450),(1577,474))
