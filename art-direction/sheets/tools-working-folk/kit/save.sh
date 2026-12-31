#!/bin/sh
# copies finished sheets (folder names given) and the kit to the project files
D=art-direction/sheets
for n in "$@"; do t=$D/$(echo $n|tr _ -); mkdir -p $t/frames; rm -f $t/frames/*.png; cp -r scratch/w/out/sheets/$n/. $t/; done
cp scratch/w/folk/*.py scratch/w/folk/save.sh $D/tools-townspeople/
