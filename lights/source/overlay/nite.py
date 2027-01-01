"the owner's own night photo of the front left corner: camera from wheels, gill, door edge, washer jets and side marker, never from the lamp; then the headlight over it"
import sys; sys.path[:0]=['work/ov','work/w']
from crops import *
q=pickle.load(open('front_pts.pkl','rb'))[0]
U=dict(W=(513,1569,0),WR=(954,1337,0),DT=(738.5,1327),DB=(702,1471,.6),GF=(631,1332.5),GR=(736.5,1304),FT=(298,1571),FB=(298,1591),RT=(396,1560),RB=(392,1577),NL=(391,1176,.5),NR=(147,1133,.5),CI=(-5,1492,0),CO=(368,1430,0),TT=(273,1430,0))
q['NL']=np.array([290.,360,870]); q['NR']=np.array([-290.,360,870])
P={k:(q[k],np.array(v[:2],float),*(v[2:] or (1.,))) for k,v in U.items()}
p=fit(P,(2300,-3600,1500),(500,0,600),1500,(593,1287),loose=(500,20)); np.save('cN.npy',p)
x,y,w,h,z=0,1380,420,240,4
c=p.copy(); c[6]*=z; c[7]=(c[7]-x)*z; c[8]=(c[8]-y)*z; im=Image.open('up/b33c61a7.jpg').convert('RGB').crop((x,y,x+w,y+h)).resize((w*z,h*z),3); im.save('out/nite0.png')
G=[g for g in lamps('headlight',only=['cover','beam_lens_low','beam_lens_high','turn_lens','shield']) if g[0].endswith('_l')] + [g for g in lamps('side_marker',only=['lens','gasket']) if g[0].endswith('_l')]; print([g[0] for g in G])
ID,Z,N=render(c,G,*im.size); A=np.asarray(im).copy()
for g in G:   # each part's own outline, also through the clear cover
    i,_,_=render(c,[g],*im.size); e=edges(i); e|=np.roll(e,1,0); A[e]=(0,255,255) if 'cover' in g[0] else (255,0,255) if 'marker' in g[0] else (0,255,0)
b=Image.new('RGB',(w*z,h*z*2)); b.paste(im,(0,0)); b.paste(Image.fromarray(A),(0,h*z)); b.save('out/nite.jpg')
