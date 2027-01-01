# Dash grain: the default grain for the car's soft black interior trim
The owner, 29 December 2026, about the scan of their own car: "make this the default texture. very smooth and subtle feel".

- **Measured in the scan** (19:07, scale 1.01): soft, irregular pebbles about 1.1 mm apart (1.0 on the knee panel, 1.1 to 1.2 on the padded dash cover), no direction, many creases fade out.
- **Depth 0.12 mm is an estimate**; the scan shows the pattern in its picture, not in its surface.
- `height.png` (16 bit, white is the surface, black 0.12 mm down) and `normal.png` (8 bit, +Y up). Both are seamless tiles of **40 x 40 mm**, 2048 px. Drawn from the measured size, not copied from the photo. Set the repeat from real size: one tile per 40 mm.
- Look: satin, roughness about 0.6, color near #232528. In bright light the pebble tops turn pale gray.
- **Grained in the scan**: padded dash covers, knee panel. **Smooth**: vents, light switch and its plate, thumb wheel. Check other parts in the scan before giving them the grain.
- This grain is shallower than one print layer.
- `make-grain.py` makes the tiles.
