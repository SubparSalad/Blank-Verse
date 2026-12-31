import sys; sys.path.insert(0,'scratch/w/src'); from hd import *
from PIL import ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf',34) if __import__('os').path.exists('/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf') else ImageFont.load_default(34)
for n,o in(('town','talk'),('battle','battle')):
    a=Image.open(P+f'out/{o}_1x.png').convert('RGB').resize((960,720),0); b=Image.open(P+f'hd/{n}.png'); im=Image.new('RGB',(960+1280+60,720+84),(28,26,34)); d=ImageDraw.Draw(im)
    im.paste(a,(20,64)); im.paste(b,(1000,64)); d.text((20,14),'Before',(240,228,200),font=F); d.text((1000,14),'Now',(240,228,200),font=F); im.save(P+f'hd/compare_{n}.png')
A=Image.open(P+'hd/town.png'); B=Image.open(P+'hd/battle.png'); im=Image.new('RGB',(1520,1360))
im.paste(A.crop((440,320,820,560)).resize((1520//2*1,480),0),(0,0)); im.paste(A.crop((780,330,1180,560)).resize((760,437),0),(760,0)); im.paste(B.crop((100,300,900,640)).resize((1520,646),0),(0,490)); im.save(P+'hd_zoom.png')
