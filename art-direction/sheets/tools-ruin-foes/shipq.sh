#!/bin/bash
# ./shipq.sh "arch.py" "halves.py low" ... : full sheet, clip, notes, then copy to the project folder
for j in "$@"; do python3 $j ship >> scratch/ship.log 2>&1 || echo "FAILED $j" >> scratch/ship.log; done; echo ALLDONE >> scratch/ship.log
