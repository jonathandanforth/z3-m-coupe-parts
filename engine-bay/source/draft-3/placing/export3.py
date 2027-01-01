"""write the hand-over folder for draft 3: STL, STEP and light STL per part in car position, and parts.csv.  No 3MF."""
import sys,csv,os,re,json,shutil,numpy as np,trimesh
sys.path.insert(0,'/home/user/w/s2')
from reg_all import allparts
D3='/home/user/w/d3/';D=sys.argv[1].rstrip('/')+'/';s=open('/home/user/w/cad/export.py').read();ns={'np':np,'trimesh':trimesh};exec(s[s.index('CAT={'):s.index('rows=[]')],ns)
R=allparts();K=json.load(open(D3+'pieces.json'));rows=[]
for k in('stl','step','light-stl'):os.makedirs(D+k,exist_ok=True)
for n,p in R.items():
    for a,b,e in(('stl','stl','stl'),('step','step','step'),('light','light-stl','stl')):shutil.copy(D3+f'{a}/{n}.{e}',D+f'{b}/{n}.{e}')
    pr=''
    if p['printable'] and p['level']=='detailed':
        if p['group'].startswith('airbox'):pr='see the airbox project for print plates'
        else:q=ns['orient'](trimesh.load(D3+f'stl/{n}.stl'));e=np.sort(q.extents[:2]);pr='not made yet; '+('fits a 256 mm bed' if e[1]<=250 and q.extents[2]<=250 else 'too large for a 256 mm bed in one piece')
    if n in('engine-cover-caps',):pr='not made yet; several small pieces in one file, fits a 256 mm bed when split'
    c=ns['CAT'].get(n,('',''))
    rows.append(dict(name=n,title=p['title'],area='Engine bay: '+p['area'],side='left with mirrored right' if p['side']=='left' else 'one',color=p['color'],material=p['material'],detail='detailed' if p['level']=='detailed' else 'approximate',source=p['source'],option_group=p['group'].split(':')[0],option=p['group'].split(': ')[-1],replaces=c[0],bmw_number_likely=c[1],print_file=pr,note=p['note'],pieces=K.get(n,1),draft=p['draft']))
with open(D+'parts.csv','w',newline='') as f:w=csv.DictWriter(f,rows[0].keys());w.writeheader();w.writerows(rows)
print(len(rows),sum(r['detail']=='detailed' for r in rows),'too large:',[r['name'] for r in rows if 'too large' in r['print_file']],'fits',sum('fits' in r['print_file'] for r in rows),'names',[r['name'] for r in rows if False])
