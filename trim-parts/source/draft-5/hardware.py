"""real caps, rivets and the locking knob (loose-hardware/, measured from the owner's own pieces) put in the places of the older estimated ones"""
import os; os.environ['CAR']='1'
from lib import *; import lib,numpy as np
S='loose-hardware/step/'; D='trim-parts/car/'
rd=lambda n:cq.importers.importStep(S+n+'.step').solids().vals()
def places(n): # middle of each old piece, its axis, and where its head's seat lies
    o=[]
    for c in trimesh.load(D+n+'.stl').split(only_watertight=False):
        b=c.bounds; o.append((b[0],b[1],c))
    return o
def put(n,parts,axis,seat):
    l=[]
    for lo,hi,c in places(n):
        m=(lo+hi)/2; a=np.array(axis(m),float); p=m.copy(); k=int(np.argmax(abs(a))); p[k]=seat(lo[k],hi[k],m,c)
        L=cq.Location(cq.Plane(origin=tuple(map(float,p)),xDir=(0,0,1) if k!=2 else (1,0,0),normal=tuple(map(float,a))))
        for q in parts: l+=[s.moved(L) for s in rd(q)]
    s,m=export1(n,cq.Workplane(cq.Compound.makeCompound(l))); print(n,len(s),all(q.isValid() for q in s),m.is_watertight,m.bounds.round(1).tolist(),len(m.faces))
def wide(c,k): # side of the piece that carries the wide head
    v=c.vertices; lo,hi=v[:,k].min(),v[:,k].max(); j=[i for i in range(3) if i!=k]; r=np.ptp(v[v[:,k]>hi-.6][:,j],axis=0).max(),np.ptp(v[v[:,k]<lo+.6][:,j],axis=0).max(); return 1 if r[0]>r[1] else -1
if __name__=='__main__':
    put('trim_cover_rivets',('loose_push_rivet_sleeve','loose_push_rivet_screw'),lambda m:(0,1,0),lambda lo,hi,m,c:hi-3.7)
    put('trim_storage_box_caps',('loose_storage_box_cap',),lambda m:(0,1,0),lambda lo,hi,m,c:lo)
    put('trim_tailgate_screw_caps',('loose_grained_screw_cap',),lambda m:(0,-1,0),lambda lo,hi,m,c:hi)
    put('trim_console_screw_caps',('loose_grained_screw_cap',),lambda m:(np.sign(m[0]),0,0),lambda lo,hi,m,c:lo if m[0]>0 else hi)
    put('trim_floor_mat_lock_button',('loose_slotted_knob',),lambda m:(0,0,1),lambda lo,hi,m,c:hi-2.8)
