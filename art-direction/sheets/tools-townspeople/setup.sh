#!/bin/sh
# Puts the townspeople kit where its scripts expect it. Run from this folder.
set -e
mkdir -p scratch/w/folk scratch/w/s3 scratch/w/sk scratch/w/out/sheets
cp *.py scratch/w/folk/; cp base/* scratch/w/s3/; cp fonts/* scratch/w/sk/
cd scratch/w/s3 && gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC -o libsdf.so sdf.c -lm
pip install -q numpy scipy pillow
echo "ready: cd scratch/w/folk && python3 sheetf.py cast1 gran,lars"
