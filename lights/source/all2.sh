cd work/w; export OMP_NUM_THREADS=1; P=/opt/cad/bin/python
$P h2_bulbs.py > l_b.log 2>&1 & $P h2_front.py cover shield_low > l_1.log 2>&1 & $P h2_front.py beam_low beam_high turn_lens turn_reflector reflector > l_2.log 2>&1 & $P h2_house.py housing > l_3.log 2>&1 & wait
$P h2_house.py housing_rear label cover_seal mount_screws > l_4.log 2>&1 & $P h2_house.py seals rings adjusters > l_5.log 2>&1 & $P h2_house.py level clips vents > l_6.log 2>&1 & SIDE=R $P h2_front.py beam_low > l_7.log 2>&1 & wait
grep -h "Error" l_b.log l_[1-7].log; grep -h '"tight": false' l_b.log l_[1-7].log | cut -c1-90
$P trim2.py; LR=1 $P trim2.py
$P unpinch.py
