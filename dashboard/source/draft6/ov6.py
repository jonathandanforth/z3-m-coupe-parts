"""Overlays of the corrected parts: ov6.py views...  (body frame: photo cameras + OFF)"""
from ovl import *
import pickle,sys,os
OFF=np.array([0,26.,-4.]); C,X,R=pickle.load(open('work/ov/ba_final.pkl','rb')); F=dict(ff='ffqfbq',sj='sjans1',qx='qxcb13',dv='4k7bmy',ri='riycz7',bd='bd',bl='j62',ta='ta1w5f')
for k in C: C[k]=C[k].copy(); C[k][3:6]+=OFF
WH=np.array([12,-16,-30.])
def carcam(q,PL0,X0,N0,dz=0):   # camera solved in a local frame -> body frame
    X0=np.array(X0,float); N0=np.array(N0,float); N0/=np.linalg.norm(N0); Y0=np.cross(N0,X0); B=np.array([X0,Y0,N0]); M=Ro.from_rotvec(q[:3]).as_matrix()@B
    return np.r_[Ro.from_matrix(M).as_rotvec(),np.array(PL0)+OFF+(q[3:6]+[0,0,dz])@B,q[6],768,1024,0.]
def extra():
    q=pickle.load(open('work/ov/hc_cam.pkl','rb')); C['hc']=carcam(q,(0,1129.5,633.3),(-1,0,0),(0,.948,.318),-9.6+2.6); F['hc']='hc'
    q=pickle.load(open('work/ov/bt_cam.pkl','rb')); C['bt']=np.r_[q[:3],q[3:6]+OFF,q[6],768,1024,0.]; F['bt']='bt'
    d=json.load(open('interior/source/overlay/cam-stripped-console.json')); C['cs']=np.r_[d['rotation_vector'],np.array(d['eye_mm'])+OFF,d['focal_px'],d['cx'],d['cy'],d['k1']]; F['cs']='cs'
extra()
if os.path.exists('work/ov/sw_cam.pkl'): C['sw']=pickle.load(open('work/ov/sw_cam.pkl','rb')); F['sw']='sw'
for g_ in glob.glob('*6/col.json'): pass
COL={r['name']:r.get('color') for r in csv.DictReader(open('dashboard/parts.csv'))} if 1 else {}
for g_ in glob.glob('*6/col.json'): COL.update(json.load(open(g_)))
def parts(skip=()):
    skip=set(skip)|{'radio_blank_cover','cluster_lens','gauge_backing','heater_control_microswitch'}
    P=[]
    done=set()
    for f in sorted(glob.glob('n6/*.stl')):   # rebuilt parts, body frame
        n=os.path.basename(f)[:-4]; done|={n,'dash_'+n}
        if n in skip: continue
        m=trimesh.load(f); c=(COL.get(n) or '2b2c2e').lstrip('#'); P.append((m.vertices,m.faces,c if len(c)==6 else '2b2c2e'))
    for f in sorted(glob.glob('w6/dash_*.stl')):
        n=os.path.basename(f)[5:-4]; n={'body':'dash_body'}.get(n,n)
        if n in done or n in skip or 'duct' in n or 'pocket' in n: continue
        done.add(n); m=trimesh.load(f); c=(COL.get(n) or '2b2c2e').lstrip('#'); P.append((m.vertices,m.faces,c if len(c)==6 else '2b2c2e'))
    for f in glob.glob(I+'*.stl'):
        n=os.path.basename(f)[:-4]
        if n in done or n in skip or n in('switch_row','switch_symbols') or any(k in n for k in('mat','belt','door_','seat','carpet','headl','trim_rear','roof','sun','mirror')): continue
        m=trimesh.load(f); b=m.bounds
        if b[0][1]>1700 or b[1][1]<900 or b[1][2]<430: continue
        w=any(k in n for k in('steering','column','turn_signal','wiper_st','ignition','horn','airbag_dr')); P.append((m.vertices+(WH if w else OFF),m.faces,ICOL.get(n,'333333')))
    return P
ICOL={r[next(iter(r))]:(r.get('color') or r.get('colour') or '333333').lstrip('#') for r in csv.DictReader(open('interior/parts.csv'))}
if __name__=='__main__':
    HP={'gauge_panel','console_body','radio','gauge_rings','radio_frame','radio_support_pin','radio_blank_cover'}
    for k in sys.argv[1:] or F: overlay(cv2.imread(f'work/ov/{F[k]}.png'),C[k],parts(HP) if k=='hc' else parts(),f'work/ov/N_{k}.png')
