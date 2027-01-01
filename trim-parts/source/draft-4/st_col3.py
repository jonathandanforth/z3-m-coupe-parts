from st_col2 import *
v=np.load('ovl/colfit.npy'); s,q,p=unpack(v)
def ray(i,px):
    x=V[i]; c=q[i]; f=x['f'] or np.exp(c[6]); R=ovt.Ro.from_rotvec(c[:3]).as_matrix(); C=-R.T@c[3:6]; d=R.T@np.array([(px[0]-x['w']/2)/f,(px[1]-x['h']/2)/f,1]); return C,d
def hit(i,px,ax,val):
    C,d=ray(i,px); return (C+(val-C[ax])/d[ax]*d).round(1)
if __name__=='__main__':
    print('owner, x=-78 plane:'); 
    for n,a in dict(tab1=(455,411),tab2=(500,411),tabtop=(485,395),tabbot=(473,428),lock1=(537,405),lockTop=(585,386),lockR=(612,410),floorhole=(600,430),part=(430,426),corner=(671,336),up=(654,297),rim=(440,440),rim2=(480,453)).items(): print(n,hit(1,a,0,-78))
    print('view3 x=-78'); 
    for n,a in dict(apex=(231,131),vin=(210,145),lip=(233,164),mid=(221,185),bot=(218,204),r1=(255,145),r2=(262,170),r3=(298,177),r4=(296,207),rim=(324,203),rimlip=(340,196),creaseMid=(326,160)).items(): print(n,hit(2,a,0,-78),'x=-60',hit(2,a,0,-60),'x=-45',hit(2,a,0,-45))
    print('view3 x=0'); 
    for n,a in dict(top1=(97,97),top2=(200,83),top3=(270,74),dimL=(207,84),dimR=(290,86),dimB=(240,101),r=(315,110)).items(): print(n,hit(2,a,0,0))
    print('view4 v=-62'); 
    for n,a in dict(dl=(143,88),dr=(233,100),db=(200,108),dt=(187,67)).items(): print(n,hit(3,a,2,-66))
    print('upper slot v'); 
    for h in (30,40,50): print(h,[hit(0,a,2,h).tolist() for a in ((195,102),(231,81),(120,157),(272,60),(290,73))])
