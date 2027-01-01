"""Tile 22, FAILED in print on 28 December 2026, kept for the record: the tight leather on a flat tile printed face up. usage: flat_leather.py OUT.stl"""
import sys,numpy as np,trimesh; sys.path[:0]=['../texture-library','../texture-tiles/source']
import skins,tiles; from tiles import *
def tile(tex,up,edge=.12,**k):
    b=rrect(W,W,R,0,T); m=b.to_mesh(); t=trimesh.Trimesh(m.vert_properties[:,:3],m.tri_verts,process=False)
    keep=lambda p,n:(p[:,2]>T-.01)*ss((18.9-np.maximum(abs(p[:,0]),abs(p[:,1])))/.6)
    # split so only the top gets the fine mesh: texture a thin plate, join to the base
    cap=rrect(W,W,R,T-.8,T).to_mesh(); c=trimesh.Trimesh(cap.vert_properties[:,:3],cap.tri_verts,process=False)
    q=skins.skin(c,tex,keep=keep,edge=edge,up=up,allow_flat=True,**k); return man(q.vertices,q.faces)+rrect(W,W,R,0,T-.8)
if __name__=='__main__':
    m=tile('leather',[0,0,1],edge=.12)-label(22,'LEATHER',1.36).mirror([1,0,0]).translate([0,0,-1]); stl(m,sys.argv[1]); print(m.num_tri(),len(m.decompose()))
