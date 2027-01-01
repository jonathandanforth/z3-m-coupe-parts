import sys; H=float(sys.argv[1]) if len(sys.argv)>1 else 1.
import numpy as np,trimesh,json
src=open('/tmp/w/r3/rear.py').read()
from scipy.interpolate import splprep,splev,RegularGridInterpolator
from scipy.ndimage import gaussian_filter,gaussian_filter1d,distance_transform_edt as edt
from scipy.spatial import cKDTree
from shapely.geometry import Polygon
from shapely import contains_xy,distance,points
import manifold3d as m3
T,GAP,PG=4.4,1.5,3.5
TS=4.2
def spl(p,n,s=0): t,_=splprep(np.array(p,float).T,s=s); return np.array(splev(np.linspace(0,1,n),t)).T
E=spl([(630,168),(680,168),(715,170),(745,176),(768,190),(782,212),(789,240),(793,270),(795,300),(794.5,340),(794,380),(796,410),(798,440)],1400,20)
S=np.r_[0,np.cumsum(np.linalg.norm(np.diff(E,axis=0),axis=1))]; tt=np.gradient(E,axis=0); tt/=np.linalg.norm(tt,axis=1,keepdims=True); N=np.c_[tt[:,1],-tt[:,0]]; TE=cKDTree(E)
# where the arch plastic and the fender edge stand, by height (car model and the whole-car scan)
zk=np.array([90,300,330,340,360,380,400,420,445]); yk=np.array([379,379,377,374,365,355,346,339,332.]); zl=np.arange(80,460.); yl=gaussian_filter1d(np.interp(zl,zk,yk),12); wy=lambda z:np.interp(z,zl,yl)
Yw=wy(E[:,1]); sz=lambda x,z:S[TE.query([x,z])[1]]
kn=[(0,40),(sz(650,168),41),(sz(715,170),47),(sz(782,212),51),(sz(789,240),51),(sz(795,300),42),(sz(794,340),33),(sz(794,380),26),(sz(796,410),19),(S[-1],15)]
Dc=gaussian_filter1d(np.interp(S,*np.array(kn).T),50); crest_o=np.full(len(S),PG+T/2)
Cx=E+crest_o[:,None]*N; k0=abs(Cx[:,0]-652).argmin(); k1=abs(Cx[:,1]-411).argmin(); C=Cx[k0:k1+1]
rim=spl([(651,160),(650,140),(653,124),(664,119),(690,117.5),(722,118),(750,123),(775,135),(793,156),(802,186),(806,230),(808,275),(809.5,320),(810,360),(809,392),(805,409)],500,4)
SK=Polygon(np.r_[rim,C[::-1]]).buffer(0); SK=max(SK.geoms,key=lambda g:g.area) if SK.geom_type!='Polygon' else SK
web=spl([(651,168),(653,190),(657,215),(660,245),(663,266),(671,277),(684,279.5),(704,279),(722,286),(735,302),(743,327),(749,354),(753,384),(757,404),(766,415),(779,415),(784,405)],600)
kk=(E[:,0]>651)&~((E[:,1]>396)&(E[:,0]>760)); WB=Polygon(np.r_[web,((E+(PG+T/2)*N)[kk])[::-1]]).buffer(0); WB=max(WB.geoms,key=lambda g:g.area) if WB.geom_type!='Polygon' else WB
print('skirt',[round(v) for v in SK.bounds],'web',[round(v) for v in WB.bounds])
x=np.arange(640,822,H); z=np.arange(108,426,H); X,Z=np.meshgrid(x,z); P=np.c_[X.ravel(),Z.ravel()]; yy=np.arange(325,442,H)
hc=1.5; Xc,Zc=np.meshgrid(np.arange(636,826,hc),np.arange(104,430,hc)); ins=contains_xy(SK,Xc,Zc); q=np.c_[Xc.ravel(),Zc.ravel()]; dc,ic=cKDTree(C).query(q); dr,_=cKDTree(rim).query(q); U0=np.where(dc<dr,0.,1.).reshape(Xc.shape); U=np.where(ins,(dc/(dc+dr+1e-6)).reshape(Xc.shape),U0)
for _ in range(3000): U=np.where(ins,.25*(np.roll(U,1,0)+np.roll(U,-1,0)+np.roll(U,1,1)+np.roll(U,-1,1)),U0)
yc=gaussian_filter((Yw+Dc)[k0:k1+1][ic].reshape(Xc.shape),5); yf=wy(Zc)-GAP-T/2
# the inner end stays deep, closed by its own wall
r_in=np.clip((Zc-117)/44,0,1); r_in=(.35+.6*r_in)*np.clip((672-Xc)/22,0,1)
SY=yf+(yc-yf)*(((1-U)**1.3)**4+r_in**4)**.25
# the molded crease that meets the line between fender and sill
cr=(Zc-(352-.9*(Xc-797))); SY=SY-1.3*np.exp(-np.clip(-cr,0,None)/14)*(cr<0)*np.clip((Zc-250)/40,0,1); SY=gaussian_filter(SY,.8)
SYf=gaussian_filter(RegularGridInterpolator((Zc[:,0],Xc[0]),SY,bounds_error=False,fill_value=None)(P[:,::-1]).reshape(X.shape),1./H); WY=wy(Z)-GAP-T/2
def sheet(Yh,poly,t,yy,grow=0):
    gy,gx=np.gradient(Yh,H); n=np.sqrt(1+gx**2+gy**2); pt=points(X,Z); de=distance(poly.exterior,pt); de=np.where(contains_xy(poly,X,Z),-de,de); a=np.abs(yy[:,None,None]-Yh)/n; e=np.maximum(de+t/2,0); return (np.sqrt(a*a+e*e)-t/2).astype('f4'),de
web_s,dW_=sheet(WY,WB,T,yy); sk_s,dS_=sheet(SYf,SK.buffer(.5),TS,yy)
_,i=TE.query(P)
for _ in range(4): r=P-E[i]; i=np.clip(np.searchsorted(S,S[i]+(r*tt[i]).sum(1)*.7),0,len(E)-1)
r=P-E[i]; oo=(r*N[i]).sum(1).reshape(X.shape); si=S[i].reshape(X.shape); Yi=Yw[i].reshape(X.shape); Di=Dc[i].reshape(X.shape); ke=np.maximum(np.maximum(S[k0]-si,si-S[k1]),0)
yv=yy[:,None,None]; D=yv-Yi; v=np.maximum(np.maximum(-GAP-T/2-D,D-Di),0); lead=np.where(abs(oo)<40,np.sqrt((oo-PG-T/2)**2+v*v+ke**2)-T/2,60).astype('f4'); bead=(np.sqrt((oo-PG-T/2)**2+(D-Di)**2+ke**2)-3.1).astype('f4')
smin=lambda a,b,k:(lambda h:b*(1-h)+a*h-k*h*(1-h))(np.clip(.5+.5*(b-a)/k,0,1))
F=smin(smin(web_s,lead,7.),sk_s,4.5); F=smin(F,bead,2.); 
# thin raised rim along the free edge of the web, wheel side
k=(dW_<0)&(dW_>-3.2)&(oo<-8); g=np.sqrt(((dW_+1.7)/1.5)**2+((yv-(WY-T/2))/1.3)**2)*1.3-1.3; F=np.where(oo<-6,smin(F,g.astype('f4'),.8),F)
# inner end wall and three ribs that tie the arm's skirt to the ledge
def plate(pos,ax,t):   # fills between the wheel face plane and the skirt, under the ledge
    c=X if ax=='x' else Z; inside=np.maximum(dS_+1.,oo*-1+PG); s=np.maximum(np.maximum(np.maximum(abs(c-pos)-t/2,inside),yv-SYf),(WY-T/2)-yv); return s.astype('f4')
F=smin(F,plate(653.2,'x',3.6),1.5)
for gx in(678,703,728,753):
    g=np.maximum(np.maximum(abs(X-gx)-2.,dS_+3),PG-oo)[None]; g=np.maximum(g,np.maximum(yv-SYf,(WY-T/2+np.clip(oo-PG-12,0,None)*.7)-yv)).astype('f4'); F=smin(F,g,2.5)
for zr in(300,352,372): F=smin(F,np.maximum(plate(zr,'z',2.),(WY+8)-yv).astype('f4'),1.)
paint=np.where((D>-1)&(oo>-30)&(yv>WY+T/2+1.6),oo-(PG-.6),9).astype('f4'); F=np.maximum(F,-paint*-1*-1)
SCR=[('web',694,236),('arm',768,394)]; info=[]
for nm,a,b in SCR:
    ya=float(wy(b)-GAP-T/2); sl=float((wy(b+4)-wy(b-4))/8); n=np.array([0,1,-sl]); n/=np.linalg.norm(n); info.append((nm,[a,ya,b],n.tolist()))
REST=[('r1',683,196),('r2',738,206)]
for nm,a,b in REST: info.append((nm,[a,float(wy(b)-GAP-T/2),b],[0,1,0]))
# the two windows for the clips, rounded corners
WIN=[('low',737,246,20,24),('high',760,359,18,22)]
for nm,a,b,w,h_ in WIN:
    c0=a+w/2; dx=abs(X-c0)-w/2+3; dz=abs(Z-b)-h_/2+3; d=np.hypot(np.maximum(dx,0),np.maximum(dz,0))+np.minimum(np.maximum(dx,dz),0)-3; F=np.where(abs(yv-WY)<9,np.maximum(F,-d),F); info.append(('win_'+nm,[c0,float(wy(b)-GAP-T/2),b],[w,h_]))
json.dump(dict(items=info,T=T,GAP=GAP),open('finfo.json','w'))
from skimage.measure import marching_cubes
def mesh(F,sm=.5):
    G=np.pad(gaussian_filter(F.astype('f4'),sm),1,constant_values=5); v,f_,_,_=marching_cubes(G,0.); v=(v-1)*H; v=np.c_[v[:,2]+x[0],v[:,0]+yy[0],v[:,1]+z[0]]; M=trimesh.Trimesh(v,f_); 
    if M.volume<0: M.invert()
    q=m3.Manifold(m3.Mesh(M.vertices.astype('f4'),M.faces.astype('u4'))); q=q.simplify(.03)
    from scipy.spatial.transform import Rotation as Ro
    for nm,o,nv in info:
        if nm[:3]=='win': continue
        R_=Ro.align_vectors([nv],[[0,0,1]])[0].as_matrix(); tr=lambda m:m.transform(np.c_[R_,o])
        if nm[0]=='r': q=q+tr(m3.Manifold.cylinder(GAP+1.3,19,12,128).translate([0,0,T/2-1.5]))
        else: q=q+tr(m3.Manifold.cylinder(GAP+1.3,12,8.5,96).translate([0,0,T/2-1.5]))-tr(m3.Manifold.cylinder(24,2.75,2.75,64).translate([0,0,-12]))-tr(m3.Manifold.cylinder(2.5,9.9,9.9,96).translate([0,0,-T/2-2.5]))
    c=q.decompose(); print(q.status(),[round(a.volume()/1000,1) for a in c][:5]); r=max(c,key=lambda a:a.volume()).to_mesh(); return trimesh.Trimesh(r.vert_properties[:,:3],r.tri_verts)
M=mesh(F); print('watertight',M.is_watertight,M.bounds.round().tolist(),'cm3',round(M.volume/1000),len(M.faces)); M.export('front_whole.stl')
v=M.vertices; r=np.hypot(v[:,1],v[:,2]-318); print('least gap to a 317 mm radius tire',round((r-317).min(),1),'at',v[r.argmin()].round())
w=v[:,[0,2]]; best=min((max(np.ptp(w@np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]),axis=0)),np.degrees(a)) for a in np.radians(range(0,180,2))); print('smallest square bed flat',best)
from scipy.spatial.transform import Rotation as Ro
hv=M.convex_hull.vertices; hv=hv-hv.mean(0); b2=None
for a in range(0,360,4):
  for b in range(-40,41,4):
    for c in range(0,90,3):
        p=hv@Ro.from_euler('yxz',[a,b,c],degrees=True).as_matrix().T
        # x,y = bed after laying the car's y upright
        e=np.ptp(p,axis=0); m_=max(e[0],e[2]); 
        if e[1]<200 and (b2 is None or m_<b2[0]): b2=(m_,a,b,c,e.round())
print('smallest square bed tipped',b2)
np.savez('ffield.npz',F=F)
