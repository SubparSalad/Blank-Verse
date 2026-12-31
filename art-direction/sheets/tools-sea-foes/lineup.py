"""python3 lineup.py out.png : all eight, taken from their finished sheets, at one scale beside Caz"""
import sys, glob; from tide import *; from PIL import ImageDraw
S_='art-direction/sheets/'
def first(k): return np.array(Image.open(sorted(glob.glob(S_+k+'/frames/01_*_1.png'))[0]).convert('RGBA'))
def items(): return [(a,b,first(k)) for k,a,b in(('pennant-ray','Pennant Ray','flies, strikes with its tail'),('foghorn-whelk','Foghorn Whelk','slow, blasts from far off'),('long-jetty','Long Jetty','tall, stamps from above'),('bollard-bull','Bollard Bull','heavy, falls on you'),('harpooner','Harpooner','throws, then hauls'),('sailmaker','Sailmaker','stitches and whirls'),('topman','Topman','tumbles and kicks'),('galley-cook','Galley Cook','guards, throws the lid'))]+[('Caz','for size',sheet.cz('02_ready_stance_1'))]
def draw(out,title,k=2,per=5,pad=24):
    I=[(a,b,(lambda i:i.crop(i.getbbox()))(Image.fromarray(np.ascontiguousarray(m)))) for a,b,m in items()]; F1,F2,F3=sheet.F_('sc800',44),sheet.F_('sc800',26),sheet.F_('a500',20); m=ImageDraw.Draw(Image.new('L',(4,4)))
    R=[I[i:i+per] for i in range(0,len(I),per)]; cw=[[max(i.width*k,int(m.textlength(a,font=F2)),int(m.textlength(b,font=F3)))+pad*2 for a,b,i in r] for r in R]; hh=[max(i.height for _,_,i in r)*k+100 for r in R]; S=Image.new('RGB',(max(map(sum,cw))+20,90+sum(hh)),sheet.CREAM); D=ImageDraw.Draw(S); D.text((30,16),title,font=F1,fill=sheet.RED); Y=80
    for r,w_,h in zip(R,cw,hh):
        y=Y+h-90; D.line((20,y,S.width-20,y),fill=sheet.LINE,width=2); x=10+(S.width-20-sum(w_))//2
        for (a,b,i),w in zip(r,w_): j=i.resize((i.width*k,i.height*k),0); S.paste(j,(x+(w-j.width)//2,y-j.height),j); D.text((x+w/2,y+12),a,font=F2,fill=sheet.INK,anchor='ma'); D.text((x+w/2,y+46),b,font=F3,fill=sheet.SOFT,anchor='ma'); x+=w
        Y+=h
    S.save(out,optimize=True); return S.size
if __name__=='__main__': print(draw(sys.argv[1],'New foes of the sea, and pirates'))
