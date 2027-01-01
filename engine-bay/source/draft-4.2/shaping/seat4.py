"""moves the parts that sit on the redrawn sheets onto them; reads untouched copies in d3keep4.  seat4.py [go]"""
import sys,os,shutil,numpy as np,trimesh,json
from moves3 import top
D='/home/user/w/d3/';K='/home/user/w/d3keep4/';N='/home/user/w/cad3/out/'
XY={'panel-bolt-front':(-3,-5),'panel-bolt':(3,-4),'panel-clip-1':(0,-7),'panel-clip-2':(1,-8),'panel-plug-2':(-3,10),'panel-plug-3':(1,14),'panel-bushing':(-1,-2),'latch-pad':(0,0),'headlight-aim-outer':(0,0)}
P='hood-stop headlight-knob panel-bushing panel-bolt-front panel-bolt panel-clip-1 panel-clip-2 panel-plug-1 panel-plug-2 panel-plug-3 latch-pad radiator-latch'.split()
L='strut-collar strut-nut-1 strut-nut-2 strut-nut-3 fender-knob ground-stud ground-terminal ground-wire harness-clip apron-nut headlight-spring-outer airbox-tab'.split()
Rr='ground-stud-right ground-terminal-right fender-knob-right body-plug-right body-grommet-right tower-bracket-right'.split()
if __name__=='__main__':
    o={n:trimesh.load(f'old4/{n}.stl') for n in('front-panel','front-apron','front-apron-right')};w={n:trimesh.load(N+n+'.stl') for n in o};M={}
    from scipy.spatial import cKDTree
    for S,G in(('front-panel',P),('front-apron',L),('front-apron-right',Rr)):
        t=cKDTree(trimesh.sample.sample_surface(o[S],80000,seed=0)[0])
        for n in G:
            f=(K if os.path.exists(K+f'stl/{n}.stl') else D)+f'stl/{n}.stl';m=trimesh.load(f);q=trimesh.sample.sample_surface(m,4000,seed=0)[0];d=t.query(q)[0];q=q[d<max(6,np.percentile(d,12))][:,:2];x=XY.get(n,(0,0))
            a=top(o[S],q[:,0],q[:,1]);b=top(w[S],q[:,0]+x[0],q[:,1]+x[1]);z=float(np.nanmedian(b-a));M[n]=[x[0],x[1],round(z,2)];print(f'{S:18s}{n:26s}',M[n],'spread',np.nanpercentile(b-a,[10,90]).round(1))
    json.dump(M,open('seat4.json','w'))
    if 'go' in sys.argv:
        from shift import shift
        for n,v in M.items():shift(n,v)
