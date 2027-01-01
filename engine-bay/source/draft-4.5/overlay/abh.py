from scal import *
def hitC(px,n,p):
    f,rx,ry,rz,tx,ty,tz,k1,cx,cy=CR;R_=Ro.from_rotvec((rx,ry,rz)).as_matrix();d=R_.T@np.r_[(np.array(px,float)-(cx,cy))/f,1.];o=np.array((tx,ty,tz));n=np.array(n,float);return o+d*(((np.array(p)-o)@n)/(d@n))
if __name__=='__main__':
    print('--- H');n=(.407,0,1.);p=(267,-200,752)
    for q in((751,584),(790,588),(752,600),(758,650),(763,690),(766,706),(775,718),(792,724),(830,732),(860,742),(880,755),(895,772),(906,792),(914,808),(864,615),(872,650),(882,700),(890,740),(800,612),(812,650),(830,682),(845,691),(858,680),(865,640)):print(q,hitC(q,n,p).round(1))
