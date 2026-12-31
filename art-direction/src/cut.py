import sys; sys.path.insert(0,'scratch/w/src'); from sprites import *
import os; os.makedirs('scratch/w/spr',exist_ok=True)
G='scratch/w/gen/'
for f,sc,names in (('cazb',.150,'cb1 cb2 cb3'),('sevb',.150,'sb1 sb2 sf1'),('cazf',.085,'cf1 cf2 cf3 cf4'),('cazp',.158,'cp1 cp2 cp3'),('crane',.158,'cr1'),('town',.098,'t1 t2 t3 t4 t5 t6')):
    for s,nm in zip(split(Image.open(G+f+'.png')),names.split()):
        k=.093 if nm=='sf1' else sc
        t=tosprite(s,k,{'cr1':48,'cp1':64,'cp2':64,'cp3':64}.get(nm,24),70 if nm[1]=='p' else 110,.8 if nm[1]=='p' else .55); t.save(f'scratch/w/spr/{nm}.png'); print(nm,t.size)
S=Image.new('RGB',(330,300),(122,136,148)); x=4
def row(ns,y,x=4):
    for n in ns: t=Image.open(f'scratch/w/spr/{n}.png'); S.paste(t,(x,y-t.height),t); x+=t.width+5
row(['cb1','cb2','cb3'],100); row(['sb1','sb2'],175); row(['sf1','cf1','cf2','cf3','cf4'],175,195); row(['cp1','cp2','cp3'],290)
S.resize((1320,1200),0).save('scratch/w/spr_sheet.png')
# pixel retouch by hand: eye colour and the small smile are lost at this size
A=(222,140,38); D=(52,26,24); W=(244,234,214); L=(150,88,60)
for n,px in {'cp1':{(44,33):A,(44,34):A,(45,34):A,(45,33):D,(57,37):A,(57,38):A,(58,37):W},'cp2':{(47,33):D,(48,33):D,(48,34):A,(48,35):A,(47,34):A,(47,35):A,(58,37):A,(58,38):A,(57,38):W},
 'cp3':{(45,39):D,(46,39):D,(45,40):A,(46,40):A,(45,41):A,(43,40):W,(54,42):D,(54,43):A,(53,43):W,(42,52):L,(43,53):L,(44,53):L,(45,53):L,(46,53):L,(47,53):L,(48,52):L}}.items():
    t=Image.open(f'scratch/w/spr/{n}.png')
    for xy,c in px.items(): t.putpixel(xy,c+(255,))
    t.save(f'scratch/w/spr/{n}.png')
