import re,json,shutil,os,sys
C={};L=[]
for f in('p3_zt.py','p3_zu.py','p3_zv.py'):
    p='project/w/cad3/'+f
    if not os.path.exists(p):continue
    for m in re.finditer(r"@part\((f?)'([^']+)',.*?(?:A\d),('#\w+'|\w+),.*",open(p).read()):
        ns=[m[2]] if not m[1] else [m[2].replace('{i+1}',str(i)) for i in(1,2,3)]
        for n in ns:
            C[n]=m[3].strip("'") if m[3][0]=="'" else '#b9bcc0'
            if "side='left'" in m[0]:L.append(n)
C['front-panel']='#e8c11c'
for n in C:
    q='project/w/cad3/out/'+n+'.stl'
    if os.path.exists(q):shutil.copy(q,'work/new/')
json.dump(C,open('work/new/colors.json','w'));json.dump(L,open('work/new/left.json','w'))
json.dump(['cam-adjuster-plug','cam-adjuster-plug-clip','hood-stop'],open('work/new/drop.json','w'));print(len(C))
