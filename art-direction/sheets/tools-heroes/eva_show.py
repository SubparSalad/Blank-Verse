"""Evariste's labelled sheets (every drawing trimmed, long rows wrap), the three stances side by side, and a plain moving preview. Reads what eva_styles.py make left in the output folder."""
import json,glob,os,re,sys,subprocess; import numpy as np; from PIL import Image,ImageDraw,ImageFont
SC=lambda n:ImageFont.truetype('scratch/w/sk/alegreya-sc800.ttf',n); TX=lambda n:ImageFont.truetype('scratch/w/sk/alegreya700.ttf',n)
PAPER,INK,BR,COL=(240,230,206),(67,38,31),(96,68,52),(36,99,154); FX,FY,CW,CH=84,20,192,168
def rows(d):
    J=json.load(open(d+'/grid.json'))['rows']; f=sorted(glob.glob(d+'/frames/*.png')); return [(r['name'],[Image.open(x).convert('RGBA') for x in sorted((x for x in f if os.path.basename(x).startswith(f"{r['row']+1:02d}_")),key=lambda x:int(re.findall(r'_(\d+)\.png',x)[0]))],r['times']) for r in J]
def sheet(d,title,path,ids=None,k=2,W=1960):
    R=rows(d); R=R if ids is None else [R[i] for i in ids]; L=Image.new('RGB',(W,9000),PAPER); D=ImageDraw.Draw(L); D.text((40,22),title,font=SC(52),fill=COL)
    D.text((42,86),'Cells 192 by 168, feet at 84 across and 20 up. Times are in sixtieths of a second. An asterisk marks where the next button press can cut in.',font=TX(22),fill=BR); B=[]
    for n,F,t in R:
        c=[a.crop((a.getbbox()[0],a.getbbox()[1],a.getbbox()[2],CH-FY+8)) for a in F]; w=sum(a.width*k for a in c)+22*(len(c)-1); B.append((n,c,t,max(w,D.textlength(n,font=SC(28)))))
    y=130; i=0
    while i<len(B):
        x=40; line=[]
        while i<len(B) and (not line or x+B[i][3]<=W-40): line.append((x,B[i])); x+=int(B[i][3])+56; i+=1
        h=max(a.height for _,b in line for a in b[1])*k; g=y+h-8*k
        for x,(n,c,t,w) in line:
            D.line((x,g,x+w,g),fill=(222,208,176),width=2); q=x
            for a in c: b=a.resize((a.width*k,a.height*k),0); L.paste(b,(q,y+h-b.height),b); q+=b.width+22
            D.text((x,y+h+4),n,font=SC(28),fill=INK); D.text((x,y+h+38),'  ·  '.join(t.split()),font=TX(20),fill=(110,80,62))
        y+=h+92
    L.crop((0,0,W,y)).save(path); return y
def stances(D3,path,title='Evariste, three fighting styles',sub=('She stands on the ground, he leans','He carries her like a herald’s mace','She trails behind, he offers his hand')):
    W=1960; cw=(W-80)//3; L=Image.new('RGB',(W,1300),PAPER); d=ImageDraw.Draw(L); d.text((40,24),title,font=SC(56),fill=COL); cut=lambda a:a.crop(a.getbbox())
    for i,dd in enumerate(D3):
        R=rows(dd); x=40+i*cw; d.text((x,110),('1  Learning','2  Trusting','3  Together')[i],font=SC(38),fill=INK); d.text((x,158),sub[i],font=TX(25),fill=BR)
        a=cut([F for n,F,_ in R if n.startswith('Ready')][0][0]); b=a.resize((a.width*4,a.height*4),0); L.paste(b,(x+8,610-b.height),b); s=Image.new('RGBA',a.size,(30,22,20,255)); s.putalpha(a.split()[3]); s=s.resize((a.width*3//2,a.height*3//2),0); L.paste(s,(x+cw-s.width-24,610-s.height),s)
        for n,(xx,yy) in zip((1,2,3),((0,900),(cw//2-6,900),(cw//5,1230))):
            _,F,t=[r for r in R if r[0].startswith(f'Attack {n}')][0]; T=[int(re.sub(r'\D','',z) or 0) for z in t.split()]; m=max(range(len(T)-1),key=lambda q:T[q]); c=cut(F[m]); c=c.resize((c.width*2,c.height*2),0); L.paste(c,(x+xx,yy-c.height),c)
        if i: d.line((x-14,110,x-14,1260),fill=(214,198,164),width=2)
    L.save(path)
def moving(D_,path):
    """every row in turn on a plain ground, 60 a second, each drawing held; nothing in between"""
    W,H=960,540; k=2; gy=430; bg=np.zeros((H,W,3),'uint8'); bg[:gy-60]=(94,112,120); bg[gy-60:]=(126,118,96); base=Image.fromarray(bg)
    P=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',path],stdin=subprocess.PIPE); N=0
    for d,title in D_:
        for n,F,t in rows(d):
            T=[int(re.sub(r'\D','',z) or 40) for z in t.split()]; T=T*len(F) if len(T)==1 else T; run=n.startswith('Run'); rep=3 if run else 2 if n.startswith('Ready') else 1
            for r in range(rep):
                for i,(a,q) in enumerate(zip(F,T)):
                    b=a.resize((CW*k,CH*k),0)
                    for u in (0,):
                        m=q; x=(W//2-FX*k-30) if not run else int(W//2-FX*k-30+(r*len(F)+i-9)*k*(14 if 'march' in n else 17 if 'gliding' in n else 13))
                        f=base.copy(); dr=ImageDraw.Draw(f); dr.ellipse((x+FX*k-46,gy-10,x+FX*k+46,gy+8),fill=(98,90,74)); f.paste(b,(x,gy-(CH-FY)*k),b); dr.text((24,20),title,font=SC(30),fill=(240,230,206)); dr.text((24,60),n,font=TX(22),fill=(226,214,186)); P.stdin.write(f.tobytes()*m); N+=m
    P.stdin.close(); P.wait(); return N/60
def pair(A_,B_,path):
    """both sets of clothes, one above the other: front, half turned, back, then the three stances"""
    W=1960; k=4; L=Image.new('RGB',(W,1010),PAPER); d=ImageDraw.Draw(L); d.text((40,24),'Evariste, two sets of clothes',font=SC(56),fill=COL)
    for n,(D3,t) in enumerate(((A_,'First: at court'),(B_,'Second: at work'))):
        R=[rows(x) for x in D3]; get=lambda r,s_:[F for q,F,_ in r if q==s_ or q.startswith(s_+',')][0][0]; P=[get(R[0],'Stand down'),get(R[0],'Stand, half turned'),get(R[0],'Stand up')]+[get(r,'Ready') for r in R]
        P=[a.crop(a.getbbox()) for a in P]; m=3; y=545+n*430; d.text((40,y-385),t,font=SC(34),fill=INK); x=40; gap=(W-80-sum(a.width*m for a in P))//5
        for a in P: b=a.resize((a.width*m,a.height*m),0); L.paste(b,(x,y-b.height),b); x+=b.width+gap
    L.save(path)
if __name__=='__main__':
    O='scratch/w/s3/out/'; S=O+'evariste'; T=('trusting','together')
    def clean(d):
        for x in glob.glob(d+'/sheet_*.png'): os.remove(x)
    if 'styles' in sys.argv:
        n=24; sheet(S,'Evariste, style 1: learning',S+'/sheet_evariste_in_battle.png',range(n)); sheet(S,'Evariste, in town',S+'/sheet_evariste_in_town.png',range(n,len(rows(S))))
        for q in(2,3): clean(f'{O}eva_{q}'); sheet(f'{O}eva_{q}',f'Evariste, style {q}: {T[q-2]}',f'{O}eva_{q}/sheet_evariste_style_{q}_{T[q-2]}.png')
        stances((S,O+'eva_2',O+'eva_3'),O+'evariste_three_styles.png'); moving(((O+'eva_2','Style 2, trusting'),(O+'eva_3','Style 3, together')),O+'evariste_styles_moving.mp4')
    if 'clothes' in sys.argv:
        for q in(1,2,3): clean(f'{O}eva_c2_{q}')
        n=24; sheet(O+'eva_c2_1','Evariste at work, style 1: learning',O+'eva_c2_1/sheet_evariste_work_style_1_learning.png',range(n)); sheet(O+'eva_c2_1','Evariste at work, in town',O+'eva_c2_1/sheet_evariste_work_in_town.png',range(n,len(rows(O+'eva_c2_1'))))
        for q in(2,3): sheet(f'{O}eva_c2_{q}',f'Evariste at work, style {q}: {T[q-2]}',f'{O}eva_c2_{q}/sheet_evariste_work_style_{q}_{T[q-2]}.png')
        pair((S,O+'eva_2',O+'eva_3'),tuple(f'{O}eva_c2_{q}' for q in(1,2,3)),O+'evariste_two_sets_of_clothes.png')
