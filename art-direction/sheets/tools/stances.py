"""One picture per hero with the three fighting styles side by side: ready stance, the same as a black shape, and three attacks. python stances.py caz|sev|bri"""
import sys,glob,re; from PIL import Image,ImageDraw,ImageFont; who=sys.argv[1]
N={'caz':('Caz',(150,40,40)),'sev':('Severine',(44,62,120)),'bri':('Briska',(52,92,56))}[who]
SC=lambda n:ImageFont.truetype('scratch/w/sk/alegreya-sc800.ttf',n); TX=lambda n:ImageFont.truetype('scratch/w/sk/alegreya700.ttf',n)
O='scratch/w/s3/out/'; D=[O+who,O+who+'_2',O+who+'_3']; names=['1  Learning','2  Trusting','3  Together']
sub=dict(caz=['Both hands, axe held low behind','Axe rides on the shoulder','Axe out in front, ready to turn'],sev=['The drill book guard','High guard, point down','One hand, the other behind her back'],bri=['Low crouch, blades wide','Upright, blades along the forearms','Side on, one high and one low'])[who]
PICK={'caz':[('attack_1',3),('attack_2',3),('attack_3',4)]}
def fr(d,pat):
    f=sorted(glob.glob(d+'/frames/*.png')); r=[x for x in f if re.search(pat,x.split('/')[-1])]; return r
def held(d,n):
    import json; J=json.load(open(d+'/grid.json')); r=[q for q in J['rows'] if q['name'].startswith(f'Attack {n}')][0]; t=[int(re.sub(r'\D','',z) or 30) for z in r['times'].split()]
    i=max(range(len(t)-1),key=lambda i:t[i]); return fr(d,f"^{r['row']+1:02d}_.*_{i+1}\\.png$")[0]
def crop(p): a=Image.open(p).convert('RGBA'); return a.crop(a.getbbox())
W=1960; k=3; cw=(W-80)//3; L=Image.new('RGB',(W,1240),(240,230,206)); d=ImageDraw.Draw(L); d.text((40,24),N[0]+', three fighting styles',font=SC(56),fill=N[1])
for i,dd in enumerate(D):
    x=40+i*cw; d.text((x,110),names[i],font=SC(38),fill=(67,38,31)); d.text((x,158),sub[i],font=TX(26),fill=(110,80,62))
    a=crop(fr(dd,r'_ready.*_1\.png$')[0]); b=a.resize((a.width*4,a.height*4),0); L.paste(b,(x+(cw-b.width)//2-60,560-b.height),b)
    s=Image.new('RGBA',a.size,(30,22,20,255)); s.putalpha(a.split()[3]); s=s.resize((a.width*2,a.height*2),0); L.paste(s,(x+cw-s.width-14,560-s.height),s) if b.width+s.width<cw-20 else L.paste(s,(x+(cw-s.width)//2,740-s.height),s)
    y=1130
    for n,(xx,yy) in zip((1,2,3),((0,900),(cw//2-10,900),(cw//4,1200))):
        c=crop(held(dd,n)); c=c.resize((c.width*2,c.height*2),0); L.paste(c,(x+xx+max(0,(cw//2-c.width)//2),yy-c.height),c)
    if i: d.line((x-14,110,x-14,1210),fill=(214,198,164),width=2)
L.save(f'{O}{who}_three_styles.png')
