"""python3 wsheet.py makers carpenter,mason   (sheets go to scratch/w/out/sheets; says if a drawing touches the edge of its cell)"""
import sys; sys.path[:0]=['scratch/w/wf','scratch/w/folk']
import sheetf,numpy as np
out=sheetf.make(sys.argv[1],sys.argv[2].split(','))
for n,(d,R) in out.items():
    for name,f,_ in R:
        for i,a in enumerate(f):
            al=a[...,3]>0; e=[k for k,v in dict(left=al[:,0],right=al[:,-1],top=al[0],bottom=al[-1]).items() if v.any()]
            if e: print('  EDGE',n,name,i+1,e)
