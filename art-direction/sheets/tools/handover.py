"""One page per hero for whoever perfects the art later: the turnaround, every colour, proportions, faces, costume notes and the full list of actions."""
import sys,importlib,textwrap; who=sys.argv[1]; from human import *; from poses import *; from PIL import ImageDraw,ImageFont
M=importlib.import_module(who+'_acts'); C={'caz':'Caz','sev':'Severine','bri':'Briska'}[who]; import caz; cls=getattr(caz,'Caz') if who=='caz' else getattr(M,C); sp=cls(); sm=importlib.import_module(cls.__module__)
SC=lambda n:ImageFont.truetype('scratch/w/sk/alegreya-sc800.ttf',n); TX=lambda n:ImageFont.truetype('scratch/w/sk/alegreya700.ttf',n)
INFO=dict(caz=dict(full='Caz Hallowmast, 18, breaker of old machines',wpn='The axe is Galliard',
  pal=[('Hair','HAIR'),('Skin','SKIN'),('Coat','COAT'),('Coat patches','PATCH'),('Shirt','SHIRT'),('Trousers','PANT'),('Boots','BOOT'),('Toe caps','CAP'),('Brass','BRASS'),('Straps','STRAP'),('Arm wraps','BAND0'),('Axe iron','BLADE'),('Axe edge','STEEL'),('Amber','AMBER')],
  notes=['Sleeveless rust red coat, open in front, with a high collar and ragged tails. The tails show the speed of every move.','Cream patches low on both tails.','Brass goggles always pushed up on the brow.','Right forearm wrapped in cloth. Left forearm: long glove with a brass guard.','A steel ring and a loop of rope hang on the front of the belt.','Big boots with pale toe caps. They anchor the figure.','Galliard: two uneven black blades with a bright edge and amber cores. The taller horn points away from the grip.','Hair sweeps back and up in many thin locks. Never one solid shape.']),
 sev=dict(full='Severine Valcroft, 19, survey officer',wpn='The spear is Dame Ottoline',
  pal=[('Hair','HAIR'),('Skin','FACE'),('Uniform','NAVY'),('Cape','CAPE'),('Gold trim','GOLD'),('Trousers','CREAM'),('Gloves','GLOVE'),('Boots','BOOT'),('Knee guards','PLATE'),('Belt and pouches','BELT'),('Shaft','SHAFT'),('Spear head','BLADE'),('Ribbon','RIB'),('Amber','AMBER')],
  notes=['Navy double-breasted jacket: two rows of gold buttons, gold edges, short skirt.','Half cape on the left shoulder only, with a gold hem and a gold clasp.','One very long tight braid with a gold tip. It hangs to the knee and streams behind her when she runs.','White gloves with gold cuffs. Cream trousers.','Tall navy boots with grey pointed knee guards.','Straight back in every pose, even when she is hurt.','Dame Ottoline: leaf-shaped silver head, amber core in a gold ring, a blue and cream ribbon in two tails.','Hair is close to black, with one thin blue light across the crown.']),
 bri=dict(full='Briska Mudd, 22, thief',wpn='The daggers are Pell and Mell',
  pal=[('Hair','HAIR'),('Skin','SKINB'),('Headscarf','SCARF'),('Coat','GREEN'),('Hood','GREEN2'),('Coat lining','LIN'),('Shirt','SHIRT'),('Trousers','PANT'),('Wraps','WRAP0'),('Boots','BOOT'),('Leather','LEATH'),('Rope','ROPE'),('Pell, copper','COPPER'),('Mell, silver','STEEL')],
  notes=['Bottle green climbing coat with the hood down, sleeves rolled to the elbow, tan lining on show.','Ochre headscarf over dark curls, knotted behind, with two loose ends that follow the movement.','A heavy coil of pale rope on the right hip.','A climbing strap across the chest with a brass ring.','Wrapped forearms and shins, soft boots, dark fingerless gloves.','Pell, in the right hand: curved blade, copper guard, orange core.','Mell, in the left hand: straight blade, silver guard, yellow core.','Always low, bent at the knee, weight ready to leave.']))[who]
W,H=1960,2400; L=Image.new('RGB',(W,H),(240,230,206)); d=ImageDraw.Draw(L); ink,br=(67,38,31),(96,68,52)
d.text((50,28),C,font=SC(72),fill=sp.colour); d.text((54,112),INFO['full']+'. '+INFO['wpn']+'.',font=TX(28),fill=br)
fx=getattr(sp,'foot',None) or (70,16); im=lambda p:Image.fromarray(shot(sp,p)); z=4
# turnaround with a height ruler
base=640; ps=[turn(t(),y) for y in(90,45,12,-45,-90)]+[M.ready(0)]; x=70; hh=0
for i,p in enumerate(ps):
    a=im(dict(p,back=False) if i<5 else p); bb=a.getbbox(); 
    if i==0: hh=bb[3]-bb[1]
    c=a.crop(bb); c=c.resize((c.width*z,c.height*z),0); L.paste(c,(x,base-c.height+ (0 if i<5 else 0)),c); d.text((x,base+10),('Front','Three-quarter','Side','Back quarter','Back','Ready')[i],font=SC(24),fill=ink); x+=max(c.width,150)+ (58 if i<4 else 70)
d.line((50,base,W-50,base),fill=(200,180,145),width=2); d.line((50,base-hh*z,x-420,base-hh*z),fill=(214,198,164),width=1); d.text((52,base-hh*z-30),f'{hh} pixels tall',font=TX(20),fill=br)
# faces
y=720; d.text((50,y),'Faces',font=SC(34),fill=ink); y+=48
for i,f in enumerate(('grin','shut','talk','happy','calm','hurt','shock','sad','angry','sleep')):
    a=im(dict(t(face=f),back=False)); bb=a.getbbox(); a=a.crop((fx[0]-20,bb[1],fx[0]+20,bb[1]+31)).resize((160,124),0); L.paste(a,(50+i*186,y),a); d.text((60+i*186,y+128),('Grin','Still','Talk','Happy','Calm','Hurt','Shock','Sad','Angry','Sleep')[i],font=TX(22),fill=br)
# palette
y=960; d.text((50,y),'Colours, dark to light',font=SC(34),fill=ink); y+=50
for i,(n,k) in enumerate(INFO['pal']):
    m=sp.facem if k=='FACE' else getattr(sm,k); cx=50+(i%2)*620; cy=y+(i//2)*62; d.text((cx,cy+4),n,font=TX(23),fill=br)
    for j,c in enumerate(m.r): c=tuple(int(v) for v in c); d.rectangle((cx+190+j*68,cy,cx+190+j*68+62,cy+28),fill=c); d.text((cx+192+j*68,cy+29),'%02x%02x%02x'%c,font=TX(15),fill=br)
# notes
nx=1310; ny=960; d.text((nx,ny),'Keep these the same',font=SC(34),fill=ink); ny+=50
for n in INFO['notes']:
    for i,l in enumerate(textwrap.wrap(n,54)): d.text((nx+(0 if i else 0),ny),l,font=TX(23),fill=br); ny+=28
    ny+=10
# actions
y=max(ny,1450)+20; d.text((50,y),'Every action, in sheet order',font=SC(34),fill=ink); d.text((560,y+10),'Drawings, then hold times in sixtieths of a second. An asterisk marks where the next button press can cut in.',font=TX(21),fill=br); y+=54
R=M.ROWS; n3=-(-len(R)//3)
for i,(n,P,tm) in enumerate(R):
    cx=50+(i//n3)*625; cy=y+(i%n3)*34; d.text((cx,cy),f'{i+1}. {n}',font=TX(21),fill=ink); s=f"{len(P)}:  {' · '.join(tm.replace('hold','held').split())}"; d.text((cx+590-d.textlength(s,font=TX(19)),cy+2),s,font=TX(19),fill=br)
y+=n3*34+20
cell=getattr(sp,'cell',None) or (160,152)
for l in(f'Cells are {cell[0]} by {cell[1]} pixels. The ground point is {fx[0]} from the left and {fx[1]} from the bottom. Light comes warm from the upper left. Outlines are dark and tinted by the colour they touch.',
 'Files: grid.png and grid.json for the engine, frames for single drawings, layers for body and weapon apart, so a new weapon or a later repaint does not touch the body.'): d.text((50,y),l,font=TX(22),fill=br); y+=32
L.crop((0,0,W,y+24)).save(f'scratch/w/s3/out/{who}/handover_{C.lower()}.png'); print(who,hh,len(R),sum(len(p) for _,p,_ in R))
