import numpy as np,json,struct,io
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
b=open('/mnt/user-data/uploads/769d5ab5-Scaniverse_2026-12-22_112004.glb','rb').read()
l=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+l]);B=b[28+l:]
print({k:(len(v) if isinstance(v,list) else v) for k,v in j.items()});print(j.get('nodes'))
def acc(i):
    a=j['accessors'][i];bv=j['bufferViews'][a['bufferView']];o=bv.get('byteOffset',0)+a.get('byteOffset',0)
    t={5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[a['componentType']];n={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
    s=bv.get('byteStride',0)
    if s and s!=n*np.dtype(t).itemsize:
        return np.ndarray((a['count'],n),t,B,o,(s,np.dtype(t).itemsize)).copy()
    return np.frombuffer(B,t,a['count']*n,o).reshape(-1,n).copy()
V=[];F=[];C=[];o=0
for m in j['meshes']:
    for p in m['primitives']:
        v=acc(p['attributes']['POSITION']);f=acc(p['indices']).reshape(-1,3).astype(np.int64);uv=acc(p['attributes']['TEXCOORD_0'])
        t=j['materials'][p['material']]['pbrMetallicRoughness']['baseColorTexture']['index'];im=j['images'][j['textures'][t]['source']];bv=j['bufferViews'][im['bufferView']]
        I=np.array(Image.open(io.BytesIO(B[bv.get('byteOffset',0):bv.get('byteOffset',0)+bv['byteLength']])).convert('RGB'));h,w=I.shape[:2]
        c=I[(uv[:,1]*(h-1)).astype(int).clip(0,h-1),(uv[:,0]*(w-1)).astype(int).clip(0,w-1)]
        V.append(v);F.append(f+o);C.append(c);o+=len(v)
v=np.vstack(V)*1000;f=np.vstack(F);c=np.vstack(C);print(len(v),len(f),v.min(0).round(),v.max(0).round())
np.savez('bscan.npz',v=v,f=f,c=c)
