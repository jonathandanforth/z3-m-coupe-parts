exec(open('cam.py').read())
p=np.load('p2.npy');C=p[:3];R=Ro.from_rotvec(p[3:6]).as_matrix();f=p[6]*1000
ray=lambda u,v:(lambda d:d/np.linalg.norm(d))(R.T@np.array([(u-W/2)/f,(v-H/2)/f,1]))
def line(a,b,Z=None,Y=None):   # edge parallel to X seen as an image line: its Y at height Z
  n=np.cross(ray(*a),ray(*b));n/=np.linalg.norm(n);return C[1]-n[2]/n[1]*(Z-C[2]) if Z is not None else C[2]-n[1]/n[2]*(Y-C[1])
E1=((0,483),(297,430));E2=((0,636),(248,567));E3=((248,567),(428,514.5))
for Z in(841,851,861,871): print('front top edge Z',Z,'Y',round(line(*E1,Z=Z),1))
for Z in(804,814,824,834): print('rear top edge Z',Z,'Y',round(line(*E2,Z=Z),1),round(line(*E3,Z=Z),1))
for Z in(804,814,820): print('lower strip top/bottom Z',Z,round(line((281,576),(408,536),Z=Z),1),round(line((282,581),(387,551),Z=Z),1))
def onsec(u,v,sec):  # point where the ray meets the extruded section polyline (Y,Z)
  d=ray(u,v);o=[]
  for a,b in zip(sec[:-1],sec[1:]):
    a,b=np.array(a,float),np.array(b,float);e=b-a;n=np.array([-e[1],e[0]]);t=((a-C[1:])@n)/(d[1:]@n);q=C+t*d;s=((q[1:]-a)@e)/(e@e)
    if t>0 and -.02<=s<=1.02:o.append((t,q.round(1).tolist()))
  return min(o)[1] if o else None
S=[(2150,861.5),(2168,861),(2199,859.6),(2220,857.2),(2240,852.8),(2257,846.5),(2270,838),(2278,828),(2279,824),(2281,815)]
for n,uv in dict(front=(297,430),c1=(311.6,439.5),notch=(351.8,467.6),c3=(390,491),c4=(408.6,503),tip=(429,514),screw=(331.4,463.5)).items(): print(n,onsec(*uv,S))
def onX(u,v,ax,val): d=ray(u,v);t=(val-C[ax])/d[ax];return (C+t*d).round(1).tolist()
print('mm per px near end',np.linalg.norm(np.array([-560,2220,850])-C)/f)
for n,uv in dict(net_roll=(308,430),strip_far=(350,429),strip_near=(318,433),plate_top=(354,433),clip_t=(400,458),clip_b=(402,482),clipl=(392,470),clipr=(410,470),brk_low=(408,500)).items(): print(n,'if Z=850',onX(*uv,2,850),'if Z=830',onX(*uv,2,830))
