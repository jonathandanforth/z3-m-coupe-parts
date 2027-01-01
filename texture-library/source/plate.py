"""Plate 2 print file: 8 handles, 8 low shapes and the flat leather tile 22, printed together layer by layer. usage: plate.py lid.3mf stl_dir out.3mf thumb.png"""
import sys, glob; sys.path.insert(0,'../texture-tiles/source'); import make_print as mp
VER = '0.3'; POS = {}; FILES = {}
for k in range(8):
    n = 14+k; x = 128+(k%4-1.5)*56
    POS[k+1] = (x, 66+41*(k//4)); FILES[k+1] = f's{n}_*_lid'
    POS[k+9] = (x-2, 166+41*(k//4)); FILES[k+9] = f's{n}_*_handle'
POS[22] = (128, 25); FILES[22] = 't22_leather_up'
handle = dict(wall_loops=3, sparse_infill_density='15%', brim_type='outer_only', brim_width=5, seam_position='back')
low = dict(wall_loops=3, sparse_infill_density='15%', brim_type='no_brim', seam_position='back')
OPT = {k: (dict(wall_loops=2, sparse_infill_density='40%', brim_type='no_brim') if k == 22 else low if k < 9 else handle) for k in POS}
if __name__ == '__main__':
    mp.build(sys.argv[1], [(k, glob.glob(f'{sys.argv[2]}/{FILES[k]}.stl')[0], POS[k], OPT[k], False) for k in POS], sys.argv[3], sys.argv[4], f'Texture shapes {VER}')
