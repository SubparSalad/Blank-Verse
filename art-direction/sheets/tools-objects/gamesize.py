from PIL import Image, ImageDraw
import glob,json,os
O='art-direction/sheets/objects'
caz=Image.open('scratch/w/obj/caz/25_stand_down_1.png').convert('RGBA'); caz=caz.crop(caz.getbbox())
def screen(keys,name):
    im=Image.new('RGB',(640,360),(128,116,108)); d=ImageDraw.Draw(im)
    x=10; base=165; 
    for k in keys:
        if k=='caz':
            if x+caz.width>630: x=10; base+=170
            im.paste(caz,(x,base-caz.height),caz); x+=caz.width+10; continue
        j=json.load(open(f'{O}/{k}/grid.json')); f=sorted(glob.glob(f'{O}/{k}/frames/*.png'))[0]; a=Image.open(f).convert('RGBA'); b=a.getbbox(); gy=j['ground_point'][1]; a=a.crop((b[0],0,b[2],a.height))
        if x+a.width>630: x=10; base+=170
        im.paste(a,(x,base-gy),a); x+=a.width+10
    im.resize((1280,720),0).save(name)
screen(['caz','door-house','chest-trunk','save-well','lever','block','caz','break-barrel','break-pot','lamp-street','item-letter','post-box'],'scratch/w/out/gs1.png')
screen(['caz','market-stall','sign-loaf','water-wheel','notice-board','caz','brazier','bell-great','bridge-left','hand-pump','break-crate','wheel'],'scratch/w/out/gs2.png')
n={}
for d in sorted(os.listdir(O)):
    if os.path.isdir(f'{O}/{d}/frames'): n[d]=len(os.listdir(f'{O}/{d}/frames'))
print(len(n),sum(n.values()))
