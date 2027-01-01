"""Pixels of the two in-car photos -> place on the right flank (u along the joint line direction, v level), for a fitted shape."""
import sys; sys.path[:0]=['project/w/n9']
from cf13 import *
def load(f): v=np.load(f); s,q=split(v); return v,s,q
def surfgrid(s,us=np.arange(-30,124,1.),vs=np.arange(-66,40,1.)):
    return us,vs,np.array([s.rs(np.full(len(vs),u),np.maximum(vs,-float(s.dR(u))*.998)) for u in us])
def pick(s,uvproj,pts): # nearest grid pixel, then local refine
    us,vs,X=uvproj; out=[]
    for p in pts:
        d=np.linalg.norm(X[1]-np.array(p),axis=2); i,j=np.unravel_index(d.argmin(),d.shape); i=min(max(i,1),len(us)-2); j=min(max(j,1),len(vs)-2)
        P=X[1]; J=np.c_[(P[i+1,j]-P[i-1,j])/2,(P[i,j+1]-P[i,j-1])/2]; e=np.linalg.lstsq(J,np.array(p)-P[i,j],rcond=None)[0]; e=np.clip(e,-1.5,1.5); out.append((us[i]+e[0],vs[j]+e[1],d.min()))
    return np.array(out)
def setup(f):
    v,s,q=load(f); us,vs,X=surfgrid(s); W=car(s,X.reshape(-1,3)); bx=BK0+v[m+28:m+35]*BSD
    bk=(us,vs,(X,(pjB(bx,W)-np.array((BX,0)))*BKK .__float__() if 0 else ((pjB(bx,W)-np.array((BX,0)))*BKK).reshape(len(us),len(vs),2)))
    jc=(us,vs,(X,pj7(W).reshape(len(us),len(vs),2)))
    return v,s,q,bk,jc
if __name__=='__main__':
    v,s,q,bk,jc=setup(sys.argv[1])
    BKP=dict(web=[(443,343),(460,347),(478,354)],ringR=[(690,412),(720,425)],slit=[(526,478),(518,510)],ringtop=[(575,265)],ringleft=[(478,380)],ringc=[(583,392)],ringr=[(692,392)],ringbot=[(590,492)],
      cr=[(365,268),(405,277),(443,288),(445,335),(438,385),(425,420),(400,432),(380,425),(350,300),(342,340)],seam=[(470,140),(463,200),(455,260),(445,335)],led=[(370,188),(410,202),(453,216)],wtopfront=[(470,140)],bottom=[(370,471),(440,491),(515,509)],plate=[(366,132),(367,180)])
    for k,p in BKP.items(): print('black',k,pick(s,bk,p).round(1).tolist())
    b2=lambda *p:[(640+x/3.3,120+y/3.3) for x,y in p]
    JP=dict(seam=b2((797,665),(790,750),(785,800),(778,895)),led=b2((720,790),(780,806)),cr=b2((655,880),(755,900)),cres=b2((875,885),(930,868),(960,866)),win=b2((668,590),(668,620),(715,600)),rear=b2((495,645),(650,692)),platebot=b2((740,795),(780,805)),low=b2((1060,820),(900,880),(800,900)))
    for k,p in JP.items(): print('car  ',k,pick(s,jc,p).round(1).tolist())
