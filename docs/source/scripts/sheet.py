import sys; sys.path.insert(0,'scratch/w/src')
from sprites import split
from PIL import Image, ImageDraw
for grp,name in ((['cazb','cazf','cazp','cazchop','cazrun'],'A'),(['sevb','sevp','town','crane'],'B')):
    H=300; W=1700; im=Image.new('RGB',(W,H*len(grp)),(90,110,120)); d=ImageDraw.Draw(im)
    for r,f in enumerate(grp):
        x=10
        for i,s in enumerate(split(Image.open(f'gen/{f}.png'))):
            k=(H-30)/max(s.height,1); k=min(k,.42); t=s.resize((int(s.width*k),int(s.height*k))); im.paste(t,(x,r*H+25),t); d.text((x,r*H+5),f'{f}{i} {s.size}'); x+=t.width+15
    im.save(f'scratch/w/sheet{name}.png')
