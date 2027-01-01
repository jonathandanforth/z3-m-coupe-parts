import contextlib,io,sys
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('newplace.py').read().rsplit("if __name__=='__main__':",1)[0])
w=np.load('w12.npy'); F2(w); T=TT_(w[n0+5:n0+11]); s,_=Jn.split(w[:n0])
def tri(a,b,ka='0469',kb='0484'):
    o=least_squares(lambda q:np.r_[prj2(ka,T(q[None]))[0]-a,prj2(kb,T(q[None]))[0]-b],np.array([-70.,120,-20])); return o.x.round(1).tolist(),round(float(np.sqrt(2*o.cost)),1)
d9=lambda x,y:np.array((x/9.+925,y/9.+195)); d11=lambda x,y:np.array(((x-1088)/11.+1525,y/11.+345))
print('rear lower corner',tri(d9(165,1065),d11(1205,1150))); print('bottom edge front end',tri(d9(250,1105),d11(1290,1200)))
def onu(k,uv,u): # point of a picture on the plane u=const
    o=least_squares(lambda q:prj2(k,T(np.array([[q[0],u,q[1]]])))[0]-uv,[-60,-20.]); return o.x.round(1).tolist()
for p in((185,725),(183,800),(178,900),(170,1000),(165,1065)): print('0469 rim plane x z',onu('0469',d9(*p),s.uR))
for p in((1235,960),(1222,1030),(1210,1100),(1205,1150)): print('0484 rim plane x z',onu('0484',d11(*p),s.uR))
print('joint right rim model',-float(s.WR(s.uR)),'low rim',s.low(s.uR)[20:].round(1).tolist())
for p in((165,1065),(250,1105),(300,1125)): print('0469 on crease plane',onu('0469',d9(*p),s.uC))
print('--- the plate rear edge as a line in space')
la=[d9(185,725),d9(165,1065)]; lb=[d11(1238,950),d11(1205,1150)]
for f in(0,.25,.5,.75,1):
    a=la[0]+(la[1]-la[0])*f; r=lb[1]-lb[0]; nb=np.array((-r[1],r[0]))/np.linalg.norm(r)
    o=least_squares(lambda q:np.r_[prj2('0469',T(q[None]))[0]-a,(prj2('0484',T(q[None]))[0]-lb[0])@nb],np.array([-70.,120,-20])); print(f,o.x.round(1))
a0=prj2('0484',T(np.array([[-63.8,126.8,0.]])))[0]; print('A in 0484',a0.round(1),'line there at y',[(round(float(lb[0][0]+(y_-lb[0][1])*(lb[1]-lb[0])[0]/(lb[1]-lb[0])[1]),1),y_) for y_ in(415,425,432)])
# owner's car photo 1007 (zoomed by 8?): project A, B with the shape's own place
P=np.array([[-63.8,126.8,0.],[-73.9,117,-36.7],[-78.6,107.1,-37.5],[-75,114.2,0]]); print('in 1007:',M.pj7(M.car(s,P)).round(1).tolist()); q=w[m+7:m+14]; c=M.cam(1,w[m:m+28].reshape(4,7)[1],s); print('in VL3',M.pj(c,P).round(1).tolist())
