"more sheets: the back of the headlight; plate lights and high brake light"
from sheet import *; import sheet as S
C=pickle.load(open('hb4.pkl','rb'))[0]
WH=('housing_rear','headlight_housing.','headlight_housing_l','headlight_housing_r','seal','pivot','adjusting_wheel','adjusting_drive','clip','turn_socket','cover')
def back(d,W):
    ov.HL=d; G=[g for g in lamps('headlight') if any(w in g[0] for w in WH) and not any(w in g[0] for w in('roof','floor','socket_seal','level','seat'))]; ov.HL=NEW; return G
col=lambda n:(255,255,0) if 'seal' in n else (0,255,0) if 'adjust' in n or 'pivot' in n else (255,80,255) if 'clip' in n else (0,255,255) if 'housing' in n else (255,140,0) if 'socket' in n else (255,255,255)
get0=S.get
def get2(n):
    if n in('B1','B2'):
        i=int(n[1])-1; return C[i*9:i*9+9],Image.open(f'hl/{i+1}.png').convert('RGB')
    return get0(n)
S.get=get2; S.SIDE.update(B1=('_r',),B2=('_l',))
S.sheet(['B1','B2'],back(OLD,0),back(NEW,0),col,'out/BA_back.jpg',['Photo (European pair)','Before (draft 2.1)','After (draft 3)'])
S.PL.update(r40P=[(238,150+150),(845,150+150),(830,150+330),(232,150+330)]) 
H0=[(n,*mesh(CAR+n+'.stl')) for n in ('high_brake_light','plate_light_lens_left','plate_light_lens_right')]; H1=load(NEW,'high_brake',only=['lens'],sides='l')+load(NEW,'high_brake',only=['bulb_glass'],sides='l')+load(NEW,'plate_light',only=['lens','lamp_housing'])
for n in('r40P',): print(get0(n)[1].size); get0(n)[1].save('out/r40P_full.png')
S.PL['r40P']=[(262,310),(850,310),(832,622),(240,622)]
S.sheet(['r40P','r40H','r38H'],H0,H1,lambda n:(0,255,0) if 'plate' in n else (0,255,255) if 'lens' in n or n=='high_brake_light' else (255,140,0),'out/BA_small.jpg',['Photo','Before','After (draft 1)'])
