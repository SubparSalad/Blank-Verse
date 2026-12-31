"""All finished wild animals beside Caz at one size. Run after the sheets are made: python3 overview.py"""
from wlay import *
import glob,os
ROWS=['birch-buck birch-doe birch-fawn bracken-fox field-rabbit red-squirrel hedgehog'.split(),'grey-heron river-otter meadow-marmot tawny-owl shore-gull street-pigeon white-dove kingfisher robin bluecap thistle-finch'.split()]
ROWS+=['harbour-seal seal-pup bay-dolphin river-carp striped-perch coral-wrasse'.split(),'button-crab reed-frog snow-hare brock-badger mountain-kite brimstone-butterfly azure-butterfly ember-butterfly'.split()]
Z=2; I=Image.new('RGB',(2600,1100),(240,230,206)); d=ImageDraw.Draw(I); d.text((30,14),'Wild and shore animals',font=F_('sc800',44),fill=(67,38,31)); y=300; right=0
def put(im,x,y): im=im.crop(im.getbbox()); im=im.resize((im.width*Z,im.height*Z),0); I.paste(im,(x,y-im.height),im); return im.width
for n,R in enumerate(ROWS):
    x=30
    if n==0: x+=put(Image.open(HERE+'/caz/02_ready_stance_1.png').convert('RGBA'),x,y)+30
    for k in R:
        pre,end=('06_','_1.png') if 'butterfly' in k else (('01_','_1.png') if k in ('bay-dolphin','river-carp','striped-perch','coral-wrasse') else ('02_','_1.png'))
        f=[p for p in sorted(glob.glob(f'{HERE}/out/{k}/frames/*.png')) if os.path.basename(p).startswith(pre) and p.endswith(end)][0]
        t=json.load(open(f'{HERE}/out/{k}/grid.json'))['name']; tw=d.textlength(t,font=F_('a500',19)); im=Image.open(f).convert('RGBA'); bw=(im.getbbox()[2]-im.getbbox()[0])*Z; w=put(im,int(x+max(0,tw-bw)/2),y); d.text((x+max(0,bw-tw)/2,y+6),t,font=F_('a500',19),fill=(90,62,48)); x+=int(max(w,tw))+22
    right=max(right,x); y+=230 if n else 260
I=I.crop((0,0,right+10,y-180)); I.save(HERE+'/out/wild-animals-lineup.png'); print(I.size)
