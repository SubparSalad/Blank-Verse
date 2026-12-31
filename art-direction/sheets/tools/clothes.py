"""Both sets of clothes side by side. python clothes.py caz "A line on set 1" "A line on set 2"
Needs out/<hero> with out/<hero>_2 and _3 (first clothes), and out/<hero>_c2_1, _2 and _3 (second clothes)."""
import sys,glob
from PIL import Image,ImageDraw,ImageFont; import numpy as np
O='scratch/w/s3/out/'; SC=lambda n:ImageFont.truetype('scratch/w/sk/alegreya-sc800.ttf',n); TX=lambda n:ImageFont.truetype('scratch/w/sk/alegreya700.ttf',n)
def pic(d,pat,k):
    f=sorted(glob.glob(f'{O}{d}/frames/*{pat}.png')); assert f,(d,pat); i=Image.open(f[0]); i=i.crop(i.getbbox()); return i.resize((i.width*k,i.height*k),0)
def board(who,title,lines,col,held2,held3):
    L=Image.new('RGB',(1960,1330),(240,230,206)); d=ImageDraw.Draw(L); d.text((40,22),title,font=SC(56),fill=col)
    for r,(line,dirs) in enumerate(zip(lines,((who,who+'_2',who+'_3'),(who+'_c2_1',who+'_c2_2',who+'_c2_3')))):
        y=112+r*606; base=y+440
        d.text((40,y),f'{r+1}  {line}',font=TX(30),fill=(67,38,31))
        x=40
        for pat in('stand_down_1','stand_side_1','stand_up_1','_ready_1'):
            i=pic(dirs[0],pat,4); L.paste(i,(x,base-i.height),i); x+=i.width+44
        d.line((40,y+592,1920,y+592),fill=(214,198,164),width=2)
        for (dd,pat),(xx,yy) in zip(((dirs[0],'run_3'),(dirs[1],held2),(dirs[2],held3)),((0,250),(270,250),(60,540))):
            i=pic(dd,pat,2); L.paste(i,(1390+xx,y+yy-i.height+20),i)
    return L
if __name__=='__main__':
    who=sys.argv[1]; C=dict(caz=((150,46,38),'Caz, two sets of clothes'))[who]
    board(who,C[1],sys.argv[2:4],C[0],sys.argv[4],sys.argv[5]).save(f'{O}{who}_two_clothes.png')
