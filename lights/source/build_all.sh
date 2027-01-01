cd work/w; P=/opt/cad/bin/python
( $P head_in.py; ) & ( $P head_house.py headlight_housing ) & ( $P head_house.py headlight_cap_low headlight_cap_high headlight_cable headlight_plug headlight_adjuster_{a,b,c} headlight_clip_{1,2,3,4,5} headlight_turn_socket headlight_turn_socket_seal ) & ( $P tail_house.py ) & wait
