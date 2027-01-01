import sys;sys.path.insert(0,'work');exec(open('work/pics4.py').read().split("if __name__")[0])
P='project/w/pic45/';os.makedirs(P,exist_ok=True);k=sys.argv[1]
def sel(f):
    o=[]
    for n,r in R.items():
        if (r['group'] and not r['group'].endswith('stock')) or f(n):continue
        m=trimesh.load(D+n+'.stl');o.append((pv.wrap(m),r['color']))
        if r['side']=='left':q=m.copy();q.apply_transform(np.diag([-1,1,1,1]));q.invert();o.append((pv.wrap(q),r['color']))
    return o
cw=lambda n:(n.startswith(('cowl-clip-','cowl-intake','cowl-grille','cowl-pattern')) and 'grommets' not in n) or n in('cowl-cover','wiper-hole-cap')
bl=lambda n:cw(n) or n=='blower-cover' or n.startswith('blower-strap')
im=lambda e,f,v,s,m,n:Image.fromarray(shot(e,f,v,s,models=m,scan=False)).save(P+n+'.jpg',quality=90)
if k=='side':
    m=ms(None,0)
    for q,(e,f,v) in V.items():
        a=Image.fromarray(shot(e,f,v,(1300,1000)));b=Image.fromarray(shot(e,f,v,(1300,1000),models=m,scan=False));c=Image.new('RGB',(2620,1000),'white');c.paste(lab(a,'Your scan'),(0,0));c.paste(lab(b,'Model'),(1320,0));c.save(P+q+'.jpg',quality=90)
if k=='air':
    for air,cv in(('stock',1),('growl',1),('stock',0)):im((520,-1250,1650),(20,40,600),42,(2200,1500),ms(air,cv),'engine-covers-off' if not cv else f'engine-bay-{air}-airbox')
    im((760,-820,1330),(330,-60,640),34,(2200,1500),ms('stock',1),'stock-airbox-close')
if k=='cowl':
    im((0,-260,1640),(0,520,760),42,(2200,1300),sel(lambda n:0),'cowl-cover-on')
    im((0,-260,1640),(0,520,760),42,(2200,1300),sel(bl),'cowl-cover-off-wipers-and-blower')
    B=sel(lambda n:bl(n) or not n.startswith('blower'));im((-40,330,1010),(-5,655,752),36,(2200,1500),B,'blower-open')
if k in('cowl','two'):
    im((330,180,1230),(330,600,740),44,(2200,1300),sel(lambda n:not n.startswith('wiper-') or n=='wiper-hole-cap'),'wiper-motor-and-linkage')
    im((-760,120,980),(-250,-300,580),32,(2000,1500),sel(lambda n:not n.startswith(('expansion-tank','radiator','fan-shroud','upper-radiator'))),'coolant-tank')
if k=='in':
    A={n for n,r in R.items() if r['area']=='Engine, inside'}|{'crank-hub','head-gasket'}-{'cylinder-head-studs','intake-port-seals','intake-stud-sleeves'}
    im((760,-900,900),(-10,120,470),38,(2200,1500),sel(lambda n:n not in A),'engine-inside')
    im((300,-1300,-250),(0,150,300),42,(2200,1500),ms('stock',1),'from-below-front')
if k=='front':
    im((0,-1500,1130),(0,-300,620),34,(2200,1500),ms('stock',1),'front-panel-and-fan')
    im((560,-560,1230),(60,-60,690),34,(2200,1500),ms('stock',1),'engine-front')
if k=='tank':
    im((330,-760,1190),(-420,-200,650),30,(2200,1500),ms('stock',1),'washer-tank')
    im((300,300,1250),(-370,100,680),36,(2200,1500),ms('stock',1),'right-side-hoses')
