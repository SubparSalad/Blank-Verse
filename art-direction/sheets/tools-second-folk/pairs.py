"""Line-up of each first version beside its second version. python3 pairs.py"""
from PIL import Image,ImageDraw,ImageFont
import glob
S='art-direction/sheets'
names='innkeeper baker smith fisher guard merchant scholar traveller dock-worker maid cook milkmaid elder-woman elder-man boy girl'.split()
def get(p): 
    f=glob.glob(f'{S}/{p}/frames/01_*_1.png'); return Image.open(sorted(f)[0]).convert('RGBA')
B=(20,8,128,140); w,h=B[2]-B[0],B[3]-B[1]; k=3; cw,ch=w*k*2+24,h*k+54
def font(sz):
    for p in glob.glob('scratch/w/**/*Alegreya*Bold*',recursive=True)+['/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf']:
        try: return ImageFont.truetype(p,sz)
        except Exception: pass
    return ImageFont.load_default()
W,H=cw*4+40,ch*4+96; im=Image.new('RGB',(W,H),(240,230,204)); d=ImageDraw.Draw(im)
d.text((28,22),'Townspeople: first version and second version, side by side',fill=(70,40,30),font=font(34))
for i,n in enumerate(names):
    x,y=20+(i%4)*cw,80+(i//4)*ch
    for j,p in enumerate((n,n+'-2')):
        t=get(p).crop(B).resize((w*k,h*k),0); im.paste(t,(x+12+j*w*k,y),t)
    d.text((x+cw//2,y+h*k+14),n.replace('-',' ').capitalize(),fill=(70,40,30),font=font(24),anchor='mm')
    d.rectangle((x+6,y-4,x+cw-6,y+ch-12),outline=(205,188,150),width=2)
im.save(f'{S}/townspeople/second-versions-all.png'); print(im.size)
