import sys; sys.path[:0]=['work/ov']
from crops import *
def ovl(names,crop,sc=1):
    p,im=cc(crop); im=im.convert('RGB'); W,H=im.size; G=[]
    for n,c in names:
        v,f=mesh(CAR+n+'.stl' if '/' not in n else n)[:2]; G.append((n,v,f)); 
    ID,Z,N=render(p,G,W,H); e=edges(ID); A=np.asarray(im).copy(); lo=np.maximum(ID,np.maximum(np.roll(ID,1,0),np.roll(ID,1,1))); C=np.array([(0,255,255)]+[c for _,c in names],np.uint8); A[e]=C[lo[e]]; return Image.fromarray(A)
if __name__=='__main__':
    w,g,m,c=(255,255,255),(0,255,0),(255,0,255),(0,255,255)
    L=[('plate_light_housing_left',m),('plate_light_housing_right',m),('plate_light_lens_left',g),('plate_light_lens_right',g),('plate_mount',c),('plate_blank',w),('lock_cylinder',m),('hatch_badge_blank',w)]; H=[('high_brake_light',w),('roof_lip',c)]
    R=[ovl(L,'r40P'),ovl(L,'r38P'),ovl(H,'r40H'),ovl(H,'r38H')]; b=Image.new('RGB',(2420,1500))
    for i,r in enumerate(R): b.paste(r.crop((0,150,1210,900)) if i<2 else r.crop((0,0,1210,600)),(i%2*1210,i//2*750))
    b.save('out/p1.jpg',quality=88)
