import trimesh,numpy as np,manifold3d as MF
U='underbody/stl/';D='project/w/d3/stl/'
def M(f,d=(0,0,0),mir=False):
    m=trimesh.load(f);v=np.asarray(m.vertices)+d;fc=np.asarray(m.faces)
    if mir:v=v*[-1,1,1];fc=fc[:,::-1]
    q=MF.Mesh(v.astype('f4'),fc.astype('u4'));q.merge();return MF.Manifold(q)
c=M(U+'front_crossmember.stl');print('crossmember',c.status(),round(c.volume()))
for n in('oil-pan',):
    for mir in((False,True) if n in('engine-mount','engine-mount-nuts') else (False,)):
        a=M(D+n+'.stl',(0,0,-10),mir);i=a^c;v=i.volume();s=''
        if v>1:
            b=i.bounding_box();s='at '+str(np.round(b,1).tolist())
        g=a.min_gap(c,40.) if v<=1 else 0;print(n,'mirrored' if mir else '','overlap mm3',round(v,1),'gap',round(g,1),s)
for dz in(-12,-20,-28):
    a=M(D+'oil-pan.stl',(0,0,-10-dz));print('middle lower by',-dz,'pan overlap',round((a^c).volume(),1),'gap',round(a.min_gap(c,60.),1))
nut=M(U+'control_arm_nuts_front.stl')
for mir in(False,True):print('ball joint nut vs mount',round((M(D+'engine-mount.stl',(0,0,-10),mir)^nut).volume(),1))
