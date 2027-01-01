# cargo area from the silver car's camera: photo | model | outline.  cg.py OUT x0 y0 x1 y1 H [new]
import sys,json; from scn import *; import glob
out,x0,y0,x1,y1,H=sys.argv[1],*map(float,sys.argv[2:6]),int(sys.argv[6]); new=len(sys.argv)>7
c=camload('o/s1_fit.npz'); im=Image.open('s1.png').convert('RGB'); k=H/(y1-y0); W=int((x1-x0)*k); ph=np.array(im.crop((int(x0),int(y0),int(x1),int(y1))).resize((W,H),3)); ph=np.clip((ph/255.)**.6*255,0,255).astype('uint8')
d=Cam(c.rv,c.C,c.f*k,W,H,(c.cx-x0)*k,(c.cy-y0)*k,c.k1)
A=[a for a in cabin(extra_hide=('body:hatch_glass',)) if not a[0].startswith(('trim_','rear_cover'))]
import trimesh
for f in sorted(glob.glob('trim-parts/car/trim_amplifier_cover*.stl')+glob.glob('trim-parts/car/trim_subwoofer*.stl')+glob.glob('cargo-cover-case/car/*.stl')+[f for f in glob.glob('trim-parts/car/trim_luggage_*.stl') if not any(k in f for k in('cassette','rollers','_end_','support','clips','spacers','nuts'))]+glob.glob('work/w/out/trim_partition*.stl')+glob.glob('work/w/out/trim_storage*.stl')+glob.glob('cargo-cover-case/car/*.stl')): 
    if 'net_bar' in f or f.endswith('net.stl'): continue
    A.append(('t:'+os.path.basename(f)[:-4],trimesh.load(f),'#4a4b4e'))
if new:
    drop=('Cargo floor','Cargo side wall','Rear side carpet','Side carpet service','Flap push','Padded side trim','Tie-down','quarter_trim','body:Cargo floor','Upper side trim stud'); A=[a for a in A if not a[0].startswith(drop)]
    for M in('cargo','cargorail'):
        if not os.path.exists(f'work/w/out/{M}.json'): continue
        for q in json.load(open(f'work/w/out/{M}.json')):
            g=trimesh.load(f"work/w/out/{q['name']}.stl"); L_=[g]
            if M=='cargorail': k_=g.copy(); k_.apply_scale([-1,1,1]); L_.append(k_)
            for g in L_: A.append(('n:'+q['name'],g,q['color']))
A=[(n,m,{'Cargo floor':'#6a6c70','Rear side carpet, left':'#7d7f86','Rear side carpet, right':'#7d7f86','Side carpet service flap, right':'#9a9ca2'}.get(n,'#5c5e63' if n.startswith('Cargo side') else '#3f4044' if n.startswith('Padded') else col)) for n,m,col in A]
S=Scene(A,lights='light kit'); a=S.rgb(d,1.); dp=S.depth(); i=S.ids(); ln,_=lines(dp,i,d,1.); ln=ln.astype(bool)
np.savez('o/_c.npz',dp=np.nan_to_num(dp,nan=9e3).astype(np.float32),ids=i.astype(np.int32),names=np.array([q[0] for q in S.a]))
o=np.hstack([ph,np.clip((a/255.)**.75*255,0,255).astype('uint8'),over(ph,ln)]); im=Image.fromarray(o); f=min(1,1990/im.size[0]); im.resize((int(im.size[0]*f),int(im.size[1]*f)),1).save(out,quality=90); print(im.size)
