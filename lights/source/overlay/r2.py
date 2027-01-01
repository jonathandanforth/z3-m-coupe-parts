from rect import *
X=np.arange(265,740,.5); Z=np.arange(498,625,.5)
for k,(a,b) in enumerate(((0,0),(-12,38),(0,20))):
    Y=lambda x,z:S.y(x,z)+a+(b-a)*np.clip((x-274)/434,0,1.1)**(1 if k<2 else 1.5)
    board([('z49a+z49b',-1),('z50b+z50a',1),('z17a',-1),('z23',-1),('z63',-1)],Y,X,Z,f'out/q{k}.jpg')
b=Image.new('RGB',(950*2,254*5+20))
for i in (0,1): b.paste(Image.open(f'out/q{i}.jpg'),(i*950,0))
b.save('out/q.jpg',quality=90)
