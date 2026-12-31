"""Enlarged look at single drawings: python3 one.py second2 guard-2:Stand side:0 scholar-2:Stand down:0"""
import sys,importlib; sys.path[:0]=['scratch/w/folk','scratch/w/second']
from sheetf import *
m=importlib.import_module(sys.argv[1]); C=[]
for a in sys.argv[2:]:
    n,r,i=a.split(':'); ch=m.CAST[n]; row=[x for x in base_rows(ch) if x[0].startswith(r)][0]; C.append(Image.fromarray(render_fig(ch,row[1][int(i)])))
W=Image.new('RGB',(120*5*len(C),140*5),(214,204,182))
for k,c in enumerate(C): x=c.crop((20,12,140,152)).resize((600,700),0); W.paste(x,(k*600,0),x)
W.save('scratch/w/out/one.png')
