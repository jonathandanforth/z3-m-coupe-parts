"""vent and switch parts from their own axes (scan mm) into the dash; left from the scan, right mirrored"""
import numpy as np,trimesh,json
M=np.array(json.load(open('interior/source/overlay/scan-2026-12-29-1907.json'))['matrix']); q=np.load('work/vdepth.npz'); SH=np.array([7,-14,-25.]); k=1.01
r=M[:3,:3]/np.linalg.norm(M[:3,:3][:,0]); X,Y,n=[r@(q[a]/np.linalg.norm(q[a])) for a in('X','Y','n')]; C=q['C']/1000@M[:3,:3].T+M[:3,3]+SH
A=np.eye(4); A[:3,:3]=np.c_[X,Y,n]*k; A[:3,3]=C
if __name__=='__main__':
    print(A.round(4).tolist(),np.linalg.det(A[:3,:3]).round(4)); np.save('place18.npy',A)
