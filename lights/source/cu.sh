# close-up of the lower front edge: cu.sh out
/opt/bl/bin/python work/w/ren.py $1 "(560,-1050,560)" "(590,-475,500)" 260 900 400 ${2:-60} H "only=headlight_cover,headlight_cover_floor,headlight_cover_roof,headlight_housing,headlight_beam_lens_low,headlight_turn_lens,headlight_reflector,headlight_turn_reflector" 2>&1 | grep -iE "error"
