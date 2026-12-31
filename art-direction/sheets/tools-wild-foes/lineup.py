"""python3 lineup.py out.png title key key ... : idle drawings side by side at one scale, with Caz"""
import sys,os; from wild import *; from PIL import ImageDraw
def lineup(out,items,title,W=1500,k=2,pick=None):
    pad=26; ims=[]
    for key,name,sub in items:
        d=sheet.OUT+key+'/frames/'; f=sorted(os.listdir(d)); im=Image.open(d+f[0]).convert('RGBA'); ims.append((name,sub,im.crop(im.getbbox())))
    c=Image.fromarray(sheet.cz('02_ready_stance_1')); ims.append(('Caz','for size',c.crop(c.getbbox()))); F1,F2,F3=sheet.F_('sc800',44),sheet.F_('sc800',26),sheet.F_('a500',20); m=ImageDraw.Draw(Image.new('L',(4,4)))
    cw=[max(i.width*k,int(m.textlength(n,font=F2)),int(m.textlength(s,font=F3)))+pad*2 for n,s,i in ims]; hh=max(i.height for _,_,i in ims)*k; S=Image.new('RGB',(max(sum(cw)+20,500),hh+190),sheet.CREAM); D=ImageDraw.Draw(S); D.text((30,16),title,font=F1,fill=sheet.RED); x=10; y=hh+96
    D.line((20,y,S.width-20,y),fill=sheet.LINE,width=2)
    for (n,s,i),w in zip(ims,cw): j=i.resize((i.width*k,i.height*k),0); S.paste(j,(x+(w-j.width)//2,y-j.height),j); D.text((x+w/2,y+12),n,font=F2,fill=sheet.INK,anchor='ma'); D.text((x+w/2,y+48),s,font=F3,fill=sheet.SOFT,anchor='ma'); x+=w
    S.save(out,optimize=True); return S.size
