#!/bin/bash
# run a list of "script args|shipkey" jobs one after another
for j in "$@"; do c="${j%%|*}"; k="${j##*|}"; python3 $c >> scratch/q.log 2>&1 && python3 -c "import sheet; sheet.ship('$k')" >> scratch/q.log 2>&1 || echo "FAILED $c" >> scratch/q.log; done
