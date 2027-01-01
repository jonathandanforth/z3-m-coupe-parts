import numpy as np,json
A=[(-158,196,280),(-168.7,261,231),(-183,440,205),(-230,560,197),(-238,880,178),(-192,1000,167),(-64,1068,166),(25,1115,168),(56,1165,171),(56,1370,172),(56,1500,166),(56,1626,166)]
B=[(-221,256,350),(-229.4,326,309),(-245,400,267),(-292,485,205),(-300,608,182),(-319,901,179),(-280,1069,160),(-166,1137,161),(-85,1175,169),(-58,1215,172),(-58,1370,172),(-58,1500,166),(-58,1626,166)]
T=[(55,1660,168),(55,1847,169),(47,1910,170),(56,2050,156),(128,2132,134),(208,2206,126),(247,2300,126),(252,2400,132),(244,2480,152),(230,2550,186),(224,2618,216)]
def path(f,s,tip):
    t=T+[(240,2700,255),(tip-10,2920,250),(tip,3000,243),(tip,3200,243)]
    P=np.array(f+[(s*x,y,z) for x,y,z in t],float)
    d=np.r_[0,np.linalg.norm(np.diff(P,axis=0),axis=1).cumsum()]; 
    Q=np.stack([np.interp(np.linspace(0,d[-1],400),d,P[:,i]) for i in range(3)],1)
    k=np.hanning(15);k/=k.sum()
    E=np.pad(Q,((7,7),(0,0)),'edge'); Q=np.stack([np.convolve(E[:,i],k,'valid') for i in range(3)],1)
    Q[0]=P[0];Q[-1]=P[-1]
    ip=lambda i:np.interp(np.linspace(0,1,161),np.linspace(0,1,400),Q[:,i]).round(1).tolist()
    return [ip(0),ip(1),ip(2)],d[-1]
R=[path(f,s,t) for f,s in((A,1),(B,-1)) for t in(280,354)]; print([round(r[1]) for r in R])
J={n:{"axes":[[0,3],[0,1]],"values":[r[0][i] for r in R],"units":[None,None,"length (mm)"]} for i,n in enumerate(('px','py','pz'))}
json.dump(J,open('project/ub/exh.json','w'))
keep=[n+s for n in('wheel_front','wheel_rear','tyre_front','tyre_rear','tyre_lettering_front','tyre_lettering_rear') for s in('_l','_r')]+['gearbox','differential','fuel_tank']
import re; use=re.findall(r'use (\w+) =',open('project/b/project/main.asm.txt').read()); X=[u for u in use if re.match('exhaust|catalyst|resonator|muffler',u)]
rows=[("Front pipes",["exhaust_front_inner","exhaust_front_outer"],"orange","From the engine's two exhaust manifolds."),("Catalysts",["catalyst_left","catalyst_right"],"yellow","The two pipes cross to the middle of the car here."),("Resonators",["resonator_l","resonator_r"],"green","Small canisters that calm the note."),("Rear pipes",["exhaust_rear_pipe_l","exhaust_rear_pipe_r"],"blue","They pass under the rear axle, on either side of the differential."),("Mufflers",["muffler_l","muffler_r"],"purple","Each one feeds two tips. The inside is not modeled."),("Tips",["exhaust_tip_inner_l","exhaust_tip_outer_l","exhaust_tip_inner_r","exhaust_tip_outer_r"],"gray","68 mm across, placed from phone scans of the car.")]
D={"title":"Show exhaust","about":"The gas path from the engine to the tips","show":"model","format":"4.160",
"headline":"Gas at {v as speed} in the pipes","note":"Rough estimate at full throttle, for a 3.2 L engine and gas at 600 °C. From the axle back, positions come from phone scans of the car; further forward, from photos.",
"look":[-0.9,-0.55,-0.75],"hide":[u for u in use if u not in keep and u not in X],"faint":keep+X,
"let":{"bore":"60.3 mm","air":"3152 cm3 * rpm / (2 rev) * 0.9","gas":"air * (600 °C - absolute_zero) / (20 °C - absolute_zero)","v":"gas / 2 / (pi * bore^2 / 4)","low":"min("+', '.join(x+'.zmin' for x in X)+")"},
"rows":[{"name":"Engine speed","slider":"rpm","range":["1000 rpm","7000 rpm"],"start":"3000 rpm","step":"100 rpm","shownAs":"spin (rpm)"}]+
[{"name":n,"parts":p,"color":c,"value":"{parts.ysize as length} long","label":True,"note":t,"zoom":True} for n,p,c,t in rows]+[{"name":"Lowest point","value":"{low as length} up","note":"Height above the ground, with the car at the height it is modeled."}],
"flows":[{"path":[f"px({i}, t) + 20 mm * sqrt(v) * cos(2 * pi * u * 1 rad)".replace('sqrt(v)','sqrt(w)'),f"py({i}, t)",f"pz({i}, t) + 20 mm * sqrt(w) * sin(2 * pi * u * 1 rad)"],"speed":"SPEED","lines":7,"color":"#ff7a1a"} for i in range(4)]}
s=json.dumps(D,ensure_ascii=False).replace('sqrt(w)','sqrt(v)').replace('SPEED','flow')
D=json.loads(s); D['let']['flow']=D['let'].pop('v'); D['headline']="Gas at {flow as speed} in the pipes"
json.dump(D,open('project/b/project/show_exhaust.tab.txt','w'),ensure_ascii=False,indent=1)
