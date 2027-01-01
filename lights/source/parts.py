"""names, colors, materials and sources of every lamp part"""
B={'chrome':'#d9dbde','black':'#202124','clear':'#e9eef0','red':'#b3121b','rubber':'#1b1c1e','zinc':'#b8b39c','steel':'#a9adb2','white':'#d7d9d8','amber':'#e08a1e','glass':'#eef3f4','grey':'#3b3d41','wire':'#8d8478','yellow':'#e2b714'}
MAT={'chrome':('Aluminized PBT','1310'),'black':('PP-T40','1220'),'red':('PMMA',''),'clear':('PMMA',''),'rubber':('EPDM','1150'),'zinc':('CuZn37 brass','8440'),'steel':('Spring steel','7850'),'white':('ABS',''),'amber':('Glass','2500'),'glass':('Glass','2500'),'grey':('PA66 GF30','1370'),'wire':('Tungsten','19300'),'yellow':('PA66','1140'),'gloss':('ABS','')}
P=[('cover','Clear outer cover','clear'),('cover_floor','Black paint on the cover floor and inner side','gloss'),('cover_roof','Ribbed clear top of the cover','clear'),('cover_seal','Seal between cover and housing','grey'),('beam_lens_high','High beam lens','clear'),('beam_lens_low','Low beam lens','clear'),('beam_ring_high','High beam lens, bright edge','satin'),('beam_ring_low','Low beam lens, bright edge','satin'),
 ('turn_lens','Turn signal lens','clear'),('turn_reflector','Turn signal reflector','chrome'),('reflector','Reflector, high and low beam','chrome'),('shield_low','Low beam bulb shield','black'),('housing','Front housing with brackets','black'),('housing_rear','Rear housing','black'),
 ('seal_high','High beam rubber cover ring','rubber'),('seal_low','Low beam rubber cover ring','rubber'),('bulb_seat_high','High beam bulb seat','resin'),('bulb_seat_low','Low beam bulb seat','resin'),
 *[(f'seat_screw_{b}_{i}',f'{B1} beam bulb seat, screw {i}','steel') for b,B1 in (('high','High'),('low','Low')) for i in (1,2,3)],*[(f'turn_screw_{i}',f'Turn signal screw {i}','steel') for i in (1,2,3)],
 *[(f'bulb_{b}_{q}',f'{B1} beam bulb, {t}',c) for b,B1 in (('high','High'),('low','Low')) for q,t,c in (('glass','glass','glass'),('base','base','grey'),('filament','filament and wires','wire'),('ring','rubber ring','rubber'))],
 *[(f'plug_{b}',f'{B1} beam bulb plug','grey') for b,B1 in (('high','High'),('low','Low'))],*[(f'plug_lock_{b}',f'{B1} beam bulb plug, lock','blue') for b,B1 in (('high','High'),('low','Low'))],
 ('turn_bulb_glass','Turn signal bulb, amber glass','amber'),('turn_bulb_base','Turn signal bulb, metal base','zinc'),('turn_bulb_filament','Turn signal bulb, filaments','wire'),('turn_socket','Turn signal bulb holder','grey'),('turn_socket_seal','Turn signal holder, rubber ring','rubber'),
 *[(f'ball_socket_{q}',f'Ball socket, {t}','nylon') for q,t in (('inner','inner adjuster'),('outer','outer adjuster'),('lower','lower pivot'))],*[(f'adjusting_screw_{q}',f'Ball screw, {t}','steel') for q,t in (('inner','inner adjuster'),('outer','outer adjuster'),('lower','lower pivot'))],
 *[(f'adjusting_{p}_{q}',f'{t}, {q} adjuster','grey') for p,t in (('wheel','Knurled wheel'),('drive','Hex drive')) for q in ('inner','outer')],('pivot_cap','Lower pivot cap','grey'),('side_scale','Side aim scale','grey'),
 ('level_cover','Bubble level, clear cover','clear'),('level_scale','Bubble level, scale','grey'),('level_vial','Bubble level, vial','glass'),*[(f'clip_{i}',f'Lens clip {i}','steel') for i in range(1,8)],
 *[(f'vent_{q}',f'Rubber vent, {t}','rubber') for q,t in (('high','high beam'),('low','low beam'),('turn','turn signal'))],*[(f'mount_screw_{i}',f'Mounting screw, {t} bracket','steel') for i,t in ((1,'inner'),(2,'outer'))],('label','Blank label','white'),('wires','Bulb wires','rubber'),('cable','Turn signal cable','rubber'),('plug','Turn signal cable plug','grey')]
OWN=('headlight_beam_lens_low',)   # parts whose right version is not a mirror image
B.update(satin='#c9c5bb',resin='#d9731c',blue='#1f4fa8',nylon='#e4e3dc'); MAT.update(satin=('Aluminized PBT','1310'),resin=('PEI','1270'),blue=('PBT','1310'),nylon=('POM','1410'))
HEAD=[('headlight_'+a,b,c) for a,b,c in P]
N={'reverse':'Reversing light','fog':'Inner red light','brake':'Brake light','turn':'Turn signal','tail_inner':'Tail light, inner','tail_outer':'Tail light, outer'}
TAIL=[('taillight_lens_red','Red lens','red'),('taillight_lens_clear_turn','Clear turn signal window','clear'),('taillight_lens_clear_reverse','Clear reversing light window','clear'),('taillight_housing','Housing','white'),('taillight_gasket','Gasket to the body','rubber'),('taillight_gasket_strip','Edge seal strip','rubber')]
for k,t in N.items():
    TAIL.append(('taillight_socket_'+k+('_yellow' if k=='turn' else ''),t+', bulb holder','yellow' if k=='turn' else 'grey')); TAIL.append(('taillight_contact_'+k,t+', holder contact','zinc'))
    if 'tail' in k: TAIL+=[(f'taillight_bulb_{k}_glass',t+', bulb','glass')]
    else: TAIL+=[('taillight_turn_bulb_glass' if k=='turn' else f'taillight_bulb_{k}_glass',t+(', bulb, amber glass' if k=='turn' else ', bulb glass'),'amber' if k=='turn' else 'glass'),(f'taillight_bulb_{k}_base',t+', bulb base','zinc')]
    TAIL.append((f'taillight_bulb_{k}_filament',t+', bulb filament','wire'))
for i in range(1,7): TAIL+=[(f'taillight_stud_{i}',f'Mounting stud {i}','steel'),(f'taillight_spacer_{i}',f'Spacer {i}','grey'),(f'taillight_nut_{i}',f'Flange nut M5, {i}','zinc')]
B['gloss']='#17181a'
def S_(pre,name,rows): return [(pre+'_'+a,name+', '+b,c) for a,b,c in rows]
_b=[('bulb_glass','bulb, glass','{g}'),('bulb_filament','bulb, filament','wire'),('bulb_contacts','bulb, contacts','steel'),('socket','bulb holder','grey'),('socket_pins','bulb holder, pins','zinc'),('socket_seal','bulb holder, rubber ring','rubber'),('cable_plug','cable plug','black'),('cable','cable','rubber'),('clip','spring clip','steel')]
_bb=lambda g:[(a,b,c.format(g=g)) for a,b,c in _b]
SMALL=[*S_('side_marker','Front side marker',[('lens','clear lens','clear'),('reflector','reflector','satin'),('housing','housing','grey'),('gasket','gasket','rubber')]+_bb('glass')),
 *S_('side_repeater','Side turn signal',[('lens','clear lens','clear'),('reflector','reflector','satin'),('housing','housing','grey'),('gasket','gasket','rubber')]+_bb('amber')),
 *S_('plate_light','License plate light',[('lens','clear lens','clear'),('lamp_housing','housing','grey'),('gasket','gasket','rubber')]+_bb('glass'))]
HIGH=S_('high_brake','High brake light',[('lens_red','red lens','red'),('cap','cap','black'),('board','circuit board','grey'),('bulb_glass','23 bulbs, glass','glass'),('bulb_filament','23 bulbs, filaments','wire'),('bulb_contacts','23 bulbs, contacts','steel'),('screw','screws','steel'),('clip','clips','steel'),('seal','seal to the roof lip','rubber'),('cable','cable','rubber'),('cable_seal','cable grommet','rubber'),('cable_plug','cable plug','black')])

if __name__=='__main__':
    import os,glob
    have={os.path.basename(f)[:-4] for f in glob.glob('work/w/out/*.stl')}; want={a for a,_,_ in HEAD+TAIL+SMALL+HIGH}|{o+'_right' for o in OWN}; print(len(HEAD),len(TAIL),'missing',want-have,'extra',have-want)
