"""Room for what turns inside the engine: every moving part was turned once round and compared with the fixed ones.
oil pump: rear cover and top of the housing cut back along the paths of connecting rod 1 and of the crankshaft's weight, cover bolts moved round.
flywheel bolts: shorter, so that they end in the crankshaft's flange.  camshaft ledges and head: pockets for the lobes and for the trigger wheel."""
import sys,os,re,math,numpy as np,trimesh,manifold3d as m
sys.path[:0]=['work/cad3p','project/w/cad3/sheets','work'];sys.path.append('project/w/cad3')
from ef2 import W,loc
g=np.load('work/rig.npz');D='project/w/d3/';O='work/t46n/'
def car(v):return W(-v[:,1]-7.7,v[:,0],v[:,2])@g['R'].T+g['t']          # engine axes (x intake, y rear, z up the bores) to the car, 4.6
def eng(v):l=loc((np.asarray(v,float)-g['t'])@g['R']);return np.c_[l[:,1],-(l[:,0]+7.7),l[:,2]]
def man(v,f):q=m.Mesh(np.asarray(v,'f4'),np.asarray(f,'u4'));q.merge();return m.Manifold(q)
def out(k,f):a=k.to_mesh();trimesh.Trimesh(a.vert_properties[:,:3],a.tri_verts).export(f)
def cyl(c,r,y0,y1,n=180):
    k=m.Manifold.cylinder(y1-y0,r,r,n).rotate((-90,0,0)).translate((c[0],y0,c[1]));a=k.to_mesh();return man(car(np.asarray(a.vert_properties[:,:3],float)),a.tri_verts)
def bbe(k):return np.round(k.bounding_box(),1)
def cutboth(n,tools):
    for d in('stl','light'):
        t=trimesh.load(D+d+'/'+n+'.stl');k=man(t.vertices,t.faces);v0=k.volume();q=k
        for c in tools:q=q-c
        p=sorted(q.decompose(),key=lambda a:-a.volume());keep=[a for a in p if a.volume()>1.]
        q=m.Manifold.batch_boolean(keep,m.OpType.Add) if len(keep)>1 else keep[0]
        if d=='stl' and q.num_tri()>19500:
            for e in(.005,.01,.02,.03,.045,.06,.08):
                z=q.simplify(e)
                if z.num_tri()<19500:q=z;break
        out(q,O+d+'_'+n+'.stl');print(n,d,'pieces',len(k.decompose()),'->',len(p),len(keep),'cut mm3',round(v0-q.volume()),'triangles',q.num_tri(),q.status())
if __name__=='__main__':
    from p3_zo import CQ,CH
    which=sys.argv[1]
    if which=='cuts':
        # flywheel bolts end 1.5 mm inside the flange, which starts at y 360
        cutboth('flywheel-bolts',[cyl((0,0),70,340,361.5)])
        for s,n in((1,'intake'),(-1,'exhaust')):
            t=trimesh.load(D+f'stl/camshaft-{n}.stl');v=eng(t.vertices);r=np.hypot(v[:,0]-s*CQ,v[:,2]-CH);y=np.sort(v[(r>27.5)&(v[:,1]>-190),1]);gr=np.split(y,np.where(np.diff(y)>2.5)[0]+1);lo=[]
            for a in gr:
                if lo and a[0]-lo[-1][1]<14.5 and a[-1]-lo[-1][0]<16:lo[-1][1]=a[-1]
                else:lo.append([a[0],a[-1]])
            print(n,'lobes',[[round(float(q),1) for q in a] for a in lo])
            cutboth('bearing-ledge-'+n,[cyl((s*CQ,CH),29.3,a-.9,b+.9) for a,b in lo])
        cutboth('cylinder-head',[cyl((CQ,CH),49.8,-243.8,-234.2,240)])
    if which=='pump':
        import sweep as S,contextlib,io
        U=m.Manifold.batch_boolean([S.place(0,math.radians(d)) for d in np.arange(100,262,1.)],m.OpType.Add)
        a=U.rotate((90,0,0)).project().simplify(.05).offset(1.7,m.JoinType.Round,2.,64)^m.CrossSection.square((130,60)).translate((-65,50));a=a.simplify(.1);P_=max(a.to_polygons(),key=len);P_=np.asarray(P_)
        # turned by 90 degrees about x: (x,y,z) -> (x,-z,y); so height = -second
        sil=[(float(x),-float(y) if y>50.01 else -20.) for x,y in P_];zz=[b for _,b in sil];print('rod path',len(sil),'x',min(x for x,_ in sil),max(x for x,_ in sil),'z',min(zz),max(zz))
        src=open('work/pump5_b.py').read();src=src[:src.index('def plate(')]
        ang='(10,50,140,200,260,320)';assert src.count(ang)==2;src=src.replace(ang,'(-2,34,173,211,262,320)')
        src=src.replace("    A=np.maximum(A,z-FT)\n","    A=np.maximum(A,z-FT)\n    rod=np.maximum(inpoly(q,z,SIL),u-156.4);A=smax(A,-rod,1.)\n    web=np.maximum(np.hypot(q,z)-73.2,np.maximum(u-179.4,130-u));A=smax(A,-web,1.)\n",1)
        ns={'SIL':sil,'__name__':'pump5'};exec(compile(src,'pump5','exec'),ns);t=ns['pump']();print('pump triangles',len(t.faces),t.volume/1e3)
        v=np.asarray(t.vertices,float);v=np.c_[v[:,1],-(v[:,0]+7.7),v[:,2]];t=trimesh.Trimesh(car(v),t.faces);t.invert() if t.volume<0 else None
        from sdfkit import save
        print(save(t,'oil-pump',17500,fine=14000,out='work/t46p'))
        # cover bolts: turn single bolts round the shaft
        for d in('stl','light'):
            b=trimesh.load(D+d+'/oil-pump-bolts.stl');ps=b.split(only_watertight=False);o=[];c=np.array((30.6,-92.5))
            for p in ps:
                e=eng(p.vertices);k=e.mean(0);r=np.hypot(*(k[[0,2]]-c));w=math.degrees(math.atan2(k[2]-c[1],k[0]-c[0]))%360
                if abs(r-31.5)<1.5 and e[:,1].max()>-150 and np.ptp(e[:,0])<14:
                    for old,new in((10,-2),(50,34),(140,173),(200,211),(260,262)):
                        if abs(w-old)<4:
                            q=math.radians(new-old);x=e[:,0]-c[0];h=e[:,2]-c[1];e=np.c_[c[0]+x*math.cos(q)-h*math.sin(q),e[:,1],c[1]+x*math.sin(q)+h*math.cos(q)];p=trimesh.Trimesh(car(e),p.faces);print(d,'bolt',old,'->',new)
                o.append(p)
            trimesh.util.concatenate(o).export(O+d+'_oil-pump-bolts.stl');print(d,len(ps),'pieces')
    if which=='seat':
        # bore for the shaft, seats for pickup and bolts
        def L(f):t=trimesh.load(f);return man(t.vertices,t.faces)
        for d,f in(('stl','work/t46p/oil-pump.stl'),('light','work/t46p/fine/oil-pump.stl')):
            k=L(f);v=k.volume()
            for q in(D+'stl/oil-pump-shaft.stl',D+'stl/oil-pickup.stl',O+'stl_oil-pump-bolts.stl'):k=k-L(q)
            ps=sorted(k.decompose(),key=lambda a:-a.volume());k=ps[0]
            for e in(.003,.006,.01,.02,.03,.045):
                if k.num_tri()<19500:break
                k=k.simplify(e)
            out(k,O+d+'_oil-pump.stl');print(d,'pump',round(v/1e3,1),round(k.volume()/1e3,1),'pieces',[round(p.volume()) for p in ps[:5]],k.num_tri(),k.status())
