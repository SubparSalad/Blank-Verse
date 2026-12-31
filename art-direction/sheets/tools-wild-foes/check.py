"""python3 check.py coneback cairn-marmot ... : no drawing may touch its cell's edge, sink far under the ground line, or be left empty"""
import sys,json,os; from PIL import Image; import numpy as np
O=os.path.dirname(os.path.abspath(__file__))+'/out/'
for k in sys.argv[1:]:
    m=json.load(open(O+f'{k}/{k}.json')); W,H=m['cell']; g=m['ground_point'][1]; bad=[]; n=0; col=set()
    for r in m['rows']:
        for f in r['frames']:
            a=np.asarray(Image.open(O+f'{k}/frames/{f}').convert('RGBA')); al=a[...,3]>0; n+=1
            if not al.any(): bad.append((f,'empty')); continue
            y=np.flatnonzero(al.any(1)); x=np.flatnonzero(al.any(0))
            if x[0]<1 or x[-1]>W-2 or y[0]<1 or y[-1]>H-2: bad.append((f,'edge'))
            low=H-1-y[-1]
            if low<g-11: bad.append((f,'under ground by %d'%(g-low)))
        if len(r['frames'])!=len(r['times'].split()): bad.append((r['name'],'times do not match'))
    print(k,n,'drawings','OK' if not bad else bad)
