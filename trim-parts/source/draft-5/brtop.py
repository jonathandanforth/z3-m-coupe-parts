from brfit import *
y=np.load('brfit.npy')
def ray(v,px): # ray in bracket local coordinates (drawing units)
    c=K.D['09%d'%v]; dc=dcs[v]; A=Ro.from_rotvec(np.radians(dc[:3])).as_matrix(); Rc=np.array(c['R']); d=Rc.T@A.T@np.array([(px[0]-c['cx'])/c['f'],(px[1]-c['cy'])/c['f'],1.]); O=np.array(c['C'])-Rc.T@A.T@dc[3:6]
    R=Ro.from_euler('zyx',np.radians(y[:3])).as_matrix()@R0; c0=R0@loc([XF,Yh,9.75])[0]+t0; f=lambda W:((R.T@(W-c0-y[3:6]))+loc([XF,Yh,9.75])[0])/BS
    inv=lambda q:Rx.T@(q-pv)+pv; a,b=inv(f(O)),inv(f(O+d*100)); return a,(b-a)
def lean(v,px,zk,sl=.521):
    a,u=ray(v,px); # x = XF-(z-zk)*sl
    t=(XF+zk*sl-sl*a[2]-a[0])/(u[0]+sl*u[2]); return (a+t*u).round(1)
def face(v,px,x=XF): a,u=ray(v,px); t=(x-a[0])/u[0]; return (a+t*u).round(1)
if __name__=='__main__':
    for n,p in dict(topL=(1177,283),topR=(1250,274),foldTopL=(1177,345),foldTopR=(1243,345),foldBotL=(1177,372),foldBotR=(1242,372),flangeTop=(1140,296),flMid=(1138,345)).items(): print(n,'lean',lean(49,p,127),'face',face(49,p))
    for v,Q_ in ((49,dict(body_r=[(1236,500),(1231,600)],bot=[(1165,968),(1212,970)],low_r=(1218,900),low_l=(1163,850),win_up=[(1186,458),(1186,497),(1220,458),(1220,497)],rib1=[(1142,477),(1184,479)],rib2=[(1135,630),(1168,636)],rib3=[(1130,780),(1163,785)],foot=[(1125,927),(1125,948),(1165,930),(1165,948)],slot=[(1172,927),(1201,927),(1172,959),(1201,959)])),(50,dict(slot=[(405,955),(468,945),(415,1028),(465,1015)],bot=[(385,1042),(490,1028)],low_r=(497,960),low_l=(362,800),foot=[(275,975),(405,975),(310,1008)]))):
        for n,p in Q_.items():
            for q in (p if isinstance(p,list) else [p]): print(v,n,q,face(v,q))
