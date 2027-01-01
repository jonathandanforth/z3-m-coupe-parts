from ov3 import *
SKIP=('c_pillar_trim','quarter_trim','b_pillar_trim','body:hatch','body:roof_lip')
CL=('Rear pillar trim','Padded side trim','B-pillar trim')
def cabin(hatch_open=True,extra_hide=(),ext=True):
    A=load(hide=(SKIP if ext else ())+tuple(extra_hide))
    if hatch_open is False: A+=[a for a in load(only=('body:hatch','body:roof_lip')) if a[0]!='body:hatch_opening']
    A+=load(only=('body:hatch_opening',))
    if ext:
        for f,ks in(('cargo-area',None),('cargo-area-details',None),('cabin-lining',CL)):
            for n,m in pickle.load(open(f'work/w/d11/{f}.pkl','rb')).items():
                if ks is None or n.startswith(ks):
                    if 'Battery' in n or 'Trunk side trim support' in n: continue
                    A.append((n,m,'#d8b400' if n.startswith(('Shelf front','Shelf stud')) else '#3a3b3d'))
    if any(q[0]=='cargo_floor_carpet' for q in A):      # draft 12 brings its own cargo trim
        drop=('Cargo floor','Cargo side wall','Rear side carpet','Side carpet service','Flap push','Padded side trim','Tie-down','Upper side trim stud'); A=[q for q in A if not q[0].startswith(drop)]
    return A
def run(S,c,ph,name,sc=.6,save=True):
    r=S.rgb(c,sc); dp=S.depth(); i=S.ids(); p=cv2.resize(ph,(r.shape[1],r.shape[0]),interpolation=cv2.INTER_AREA)
    r,dp,i=dist(r,c,sc),dist(dp.astype(np.float32),c,sc),dist(i.astype(np.float32),c,sc).astype(int); ln,e=lines(dp,i,c,sc)
    if save: np.savez_compressed(f'work/w/e1/o/{name}.npz',r=r,p=p,dp=dp.astype(np.float32),i=i,e=e,ln=ln,sc=sc); c.save(f'work/w/e1/o/{name}_cam.npz')
    return r,p,dp,i,ln,e
