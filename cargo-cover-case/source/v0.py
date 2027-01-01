from cam import *
S=[('m/Padded_side_trim*right*','#c9a070',1),('m/B_pillar_trim_right*','#5a9a90',1),('m/B_pillar_trim_belt*right*','#3a6a60',1),('m/Rear_side_glass_right*','#bcd3ea',.3),('m/Partition*right*','#8a8a90',1),('m/Amplifier_and*','#a0a0b0',1),('m/Cover_plate*','#404048',1),('m/Cargo_side_wall_right*','#705048',1),('m/Cargo_floor*','#604038',1),('m/Rear_storage*','#7777aa',1),('m/Shelf_behind*','#994444',1)]
I=[(m,c,o) for q,c,o in S for m in load(q)]
T='trim-parts/car/trim_luggage_'
I+=[(pv.read(T+n+'.stl'),c,1) for n,c in(('cover_cassette','#d8dc90'),('cover_lip','#e8e8b0'),('cover_spacers','#ff0000'),('cover_nuts','#ff00ff'),('net_bar','#222222'))]
R='interior/stl/'
for n,c in(('seat_backrest','#e0d9a0'),('seat_belt_webbing','#111111')):
  m=pv.read(R+n+'.stl');m.points[:,0]*=-1;I.append((m,c,1))
if __name__=='__main__':
  import sys
  a=eval(sys.argv[1]);p=pack(np.array(a[0],float),look(np.array(a[0],float),a[1],a[3] if len(a)>3 else 0),a[2]);print(proj(p,[[-535,2168,861],[-535,2279,824],[-391,2387,764]]))
  im=draw(p,I,1);ph=Image.open(PH).convert('RGB');w=Image.new('RGB',(1440,960));w.paste(ph,(0,0));w.paste(im,(720,0));w.save('v0.png')
