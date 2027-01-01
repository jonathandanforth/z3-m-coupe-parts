import ovt,numpy as np,glob,cv2,sys
W,H=1800,1350
PT={'tipL':((290,1139),(382,3123,577)),'tipR':((1668,1155),(-382,3123,577)),'strk':((954,1008),(0,3080,664)),'tdL':((445,692),(438,2626,513)),'tdR':((1497,690),(-438,2626,513)),
'radio':((961,31),(0,1100,688))}
def solve(PT,**k):
    n=list(PT); f,r,t,res=ovt.pnp([PT[a][0] for a in n],[PT[a][1] for a in n],W,H,f0=[900,1200,1500,2000],**k)
    print('f',round(f),'rms',np.sqrt((res**2).sum(1).mean()).round(1)); print({a:tuple(np.round(v,1).tolist()) for a,v in zip(n,res)}); return f,r,t
if __name__=='__main__':
    cam=solve(PT)
    N=[('tailgate__Tailgate_sill_trim_inner',(1,1,0)),('tailgate__Tailgate_seal',(1,.5,0)),('cargo-area-details__Loading_sill_molded_pattern',(1,0,1)),('taillights__Taillight_red_lens_left',(1,.2,.2)),('taillights__Taillight_red_lens_right',(1,.2,.2)),('cargo-area-details__Rear_side_carpet_left',(0,.8,1)),('cargo-area-details__Rear_side_carpet_right',(0,.8,1)),('cabin-lining__Rear_pillar_trim_beside_the_hatch_left',(.6,.6,1)),('cabin-lining__Rear_pillar_trim_beside_the_hatch_right',(.6,.6,1)),('cargo-area__Tie_down_loop_left',(1,1,1)),('cargo-area__Tie_down_loop_right',(1,1,1)),('cargo-area__Cargo_floor',(.2,.5,1)),
       ('trunk*Amplifier_and_CD*',(0,1,.3)),('trunk*__Subwoofer_cover*',(0,1,.3)),('trunk*cassette*',(0,1,.3)),('trunk*end_cover*',(0,1,.3)),('trunk*top_bar*',(0,1,.3)),('trunk*Loudspeaker_cover*',(0,1,.3)),('trunk*Cover_plate*',(0,1,.3)),('trunk*pull_edge*',(0,1,.3)),('cabin-details__Radio_mounting*',(1,1,1))]
    ms=[(f,c) for n,c in N for f in glob.glob(f'nb3/{n}*.stl')]; print(len(ms))
    ovt.draw('ref/bat/L015.jpg',cam,ms,'ovl/o15.png',scale=1.1,lw=1.2)
