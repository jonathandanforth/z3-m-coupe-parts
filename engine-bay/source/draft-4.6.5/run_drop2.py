from drop65 import *
import sdfkit as sk,json
bump=lambda y,a,b,c,d:np.clip((y-a)/(b-a),0,1)**2*(3-2*np.clip((y-a)/(b-a),0,1))*(1-np.clip((y-c)/(d-c),0,1)**2*(3-2*np.clip((y-c)/(d-c),0,1)))
dm=lambda y:3.2*bump(y,90,130,600,700)
dr=lambda y:16*bump(y,-32,12,95,140)
Yg=Y;gh=np.load('g.npy')[1]
gm=need(['washer-hose-main'],3.5,dx=dm);gr=need(['washer-hose-rear'],3.5,dx=dr)
gh=np.minimum(gh,np.where((Yg>120)&(Yg<215),-8.5,0));gh[Yg>196]=-8.5;gh[Yg>120]=-10;gh[Yg>168]=-13.5;gh[Yg<92]=0;fh=smooth(gh,2)
fm=smooth(np.where(Yg>410,gm[(Yg>380)&(Yg<=410)].min(),gm),2)
bump=lambda y,a,b,c,d:np.clip((y-a)/(b-a),0,1)**2*(3-2*np.clip((y-a)/(b-a),0,1))*(1-np.clip((y-c)/(d-c),0,1)**2*(3-2*np.clip((y-c)/(d-c),0,1)))
fr=smooth(gr,2)
def move(n,f,dx=None,out=None):
    for d in('stl','light'):
        t=trimesh.load(D+d+'/'+n+'.stl');v=np.array(t.vertices);w=np.clip((-560-v[:,0])/30,0,1)
        v[:,2]+=np.interp(v[:,1],Yg,f)*w
        if dx is not None: v[:,0]+=dx(v[:,1])*w
        q=trimesh.Trimesh(v,t.faces,process=False);q.export((O if d=='stl' else OL)+n+'.stl')
        if d=='stl': r=q
    return r
M_={}
for n in('right-harness','right-harness-straps','right-harness-tag'): M_[n]=move(n,fh)
M_['washer-hose-main']=move('washer-hose-main',fm,dm)
M_['washer-hose-rear']=move('washer-hose-rear',fr,dr)
ks={n:sk.man(t) for n,t in M_.items()}
L_=list(ks)
old={n:sk.man(trimesh.load(D+'stl/'+n+'.stl')) for n in L_}
for i,a in enumerate(L_):
    for b in L_[i+1:]: print(a,b,'now',round((ks[a]^ks[b]).volume()),'before',round((old[a]^old[b]).volume()))
bb=json.load(open('work/bb464.json'))
for a in L_:
    B=M_[a].bounds
    for n,b in bb.items():
        if n in L_ or n in('washer-hose','washer-valves'): continue
        b=np.array(b)
        if (B[0]>b[1]).any() or (B[1]<b[0]).any(): continue
        k=sk.man(trimesh.load(D+'stl/'+n+'.stl'));v=(ks[a]^k).volume();w=(old[a]^k).volume()
        if v>1 or w>1: print('  ',a,n,'now',round(v),'before',round(w))
for h,nm in zip(H,('inner','mat')):
    k=sk.man(h) if h.is_watertight else None;print(nm,h.is_watertight,[(a,round((ks[a]^k).volume()),round((old[a]^k).volume())) for a in L_] if k else '')
V=M_['washer-hose-main'].vertices;e=V[V[:,1]>V[:,1].max()-1];print('end of main',e.mean(0).round(1)); k=abs(V[:,1]-400)<3;print(V[k].mean(0).round(1))
for a,b in(('right-harness','washer-hose-main'),('right-harness','washer-hose-rear'),('washer-hose-main','washer-hose-rear')):
    print(a,b,[ (np.round(p.bounding_box()).tolist(),round(p.volume())) for p in (ks[a]^ks[b]).decompose()][:5])
k=sk.man(trimesh.load(D+'stl/front-apron-right.stl'));print('apron/rear',[np.round(p.bounding_box()).tolist() for p in (ks['washer-hose-rear']^k).decompose()][:4])
print([(int(a),round(b,1),round(c,1),round(d,1)) for a,b,c,d in zip(Yg[::4],fh[::4],fm[::4],fr[::4])])
