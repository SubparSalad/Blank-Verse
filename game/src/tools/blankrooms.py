# Plain test floors for places that have no finished picture yet. blankrooms.py on|off. Never part of a build.
import sys,os,json; from PIL import Image,ImageDraw
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import parse_rooms as P
B='game/art/bg/'; L=B+'.blank'
for n in (json.load(open(L)) if os.path.exists(L) else []):
    for e in('','_d'):
        if os.path.exists(B+n+e+'.png'): os.remove(B+n+e+'.png')
if os.path.exists(L): os.remove(L)
if sys.argv[1]=='on':
    T=26;SI=16.71;new=[]
    for k,r in P.load().items():
        if r.get('bg') or os.path.exists(B+k+'.png'): continue
        w,h=r['w'],r['h'];H=int(88+h*SI);im=Image.new('RGB',(w*T,H),(70,62,70));d=ImageDraw.Draw(im);dp=Image.new('RGB',(w*T,H));e=dp.load()
        def enc(z): v=int((z+64)*256); return v>>8,v&255,0
        for y in range(H):
            c=enc(max(0,(y-88)/SI))
            for x in range(w*T): e[x,y]=c
        dd=ImageDraw.Draw(dp)
        for y in range(h):
            for x in range(w):
                c=r['kind'][y][x]; d.rectangle([x*T,88+y*SI,x*T+T,88+y*SI+SI],fill=(96,86,90) if c=='#' else [(176,160,132),(168,152,124)][(x+y)&1])
        for s in sorted(r['solid'],key=lambda s:s[1]+s[3]):
            y1=s[1]+s[3];q=[s[0]*T,88+s[1]*SI-20,(s[0]+s[2])*T,88+y1*SI]; d.rectangle(q,fill=(132,110,100),outline=(80,64,60)); dd.rectangle(q,fill=enc(y1))
        im.save(B+k+'.png');dp.save(B+k+'_d.png');new.append(k)
    json.dump(new,open(L,'w'));print(len(new),'blank rooms')
