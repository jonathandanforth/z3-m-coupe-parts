import sys;src=open('xm4.py').read().split("if __name__")[0];exec(src)
SG=-1
MODE=sys.argv[1]
def res(p):
    X,c=unpack(p);x=lambda n:X[I[n]]
    pr=[x('H0')[0]/1.5,(x('H')[0]-110)/2,(x('T')[0]-134)/2,(x('H')[1]-35)/2.5,(x('H0')[1]-35)/2.5,(x('T')[1]-69)/2.5,(x('H')[2]-x('H0')[2])/2,(x('T')[2]-x('H')[2])/5,(x('A')[2]-x('C')[2])/(3 if MODE!='freez' else 30),(x('A')[0]-x('C')[0])/5]
    for a,b in(('A','Ab'),('C','Cb')):pr+=[(x(a)[0]-x(b)[0])/2.5,(x(a)[1]-x(b)[1])/2.5,(x(b)[2]-x(a)[2]+50)/10]
    # ball joint: top of bush, its lower face and the ball are on one line, ball at X 337, Y 40 (underbody, photos from below)
    b=x('B');l=x('Bb');t=(b[2]-l[2]);k=65.
    pr+=[(x('C')[0]-395)/1.5,(x('C')[1]+68)/1.5,(x('A')[0]-395)/1.5,(x('A')[1]-101)/1.5,(x('A')[2]-10)/1.5,(x('C')[2]-10)/1.5]
    if MODE!='noball':pr+=[(b[0]+(l[0]-b[0])/max(t,5)*k-337)/5,(b[1]+(l[1]-b[1])/max(t,5)*k-40)/5,(t-35)/8]
    else:pr+=[(t-35)/8]
    pr+=[(c[k][6]-np.log(700))/.7 for k in ph]+list(((X-X0)/120).ravel());return np.r_[obs(X,c),pr]
best=None
p0=np.load('work/xm/sol5_ball.npy')
s=least_squares(res,p0,loss='soft_l1',max_nfev=400,x_scale='jac');X,c=unpack(s.x);o=[];obs(X,c,o)
sd=np.sqrt(np.diag(np.linalg.pinv(s.jac.T@s.jac)))[:nX].reshape(-1,3);print(MODE,'cost',round(s.cost,1),s.nfev)
for n in N:print(n,(X[I[n]]+[0,0,254]).round(1),'+-',sd[I[n]].round(1))
print('rms',{k:round(float(np.sqrt(np.mean([q[3]**2+q[4]**2 for q in o if q[0]==k]))),2) for k in ph},'f',{k:round(float(np.exp(c[k][6]))) for k in ph});np.save('work/xm/sol5_%s.npy'%MODE,s.x)
