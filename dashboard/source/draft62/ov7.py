"""Overlays of draft 6.2 with the corrected cameras. ov7.py views..."""
from field import *; from ovl import *; import sys
C0,_,C,_=pts(); 
F=dict(ff='ffqfbq',sj='sjans1',qx='qxcb13',dv='4k7bmy',ri='riycz7',bd='bd',bl='j62',ta='ta1w5f')
for k in C: C[k]=C[k].copy(); C[k][3:6]+=OFF
def turncam(p):  # camera anchored on the stack: turns with it
    p=p.copy(); R=mat(p); Z=Ro.from_euler('z',-TH).as_matrix(); p[3:6]=rot(p[3:6][None])[0]; p[:3]=Ro.from_matrix(R@Z.T).as_rotvec(); return p
import ov6,re
for k in('hc','bt','cs'): C[k]=turncam(ov6.C[k]); F[k]=ov6.F[k]
_l=pickle.load(open('work/ov/left.pkl','rb'))['lvent']; _p=C0['ta'].copy(); _p[3:6]+=OFF; C['ta']=np.r_[Ro.from_matrix(mat(_p)@np.array(_l[0]).T).as_rotvec(),(_p[3:6]-_l[1])@np.array(_l[0]).T+_l[2],_p[6:]]
if os.path.exists('work/ov/sw_new.pkl'): C['sw']=pickle.load(open('work/ov/sw_new.pkl','rb')); F['sw']='sw'
PV='interior/stl/'
STK=r'gauge.*|heater_(dials|knobs|markings.*)|radio.*|console_body|climate_lever'
def parts(skip=(),d='n7/'):
    skip=set(skip)|{'radio_blank_cover','cluster_lens','gauge_lenses','heater_control_microswitch'}; P=[]; done=set()
    for f in sorted(glob.glob(d+'*.stl')):
        n=os.path.basename(f)[:-4]; done|={n,'dash_'+n}
        if n in skip: continue
        m=trimesh.load(f); c=(ov6.COL.get('dash_'+n) or ov6.COL.get(n) or '2b2c2e').lstrip('#'); P.append((m.vertices,m.faces,c if len(c)==6 else '2b2c2e'))
    for D_,off in((PV,0),(I,1)):
        for f in glob.glob(D_+'*.stl'):
            n=os.path.basename(f)[:-4]
            if n in done or n in skip or any(k in n for k in('mat','belt','door_','seat','carpet','headl','trim_rear','roof','sun','mirror')): continue
            m=trimesh.load(f); b=m.bounds
            if b[0][1]>1700 or b[1][1]<900 or b[1][2]<430: continue
            done.add(n); w=any(k in n for k in('steering','column','turn_signal','wiper_st','cruise','ignition','stalk')); v=m.vertices+((ov6.WH if w else OFF) if off else 0)
            if 0 and re.fullmatch(STK,n): v=rot(v)
            P.append((v,m.faces,ov6.ICOL.get(n,'333333')))
    return P
if __name__=='__main__':
    HP={'gauge_panel','console_body','radio','gauge_rings','radio_frame','radio_support_pin'}
    for k in sys.argv[1:] or F: overlay(cv2.imread(f'work/ov/{F[k]}.png'),C[k],parts(HP) if k=='hc' else parts(),f'work/ov/T_{k}.png')
