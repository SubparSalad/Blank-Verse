#!/bin/bash
# copy finished foes and the code into the project folder
D=art-direction/sheets/
for k in "$@"; do mkdir -p $D$k; cp -r ~/wild/out/$k/. $D$k/; done
mkdir -p ${D}tools-wild-foes; cp ~/wild/*.py ~/wild/ship.sh ${D}tools-wild-foes/
