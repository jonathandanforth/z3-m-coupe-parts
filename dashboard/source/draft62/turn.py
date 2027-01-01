"""Draft 6.2: turn the dash square to the car, stack stays 3.5 deg toward the driver. Rigid moves per assembly, one smooth field for the shell."""
from field import *; import trimesh,os,glob,sys,re
from scipy.interpolate import RBFInterpolator
G=pickle.load(open('work/ov/groups.pkl','rb')); SRC='dashboard/stl/' if not os.path.isdir('project/dash/s0') else 'project/dash/s0/'
LF=pickle.load(open('work/ov/left.pkl','rb'))
def T(g,X):
    X=np.asarray(X,float)
    if g=='keep': return X.copy()
    if g=='stack': return rot(X)
    if g in('lvent','outl'): R,a,b=LF[g]; return (X-a)@R.T+b
    c,q,_,_=G[g]; R=Ro.from_euler('zyx',[-(TH+q[0]),q[4],q[5]]).as_matrix(); return (X-c)@R.T+rot(c[None])[0]+q[1:4]
if __name__=='__main__' or 1:
    q=G['cluster'][1]
RG={ 'stack':r'radio_frame|radio_support_pin|radio_blank_cover|clip_legs|clip_sockets|heater_control_.*|blower_switch|center_gauge_.*|switch_(row|symbols|bulbs|bulb_sockets|housings|plugs|rear_housings|springs|pocket_\d)|center_vent|center_vent_seal|panel_turn_lock.*|front_panel',
 'cluster':r'cluster_.*|instrument_cluster|instrument_tunnel|instrument_plate',
 'lvent':r'side_vent_left|switch_panel_left|light_switch.*',
 'rvent':r'side_vent_right','outl':r'window_outlet_left','outr':r'window_outlet_right',
 'glove':r'glove_box.*|dash_lower_end.*|dash_lower_closing|dash_lower_trim_right|dash_small_cover|relay_.*',
 'lid':r'airbag_box.*'}
KEEP=r'heater_(core.*|housing|pipes|flap.*)|evaporator.*|expansion.*|support_.*|steering_.*|condensation.*|clutch.*|ac_control.*|flap_motor.*|sensor_.*|pedal_area_trim|defrost_strip.*|heater_cable_footwell'
SPLIT=r'vent_tabs|vent_wheels|vent_marks|side_vent_seal'
def group(n):
    for g,r in RG.items():
        if re.fullmatch(r,n): return g
    if re.fullmatch(KEEP,n): return 'keep'
    if re.fullmatch(SPLIT,n): return 'split'
    return 'field'
def anchors():
    rng=np.random.default_rng(1); P=[];Q=[]; H=[]
    for g,l,k in(('stack','center_vent radio_frame clip_legs',70),('cluster','instrument_cluster instrument_tunnel',60),('lvent','side_vent_left switch_panel_left',45),('rvent','side_vent_right',45),('outl','window_outlet_left',25),('outr','window_outlet_right',25),('glove','glove_box glove_box_frame dash_lower_end',60),('lid','airbag_lid',50)):
        v=np.vstack([trimesh.load(SRC+n+'.stl').vertices for n in l.split()]); v=v[rng.choice(len(v),min(4000,len(v)),False)]
        # evenly spread
        s=[0]; d=np.linalg.norm(v-v[0],axis=1)
        for _ in range(k-1): j=int(d.argmax()); s.append(j); d=np.minimum(d,np.linalg.norm(v-v[j],axis=1))
        P.append(v[s]); Q.append(T(g,v[s]))
    f=np.vstack([trimesh.load(SRC+f'defrost_strip_{n}.stl').vertices for n in('left','center','right')]); s=[0]; d=np.linalg.norm(f-f[0],axis=1)
    for _ in range(59): j=int(d.argmax()); s.append(j); d=np.minimum(d,np.linalg.norm(f-f[j],axis=1))
    P.append(f[s]); Q.append(f[s]); return np.vstack(P),np.vstack(Q)
_F=[None]
def F(X):
    if _F[0] is None:
        P,Q=anchors(); _F[0]=RBFInterpolator(P/100,(Q-P),kernel='thin_plate_spline',smoothing=.02,degree=1); e=np.linalg.norm(_F[0](P/100)-(Q-P),axis=1); print('field anchors',len(P),'misfit mm mean %.1f max %.1f'%(e.mean(),e.max()),flush=True)
    X=np.asarray(X,float); o=np.empty_like(X)
    for i in range(0,len(X),20000): o[i:i+20000]=X[i:i+20000]+_F[0](X[i:i+20000]/100)
    return o
def side(c): return 'stack' if abs(c[0])<200 else 'lvent' if c[0]>0 else 'rvent'
def fn(n):
    g=group(n)
    return F if g=='field' else None if g=='split' else (lambda X:T(g,X))
if __name__=='__main__':
    os.makedirs('project/dash/s0',exist_ok=True); os.makedirs('n7',exist_ok=True); import shutil
    if not glob.glob('project/dash/s0/*.stl'): [shutil.copy(f,'project/dash/s0/') for f in glob.glob('dashboard/stl/*.stl')]
    SRC='project/dash/s0/'; cnt={}
    for f in sorted(glob.glob(SRC+'*.stl')):
        n=os.path.basename(f)[:-4]; m=trimesh.load(f); g=group(n); cnt.setdefault(g,[]).append(n); v=np.asarray(m.vertices)
        if g=='split':
            m.merge_vertices(digits_vertex=4); L=trimesh.graph.connected_component_labels(m.face_adjacency,node_count=len(m.faces)); v=np.array(m.vertices); w=v.copy()
            for i in range(L.max()+1): k=np.unique(m.faces[L==i]); w[k]=T(side(v[k].mean(0)),v[k])
        else: w=fn(n)(v)
        trimesh.Trimesh(w,m.faces,process=False).export(f'n7/{n}.stl')
    for g,l in cnt.items(): print(g,len(l),' '.join(l) if g in('field','split','keep') else '')
