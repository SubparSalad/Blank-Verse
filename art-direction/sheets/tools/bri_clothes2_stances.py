"""Briska's second clothes: the three styles side by side, and a picture of both outfits together.
python bri_clothes2_stances.py   (reads scratch/w/s3/out/c2_1, c2_2, c2_3 and the first sheets in ../briska)"""
import sys,glob,re,json; from PIL import Image,ImageDraw,ImageFont
SC=lambda n:ImageFont.truetype('scratch/w/sk/alegreya-sc800.ttf',n); TX=lambda n:ImageFont.truetype('scratch/w/sk/alegreya700.ttf',n)
O='scratch/w/s3/out/'; B='art-direction/sheets/briska'; CORAL=(158,50,46); INK=(110,80,62)
NEW=[O+'c2_1',O+'c2_2',O+'c2_3']; OLD=[B,B+'/style-2',B+'/style-3']
names=['1  Learning','2  Trusting','3  Together']; sub=['Low crouch, blades wide','Upright, blades along the forearms','Side on, one high and one low']
def fr(d,pat): return [x for x in sorted(glob.glob(d+'/frames/*.png')) if re.search(pat,x.split('/')[-1])]
def held(d,n):
    J=json.load(open(d+'/grid.json')); r=[q for q in J['rows'] if q['name'].startswith(f'Attack {n}')][0]; t=[int(re.sub(r'\D','',z) or 30) for z in r['times'].split()]
    i=max(range(len(t)-1),key=lambda i:t[i]); return fr(d,f"^{r['row']+1:02d}_.*_{i+1}\\.png$")[0]
def crop(p): a=Image.open(p).convert('RGBA'); return a.crop(a.getbbox())
def big(a,k): return a.resize((a.width*k,a.height*k),0)
def black(a): s=Image.new('RGBA',a.size,(30,22,20,255)); s.putalpha(a.split()[3]); return s
def styles():
    W=1960; cw=(W-80)//3; L=Image.new('RGB',(W,1240),(240,230,206)); d=ImageDraw.Draw(L); d.text((40,24),'Briska in her fair-day clothes, three fighting styles',font=SC(56),fill=CORAL)
    for i,dd in enumerate(NEW):
        x=40+i*cw; d.text((x,110),names[i],font=SC(38),fill=(67,38,31)); d.text((x,158),sub[i],font=TX(26),fill=INK)
        a=crop(fr(dd,r'_ready.*_1\.png$')[0]); b=big(a,4); L.paste(b,(x+(cw-b.width)//2-70,570-b.height),b)
        s=big(black(a),2)
        if b.width+s.width<cw-40: L.paste(s,(x+cw-s.width-34,570-s.height),s)
        else: L.paste(s,(x+(cw-s.width)//2,740-s.height),s)
        for n,(xx,yy) in zip((1,2,3),((0,900),(cw//2-10,900),(cw//4,1200))):
            c=big(crop(held(dd,n)),2); L.paste(c,(x+xx+max(0,(cw//2-c.width)//2),yy-c.height),c)
        if i: d.line((x-14,110,x-14,1210),fill=(214,198,164),width=2)
    L.save(O+'briska_fair-day_three_styles.png')
def both():
    P=[(0,'stand_down.*_1'),(0,'stand_side.*_1'),(0,'stand_up.*_1'),(0,r'_ready.*_1'),(1,r'_ready.*_1'),(2,r'_ready.*_1')]
    T=['Front','Side','Back','Style 1','Style 2','Style 3']; W=1960; cw=(W-80)//6; H=1000
    L=Image.new('RGB',(W,H),(240,230,206)); d=ImageDraw.Draw(L); d.text((40,20),'Briska, first and second clothes',font=SC(56),fill=CORAL)
    for r,(D,base) in enumerate(((OLD,470),(NEW,900))):
        for j,(s,p) in enumerate(P):
            f=fr(D[s],p+r'\.png$'); b=big(crop(f[0]),4); L.paste(b,(40+j*cw+(cw-b.width)//2,base-b.height),b)
            if r: w=d.textlength(T[j],font=SC(30)); d.text((40+j*cw+(cw-w)//2,base+16),T[j],font=SC(30),fill=(67,38,31))
    L.save(O+'briska_two_outfits.png')
styles(); both()
