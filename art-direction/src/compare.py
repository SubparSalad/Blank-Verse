import sys; sys.path.insert(0,'scratch/w/src'); import ui
from PIL import Image
O='design-mocks/sprites/'; S='game/art-samples/'; P='scratch/w/'
def lab(im,x,y,t,k=3,c=(240,232,212)):
    s=Image.new('RGB',(ui.width(t)+2,11),(28,26,32)); ui.text(s,0,1,t,c); im.paste(s.resize((s.width*k,s.height*k),0),(x,y))
def pair(o,n,out,lo='Old',ln='New',k=3):
    im=Image.new('RGB',(320*k*2+36,240*k+66),(28,26,32)); lab(im,12,12,lo); lab(im,320*k+24,12,ln)
    for i,f in enumerate((o,n)): im.paste(Image.open(f).convert('RGB').resize((320*k,240*k),0),(12+i*(320*k+12),54))
    im.save(P+'out/'+out)
pair(O+'battle_1x.png',P+'out/battle_1x.png','compare_battle.png'); pair(O+'underfoot_1x.png',P+'out/town_1x.png','compare_town.png')

def cell(f,cw,ch,c,r):
    t=Image.open(S+f+'.png').convert('RGBA').crop((c*cw,r*ch,c*cw+cw,r*ch+ch)); return t.crop(t.getbbox())
sp=lambda n:Image.open(P+f'spr/{n}.png')
old=[cell('f_caz',48,56,0,0),cell('b_caz',128,112,0,0),cell('b_caz',128,112,2,1),cell('b_caz',128,112,4,1),cell('b_sev',128,112,2,1),cell('p_caz',64,80,1,0)]
new=[sp('cf1'),sp('cb1'),sp('cb3'),sp('cb2'),sp('sb2'),sp('cp1')]
im=Image.new('RGB',(560,262),(104,114,128)); x=6
for o,n in zip(old,new):
    w=max(o.width,n.width); im.paste(o,(x+(w-o.width)//2,122-o.height),o); im.paste(n,(x+(w-n.width)//2,252-n.height),n); x+=w+10
im=im.crop((0,0,x,262)).resize((x*4,262*4),0); lab(im,12,12,'Old'); lab(im,12,530,'New'); im.save(P+'out/compare_people.png'); print(im.size)
