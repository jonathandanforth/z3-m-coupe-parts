import json,trimesh,subprocess,sys
S=sys.argv[1];old=json.load(open('work/w/pr/spec.json'))
bs=old['plates'][0]['objects'][0]['settings'];ts=old['plates'][0]['objects'][2]['settings']
def brace(side,v,pos): 
    nm={'plain':'plain','new-rear-wall':'new rear wall','new-front-wall':'new front wall','new-front-and-rear-walls':'new front and rear walls'}[v]
    n=f'Window switch brace 0.9.3, {side} side, {nm}';return {"name":n,"position":pos,"parts":[{"stl":f"out/brace-{side}-{v}.stl","filament":1,"name":n}],"settings":bs}
def tool(i,pos): n=f'Setting tool 0.9.1, {i} of 2';return {"name":n,"position":pos,"parts":[{"stl":"out/setting-tool.stl","filament":1,"name":n}],"settings":ts}
def plate(name,objs,t):
    ms=[]
    for o in objs: m=trimesh.load(o['parts'][0]['stl']);m.apply_translation([*o['position'],0]);ms.append(m)
    trimesh.util.concatenate(ms).export(t+'.stl');subprocess.run(['python3',S+'/render_views.py',t+'.png',t+'.stl','--views','top','--square','--size','512'],check=True,stdout=subprocess.DEVNULL)
    return {"name":name,"thumbnail":t+'.png',"objects":objs}
com={k:old[k] for k in old if k not in('plates','title','description')}
def gauge(pos): n='Switch test piece 0.9.1';return {"name":n,"position":pos,"parts":[{"stl":"out/switch-test-piece.stl","filament":1,"name":n}],"settings":ts}
a=dict(com,title='Window switch brace 0.9.3 ASA, passenger set',description='Plate 1 is a quick fit test, the same parts as in 0.9.1: print it first. Plate 2 is the passenger brace with a new rear wall and the second setting tool. Computer checked only, not printed yet.',plates=[plate('1 Fit test, print first: setting tool and switch test piece',[tool(1,[104,128]),gauge([150,128])],'pa0'),plate('2 Passenger brace with new rear wall, second setting tool',[brace('passenger','new-rear-wall',[156,128]),tool(2,[92,128])],'pa1')])
P=[plate('Fit test and setting tools, print first for every car',[tool(1,[88,128]),tool(2,[124,128]),gauge([168,128])],'pb0')]
for i,(v,n) in enumerate((('plain','Plain braces, both factory walls whole'),('new-rear-wall','Braces with new rear wall'),('new-front-wall','Braces with new front wall'),('new-front-and-rear-walls','Braces with new front and rear walls'))): P.append(plate(n,[brace('driver',v,[82,128]),brace('passenger',v,[174,128])],f'pb{i+1}'))
b=dict(com,title='Window switch brace 0.9.3 ASA, all versions',description='Every version for both sides. Pick the brace for each hole, and print the first plate for every car. Computer checked only, not printed yet.',plates=P)
json.dump(a,open('a.json','w'),indent=1);json.dump(b,open('b.json','w'),indent=1)
