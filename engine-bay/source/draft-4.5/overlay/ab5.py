"""ab5.py out cam photo box scale gain names mg drop : before 4.4 / photo / now / outline, any camera"""
import sys,subprocess;sys.path.insert(0,'work')
a=sys.argv
if a[1]=='-w':
    from vq import *
    import rcam,trimesh
    mode,out,cam,ph,box,s,g,new,mg,drop=a[2:12];box=tuple(map(int,box.split(',')));new=new.split(',');drop=tuple(x for x in drop.split(',') if x) or ('nothing_',)
    EX={'steering-pressure-pipe':'#c9cbbd','steering-pressure-bolt':'#c9a94a','block-front-boss':'#3a3b3d','tensioner-struts':'#9a9da1','oil-filter-element':'#c9a24a'}
    rcam.D='project/w/d3_44/light/' if mode=='old' else 'project/w/d3/light/';T=rcam.table(parts='work/ex44/parts.csv') if mode=='old' else rcam.table();o=[];have=set()
    for m,c,n in T:
        have.add(n)
        if n.startswith(drop):continue
        if mode!='old' and n in new:m=pv.wrap(trimesh.load('work/n45/fine/'+n+'.stl'))
        o.append((m,c,n))
    if mode!='old':
        for n in new:
            if n and n not in have:o.append((pv.wrap(trimesh.load('work/n45/fine/'+n+'.stl')),EX.get(n,'#b4b7bb'),n))
    L=list(panels(cam,ph,box,float(s),float(g),M=meshes(o),mg=float(mg))[:3])
    for i in((2,) if mode=='old' else(0,1,2)):L[i].save(f'{out}.{mode}{i}.png')
else:
    from PIL import Image,ImageDraw,ImageFont
    out=a[1];r=a[2:]+['','1.1',''][len(a[2:])-5:] if len(a[2:])<8 else a[2:]
    P=[subprocess.Popen(['python3',a[0],'-w',m,out]+r) for m in('old','now')];assert not any(p.wait() for p in P)
    L=[Image.open(out+x) for x in('.old2.png','.now0.png','.now2.png','.now1.png')];w,h=L[0].size;im=Image.new('RGB',(2*w+8,2*h+68),'white');d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',26)
    for i,(p,t) in enumerate(zip(L,('4.4, before','photo of another car','4.5, now','4.5 outline on the photo'))):x,y=(i%2)*(w+8),(i//2)*(h+38);im.paste(p,(x,y+30));d.text((x+6,y+1),t,fill='black',font=f)
    im.save(out+'.png');print(im.size)
