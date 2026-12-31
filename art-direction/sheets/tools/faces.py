"""Faces and hands enlarged, all three heroes: rows of expressions front and three-quarter."""
import sys; import caz_acts as c,sev_acts as s,bri_acts as b; from caz import Caz; from human import shot; from poses import *; from PIL import Image
G=Image.new('RGBA',(10*46,6*46),(123,137,146,255)); r=0
for sp,m in((Caz(),c),(s.Severine(),s),(b.Briska(),b)):
    fx=(getattr(sp,'foot',None) or (70,16))[0]
    for y in(90,40):
        for i,f in enumerate(('grin','shut','talk','happy','calm','hurt','shock','sad','angry','sleep')):
            im=Image.fromarray(shot(sp,dict(turn(t(face=f,hR=(-14,60,8),eR=(-1,-.4,0)),y),back=False))); im=im.crop((fx-25,40,fx+21,86)); G.paste(im,(i*46,r*46),im)
        r+=1
G.resize((G.width*4,G.height*4),0).save('out/faces.png')
