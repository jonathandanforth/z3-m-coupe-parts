"""4.6.4: registry entries of the inner fenders, the front panel and what touches them. apply(o) changes the dict of 4.6.3 (863 parts) into 4.6.4 (865)."""
import copy,json
F2='two photos of other cars of this type with the front fender off, one matched camera each (reference only, not shared); tower and place in the car from nine photos of a like 1999 car with its hood open and the scan of this car'
ALL=json.load(open('work/fit464.json'));DROP=[]
LIFT='lifted onto the redrawn sheet, it used to lie up to 4 mm inside the metal'
SEAT='seated on the redrawn sheet; its stem goes through a round hole'
PIN='its pin sits in a round hole of the redrawn sheet'
CH={'front-apron':'redrawn in one piece on an even net: clean round holes, spot welds, flat seat for the front panel, front wall behind the headlight','front-apron-right':'redrawn in one piece on an even net: clean round holes, spot welds, flat seat for the front panel, front wall behind the headlight',
'front-panel':'redrawn on an even net: same shape, flat seats under the four outer bolts, round holes, ragged cuts gone',
'panel-bolt':'redrawn: flange bolt with a 20 mm washer, flat on its seat (was tilted about 45 degrees with a cut washer)','panel-bolt-front':'redrawn: flange bolt with a 20 mm washer, flat on its seat (was tilted about 45 degrees with a cut washer)',
'panel-bolts-right':'new: the right pair was missing','panel-clip-nuts':'new: four clip nuts in the inner fenders, one under each outer bolt',
'harness-clip':'redrawn as a strap over the loom with a bolted foot; it used to sit 2 cm under its loom, half inside the sheet',
'paint-plate':'follows the tower; part of it used to lie under the metal','paint-plate-text':'follows the sticker','camber-plate':'0.5 cm3 trimmed at the top so that it clears the tower',
'ground-wire':'both ends follow their moved ends','ground-cable-rear-right':'follows its stud','hood-latch-cover':'room for the head of a plug',
'rear-inner-fender':'trimmed flush at the seam with the redrawn inner fender','rear-inner-fender-right':'trimmed flush at the seam with the redrawn inner fender'}
for n in('fender-harness','fender-cable','fender-branch','hood-cable-clamp-1','cable-holder-12','cable-holder-14','cable-holder-27','cable-holder-01'):CH[n]=LIFT
for n in('fender-knob','fender-knob-right','apron-nut','ground-stud-rear-right','body-plug-right','panel-plug-1','panel-plug-2','panel-plug-3','front-panel-bolt'):CH[n]=SEAT
for n in('cable-holder-05','cable-holder-11','cable-holder-13','cable-holder-15','cable-holder-16','cable-holder-20','cable-holder-21','cable-holder-22','ground-stud','hood-cable-clamp-2'):CH[n]=PIN
for n in('strut-nut-1','strut-nut-2','strut-nut-3','ground-terminal','latch-pad','air-cleaner-bracket-front','warning-label','warning-label-print-left','warning-label-print-right'):CH[n]='moved out until it rests on the redrawn sheet'
for n in('panel-clip-1','panel-clip-2'):CH[n]='back on the edge of the front panel, its barrel in a tight slot'
for n in ALL:CH.setdefault(n,'trimmed flush with the redrawn sheet')
def apply(o):
    def up(n,**k):o[n].update(k);o[n]['draft']='4.6.4'
    def new(n,like,after,**k):
        q=copy.deepcopy(o[like]);q.update(name=n,bmw='',group='');q.update(k);q['draft']='4.6.4';its=list(o.items());i=[a for a,_ in its].index(after)+1;its.insert(i,(n,q));o.clear();o.update(its)
    nt='One sheet on an even net. Measured on two photos with the fender off: outer edge and fold along the wheel arch, seat of the front panel (falls forward 23.5 degrees), its bolt places, the wall behind the headlight with two beads, 21 spot welds. They lie on the photos within about 4 mm. Estimated: sheet thickness (drawn 3 mm), welds on the underside. %s'
    up('front-apron',source=F2,note=nt%'Not drawn: a round hole of 20 mm low in the front wall and the wall\'s end toward the middle; the low beam\'s cap stands there, one of the two is about 1 cm off.')
    up('front-apron-right',source=F2,note=nt%'The photos show the left side; the right one repeats its front half and keeps its own tower and holes.')
    up('front-panel',note='Openings, depressions, folded front rim and the step at the hood locks follow nine photos. Left and right halves differ, as on the car. Flat seats under the four outer bolts.')
    bs='photo of another car of this type with the front fender off (reference only, not shared) for hexagon and washer; places from two such photos'
    for n in('panel-bolt','panel-bolt-front'):up(n,level='detailed',source=bs,note='M6 flange bolt, washer 20 mm. Length estimated. The right pair is in panel-bolts-right.')
    new('panel-bolts-right','panel-bolt-front','panel-bolt-front',title='Bolts at the right outer end of the front panel (2)',side='right',source=bs,note='Two pieces in one file, the left pair mirrored.')
    new('panel-clip-nuts','panel-bolts-right','panel-bolts-right',title='Clip nuts under the outer bolts of the front panel (4)',color='#3a3c3f',material='spring steel',side='both',source='photo of another car of this type with the front fender off (reference only, not shared) for their place; made as such nuts are made',level='approximate',note='Four pieces in one file. Two photos show the slots they sit in; shape and size of the nut estimated.')
    up('harness-clip',title='Clamp of the left wiring loom',source='place from nine photos of a like 1999 car; size from the loom it holds',level='detailed',note='Strap over the loom, foot bolted to the inner fender. The foot is drawn as such clamps are made.',material='plastic, steel bolt')
    for n in CH:
        if n in o and o[n]['draft']!='4.6.4':o[n]['draft']=o[n]['draft'].split(', refitted')[0]+', refitted in 4.6.4'
    return o
if __name__=='__main__':
    o=apply(json.load(open('work/R463.json')));json.dump(o,open('work/R464.json','w'));print(len(o),len(CH),[n for n in CH if n not in o],sum(q['level']=='detailed' for q in o.values()))
