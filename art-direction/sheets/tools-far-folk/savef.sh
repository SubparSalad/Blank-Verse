#!/bin/sh
# copies finished sheets (folder names given) and this kit to the project files
D=art-direction/sheets
for n in "$@"; do t=$D/$(echo $n|tr _ -); mkdir -p $t/frames; rm -f $t/frames/*.png; cp -r scratch/w/out/sheets/$n/. $t/; done
mkdir -p $D/tools-far-folk; cp scratch/w/far/*.py scratch/w/far/*.sh scratch/w/far/*.md $D/tools-far-folk/
