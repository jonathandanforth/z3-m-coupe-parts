"""4.6.6: registry entries of the corrected engine mounts. apply(o) changes the dict of 4.6.5 into 4.6.6 (865 parts)."""
import json
CH={
'engine-mount-arm-left':'moved one bay further back, onto the four pads that carry it (102.5 by 44.5 mm apart). In 4.6.5 it sat on a pad of the oil filter housing and was drawn 12 percent too small. Its seat now leans by 17 degrees',
'engine-mount-arm-right':'moved 10 cm further back and drawn 10 percent bigger: bolts 86 by 61 mm apart, seat 30 mm further out. Two of its four bolt holes are measured on a photo of a bare block',
'engine-mount-arm-bolts':'in the new bolt places, all eight in tapped holes',
'engine-mount':'redrawn from two shop photos of this part (104 mm wide at the rim, 72 mm high, lower bolt 8 mm off center, locating pin) and placed on the hole in the crossmember: X 323, Y 100 instead of X 263, Y 9. It leans inward by 17 degrees',
'engine-mount-nuts':'at the new place, leaning with the mount','engine-mount-heat-shield':'moved with the right mount, 16 percent bigger',
'engine-block':'the holes and pads for the arms moved to their real places; the wrong holes of 4.6.5 are gone'}
DROP=[]
def apply(o):
    def up(n,**k):o[n].update(k);o[n]['draft']='4.6.6'
    up('engine-mount-arm-left',source='three product photos of this part number (reference only, not shared), one matched camera each; place from a photo of a bare block and from four shop photos of the bare crossmember',note='Lies on the three photos within 2 to 5 mm. Bolts 102.5 by 44.5 mm apart. Pads, arm, mount and the hole in the crossmember agree within about 4 mm, each measured on its own photos. Wall thickness 6 mm is estimated.')
    up('engine-mount-arm-right',source="two photos of a used right arm of the older number 1136540 (reference only, not shared), one matched camera each; place from a photo of a bare block and from four shop photos of the bare crossmember; top side after BMW's parts drawing of 11811138249",note='Outline, flange, cup and tab lie on the two photos within 2 to 4 mm. Bolts 86 by 61 mm apart; the two upper ones are measured on the block, the two lower ones were covered in that photo. Scoop, lip and pockets on top follow the drawing. How far the pads stand out from the block is estimated.')
    up('engine-mount-arm-bolts',note='Eight pieces in one file. Head and washer are the usual sizes.')
    up('engine-mount',level='detailed',source='two shop photos of this part (reference only, not shared), sized from its M10 threads and the two holes in the crossmember; place from four shop photos of the bare crossmember',note='Same part on both sides. Lower bolt at X 323, Y 100, height 239 above the ground, locating pin at X 309, Y 70, height 237. Leans inward by 17 degrees. Place good to about 4 mm. Made 1 mm smaller at the rim and moved 3 mm inward, so it clears the frame rail.')
    up('engine-mount-nuts',note='Upper and lower nut of one mount in one file.')
    up('engine-mount-heat-shield',note='Clamped between the right arm and its mount. Slot, notch and bend as drawn; sizes estimated.')
    b=o['engine-block'];b['note']=b['note'].replace(' Tapped holes for the engine mount arms since 4.6.5; pads on the right side are estimated.','').rstrip()+' Tapped holes for the engine mount arms: four on the left and two on the right measured on photos of a bare block, the two lower ones on the right estimated.';b['draft']=b['draft'].split(', refitted')[0]+', refitted in 4.6.6'
    return o
if __name__=='__main__':
    o=apply(json.load(open('work/R465.json')));json.dump(o,open('work/R466.json','w'));print(len(o),len(CH),[n for n in CH if n not in o],sum(q['level']=='detailed' for q in o.values()),sum(q['level']!='detailed' for q in o.values()));print(o['engine-block']['note'])
