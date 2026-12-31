"""Draws the second townspeople. python3 run.py second1 innkeeper-2,baker-2      (all of a file: python3 run.py second1)
Quick look while designing:       python3 run.py second1 innkeeper-2 look"""
import sys,importlib; sys.path[:0]=['scratch/w/folk','scratch/w/second']
import sheetf; from sheetf import *
m=importlib.import_module(sys.argv[1]); a=sys.argv[2:]; names=[x for x in a if x!='look'] ; names=names[0].split(',') if names else list(m.CAST)
if 'look' in a:
    k=4; B=(18,14,128,148); w,h=B[2]-B[0],B[3]-B[1]; W=Image.new('RGB',(w*k*4,h*k*len(names)),(190,182,166))
    for j,n in enumerate(names):
        ch=m.CAST[n]
        for i,p in enumerate((stand(90,ch)[0],stand(12,ch)[0],stand(-90,ch)[0],P_(talk(ch)[0]) if not ch.get('talk') else ch['talk'][0])): x=Image.fromarray(render_fig(ch,p)).crop(B).resize((w*k,h*k),0); W.paste(x,(i*w*k,j*h*k),x)
    W.save('scratch/w/out/look.png'); print(W.size)
else: sheetf.make(sys.argv[1],names)
