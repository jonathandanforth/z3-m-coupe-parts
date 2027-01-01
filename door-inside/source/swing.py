import sys;sys.path[:0]=['work/w/src'];from check import man,mf,A,np,trimesh
from hw import PIN
fix={'fender':'work/w/n/Front_fender_left.stl','sill':'work/w/n/Sill_left.stl','trim':'work/w/n/Footwell_side_trim_with_loudspeaker_grille_post_and_sill_end_left.stl','tread':'work/w/n/Door_sill_tread_left.stl','inner sill':'work/w/n/Door_sill_inner_steel_box_left_approximate.stl','hood':'work/w/n/Hood.stl'}
fix={k:man(trimesh.load(v)) for k,v in fix.items()}; fix['post half']=A['door_hinge_post_half']; fix['connector']=A['door_connector']; print({k:v is None for k,v in fix.items()})
mv={'skin':man(trimesh.load('work/w/m/Door_left.stl')),'shell':A['door_shell'],'hinge':A['door_hinge_door_half']}
for a in(tuple(map(float,sys.argv[1:])) or (2,5,10,15,25,40,55,62,67)):
    r=[]
    for n,m in mv.items():
        q=m.translate((-PIN[0],-PIN[1],0)).rotate((0,0,-a)).translate((*PIN,0))
        for k,f in fix.items():
            if f is not None:
                v=(q^f).volume()/1e3
                if v>.03:r.append((n,k,round(v,2)))
    print(a,r)
