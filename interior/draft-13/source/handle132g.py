"""fifth step: room for the mirror switch in the foam. The repair bracket is an option and cuts nothing."""
import sys,time; sys.path.insert(0,'work/w/build')
from build123d import *; from surfmesh import fmesh
val=lambda s:s.is_valid if isinstance(s.is_valid,bool) else s.is_valid(); t=time.time(); T=lambda:round(time.time()-t); A='work/w/c13/all/'
V=lambda s:round(fmesh(s,.08,.3).volume); rd=lambda n:import_step(A+n+'.step').solids()
B=rd('door_handle_bracket'); M=rd('mirror_switch'); print('bracket',[V(s) for s in B],[len(s.faces()) for s in B],'switch',[V(s) for s in M],T(),flush=True)
for n,C in(('door_handle_foam',M),):
    S=rd(n); v0=[V(s) for s in S]; o=[]
    for s in S:
        for c in C: 
            q=s-c; 
            if len(q.solids()): s=q
        o+=[k for k in s.solids() if V(k)>20]
    print(n,v0,'->',[V(s) for s in o],[val(s) for s in o],[len(s.faces()) for s in o],T(),flush=True)
    export_step(o[0] if len(o)==1 else Compound(o),f'work/w/c13/new/{n}.step')
