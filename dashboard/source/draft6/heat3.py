"""Draft 5.3: heater box reaching forward under the blower in the cowl well, evaporator core under the fans. Replaces heater_housing of gaps.py and drops its four blower parts."""
import sys
s=open('gaps.py').read(); i=s.index("b_,st=blower()"); src=s[:i]
def rep(a,b,n=1):
    global src
    assert src.count(a)>=1,a; src=src.replace(a,b)
rep("prof=rd(Polygon([(YF+4,ZT-2),(YF+4,560),","prof=rd(Polygon([(YE,ZT-2),(YE,ZT-46),(YF+4,ZT-92),(YF+4,560),")
rep("tub=SX(prof,-130,140)[0]","tub=SX(prof,XL,140)[0]"); rep("bay=SX(evo,-330,-126)","bay=SX(evo,-330,XL+4)")
rep("SX(inn,-127.4,137.4)+SX(evo.buffer(-2.6),-327.4,-120)","SX(inn,XL+2.6,137.4)+SX(evo.buffer(-2.6),-327.4,XL+10)")
rep(",-136,-130)\n",",XL-6,XL)\n")
a=src.index("+[cyl((-134,*BO)"); b=src.index(")\n",a); src=src[:a]+src[b:]   # no cradle for the old blower place
a=src.index("    tro=rev("); b=src.index("\n",a)
src=src[:a]+"""    # throat under the fans: collar the blower housing sits on, open to the evaporator, ledges for the core
    s=fuse(s,SZ(rr(XL+.4,YE,112,741,7).difference(rr(XL+3,YE+2.8,109.2,738.2,5)),ZT-30,ZT+1.6)); s=cut(s,SZ(rr(XL+3.2,YE+3,109,738,5),ZT-29,ZT+9)); s=max(main(s),key=vol)
    led=[box(XL+1,YF+5,601,139,YF+13,603.4),box(XL+1,734,601,139,742,603.4)]+[box(x,YF+5,596,x+2.4,742,601.4) for x in(-90,-20,50,110)]; s=fuse(s,led)"""+src[b:]
src=src.replace("YF,YR,ZB,ZT=611.,880.,476.,688.","YF,YR,ZB,ZT=611.,880.,476.,688.; YE=589.; XL=-163.")
rep("MY0,MY1=744.,806.","MY0,MY1=750.,806.")
exec(src)
def core():   # flat tubes and fins between two end plates, as seen under the fans
    y0,y1,z0,z1=618.,740.,603.8,641.; x0,x1=XL+5,135.; n=int((x1-x0-8)/4.2); xs=np.linspace(x0+5,x1-5.6,n)
    P=[box(x,y0,z0,x+.6,y1,z1) for x in xs]+[box(x0,y0-1,z0,x0+2.4,y1+1,z1+1),box(x1-2.4,y0-1,z0,x1,y1+1,z1+1)]
    T=[cyl((x0+.4,y,z),(1,0,0),4.6,x1-x0-.8) for y in np.linspace(y0+11,y1-11,5) for z in(z0+9.5,z1-9.5)]
    return max(main(fuse(T[0],P+T[1:])),key=vol)
if __name__=='__main__':
    os.makedirs('g3',exist_ok=True); HP,AP=heater_pipes(),ac_pipes(); h=max(main(cut(heater(),HP+AP)),key=vol); put('heater_housing','Heater and air conditioning housing',h,'202124','manual'); put('evaporator_core','Evaporator core',core(),'b4b8bb','estimate')
    import trimesh
    for n,q in G.items():
        for i,x in enumerate(q['solids']):
            BRepTools.Write_s(x,f'g3/{n}.{i}.brep'); w=StlAPI_Writer(); w.ASCIIMode=False; w.Write(x,f'g3/{n}.{i}.stl'); m=trimesh.load(f'g3/{n}.{i}.stl'); m.merge_vertices(digits_vertex=4); m.update_faces(m.nondegenerate_faces()); m.export(f'g3/{n}.{i}.stl'); print(n,m.is_watertight,m.bounds.round(0).tolist(),round(m.volume/1e3))
    json.dump({n:{k:v for k,v in q.items() if k!='solids'}|{'n':len(q['solids'])} for n,q in G.items()},open('g3/parts.json','w'))
