from fe import *
def prism(poly,za,zb):
    im=np.zeros((ny*8,nx*8),np.uint8);l=np.array(poly,float);cv2.fillPoly(im,[np.round(np.c_[(l[:,0]-x0)/hx*8-.5,(l[:,1]-y0)/hy*8-.5]).astype(np.int32)],1)
    a=(cv2.resize(im.astype(np.float32),(nx,ny),interpolation=cv2.INTER_AREA)>.5).T;V=np.zeros((nx,ny,nz),bool);V[:,:,(zc>za)&(zc<zb)]=a[...,None];return V
v=np.load('v.npz');Tt,Tw,b,p=v['Tt'],v['Tw'],v['b'],v['p'];TOP=-3.7;BOT=-36.1
def front(y1f,xin):  # wall around the sleeve's front end
    return prism([[xin,22.4],[9.8,22.4],[9.8,y1f],[xin,y1f]],BOT,TOP)|prism([[xin,19],[9.8,19],[9.8,y1f],[xin,y1f]],BOT,-14.3)
def inner(poly): return prism(poly,BOT,TOP)
rib=prism([[-6.6,-60],[3.9,-60],[3.9,-24.1],[-6.6,-24.1]],-8,0)|prism([[-10,-36],[3,-36],[3,-31.5],[-10,-31.5]],-12,0)
V={'front wall only':b|front(26.3,-19),
 'A inner 9 + front':b|front(26.3,-22)|inner([[-22,-27],[-13.1,-27],[-13.1,26.3],[-22,26.3]]),
 'C = A + rear 8':b|front(26.3,-22)|inner([[-22,-31],[-13.1,-31],[-13.1,26.3],[-22,26.3]])|(prism([[-22,-31],[9.8,-31],[9.8,-23.2],[-22,-23.2]],BOT,TOP)&~rib),
 'B slanted + front':b|front(26.3,-21.5)|inner([[-21.3,26.3],[-33,-31],[-13.1,-31],[-13.1,26.3]])|(prism([[-33,-31],[9.8,-31],[9.8,-23.2],[-33,-23.2]],BOT,TOP)&~rib)}
if __name__=='__main__':
    n=list(V)[int(sys.argv[1])];ld=(0,13.5) if sys.argv[2]=='f' else (0,-14.5);B=V[n];T=Tt;o=(B&T).sum();B=B&~T;un,sl=glues(B,T)
    e,S,d,ne,rr,q=solve(B,T,un|sl,ld);print(n,sys.argv[2],'overlap with trim',o,'el',ne,'down %.2f'%d,'res %.0e'%rr);rep(n,e,S,un,sl)
