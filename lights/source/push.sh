set -x
L=lights
mkdir -p $L/superseded-draft-2
mv $L/car $L/superseded-draft-2/car && mv $L/parts.csv $L/superseded-draft-2/ && mv $L/pictures $L/superseded-draft-2/pictures && cp $L/README.md $L/superseded-draft-2/README.md
mkdir -p $L/car $L/pictures $L/overlays-private
cp work/w/hand/parts.csv $L/
cp -r work/w/hand/car/. $L/car/
echo COPIED
