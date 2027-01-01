import sys;sys.path.insert(0,'work')
from p6case import *
D=lambda x,y:((230+x/1.6-250)*2/k,(470+y/1.6-480)*2/k)
for n,a in(('socket top l',(135,205)),('socket top r',(215,222)),('left mid',(145,280)),('left low',(165,325)),('bottom',(205,345)),('bottom r',(250,352)),('joint',(262,330))):
    print(n,'h211',on(D(*a),'h',211.).round(0).tolist(),'h190',on(D(*a),'h',190.).round(0).tolist(),'h170',on(D(*a),'h',170.).round(0).tolist(),'u208',on(D(*a),'u',208.).round(0).tolist(),'u240',on(D(*a),'u',240.).round(0).tolist())
for n,a in(('stud l',(318,440)),('stud r',(452,460)),('boss l bottom',(312,400)),('boss r bottom',(450,425)),('between',(370,410)),('right',(530,385))):
    print(n,[on(D(*a),'u',u).round(0).tolist()[1:] for u in(225,235,240,245,250,255)])
