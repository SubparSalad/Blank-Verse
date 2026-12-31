"""zoom: python3 z.py module Class coat 'Row:1,2;Row2:0' [zoom] [cols]"""
import sys,importlib,lay; from critter import *
m=importlib.import_module(sys.argv[1]); s=getattr(m,sys.argv[2])(sys.argv[3] if sys.argv[3]!='-' else None); fn=getattr(m,sys.argv[7]) if len(sys.argv)>7 else m.rows
P={n:f for n,f,_ in fn(s)}; fs=[]
for it in sys.argv[4].split(';'):
    n,_,i=it.partition(':'); r=[x for x in P if x.startswith(n)][0]; fs+=[P[r][int(j)] for j in i.split(',')] if i else P[r]
print(look(fs,'scratch/z.png',int(sys.argv[5]) if len(sys.argv)>5 else 7,int(sys.argv[6]) if len(sys.argv)>6 else 4))
