"""Before picture: draft 5.6 in the same cameras."""
import sys; A=sys.argv[1:]; sys.argv=['x']
from ov6 import *
def old():
    P=[];done=set(); CO={r['name'].replace('dash_','',1):r['color'].lstrip('#') for r in csv.DictReader(open('work/parts56.csv'))}
    for f in sorted(glob.glob('work/stl56/*.stl')):
        n=os.path.basename(f)[:-4]; done|={n,n.replace('dash_','',1),'dash_'+n}
        if n in('cluster_lens','gauge_backing','radio_blank_cover','heater_control_microswitch') or 'duct' in n: continue
        m=trimesh.load(f); P.append((m.vertices+OFF,m.faces,CO.get(n.replace('dash_','',1),'2b2c2e')))
    for f in glob.glob(I+'*.stl'):
        n=os.path.basename(f)[:-4]
        if n in done or any(k in n for k in('mat','belt','door_','seat','carpet','headl','trim_rear','roof','sun','mirror')): continue
        m=trimesh.load(f); b=m.bounds
        if b[0][1]>1700 or b[1][1]<900 or b[1][2]<430: continue
        P.append((m.vertices+OFF,m.faces,ICOL.get(n,'333333')))
    return P
P=old(); print(len(P))
HP={'gauge_panel','console_body','radio','gauge_rings'}
for k in A: overlay(cv2.imread(f'work/ov/{F[k]}.png'),C[k],P,f'work/ov/B_{k}.png')
