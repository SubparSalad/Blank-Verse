"""Writes sheet.png again from the finished grid, without redrawing anybody (after changing a title or a 'still rough' line): python3 relabel.py second1"""
import sys,json,importlib; sys.path[:0]=['scratch/w/folk','scratch/w/second']
from sheetf import *
for n,ch in importlib.import_module(sys.argv[1]).CAST.items():
    d='scratch/w/out/sheets/'+n; g=np.array(Image.open(d+'/grid.png')); j=json.load(open(d+'/grid.json')); R=[(r['name'],[g[r['row']*CH:(r['row']+1)*CH,i*CW:(i+1)*CW] for i in range(r['frames'])],r['times']) for r in j['rows']]
    panel(ch,R,rough=ch.get('rough')).save(d+'/sheet.png'); print(n)
