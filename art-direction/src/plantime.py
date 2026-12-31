"""Timing test for the planned poses: whole drawings held for set times, nothing in between."""
import sys; sys.path.insert(0,'scratch/w/src'); from posefig import *
O='scratch/w/plan/'; R=RUN(); S=SW8
def tip(q):
    a=q['axe']; b=np.array(q['hR'][:2],float)+np.array([np.cos(a[0]*D),np.sin(a[0]*D)])*a[2]; return b
f=ImageFont.load_default(18); FR=[]
def push(im,off,nm):
    c=Image.new('RGB',(960,H_),(237,235,230)); c.paste(im,(int(off),0)); ImageDraw.Draw(c).line([(0,GY+9),(960,GY+9)],fill=(170,165,160),width=2); ImageDraw.Draw(c).text((12,10),'Pose and timing plan, not finished art.  '+nm,fill=(40,30,30),font=f); FR.append(c)
ri=[draw(q)[0].img() for _,_,q in R]; si=[draw(q)[0].img() for _,_,q in S]
for slow in(1,4):
    x=-200.
    for k in range(48//slow*slow//1 if slow==1 else 16):
        n=k%8
        for _ in range(R[n][1]*slow): push(ri[n],x,f'Run, {"game speed" if slow==1 else "quarter speed"}'); x+=18*K/(R[n][1]*slow); x=x if x<960 else x-1300
    for _ in range(2 if slow==1 else 1):
        for i,(nm,t,q) in enumerate(S):
            for u in range(t*slow): push(si[i],150+(4 if nm=='impact' and u//2%2 and u<8*slow else 0),f'Swing, {"game speed" if slow==1 else "quarter speed"}')
        for _ in range(12*slow): push(si[0],150,'Swing')
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'960x{H_}','-r','60','-i','-','-pix_fmt','yuv420p','-crf','20',O+'timing_test.mp4'],stdin=subprocess.PIPE)
[p.stdin.write(m.tobytes()) for m in FR]; p.stdin.close(); print('ffmpeg',p.wait(),len(FR)/60,'s')
print('run: cycle',sum(t for _,t,_ in R),'ticks; planted foot steps',[R[i][2]['R'][0]-R[i+1][2]['R'][0] for i in range(3)],'units per drawing')
print('run: hips up and down',max(q['y'] for _,_,q in R)-min(q['y'] for _,_,q in R),'; chest against hips',[round(q['cyaw']-q['hyaw']) for _,_,q in R])
print('swing: chest turn',[q['cyaw'] for _,_,q in S],'lean',[q['lean'] for _,_,q in S])
A=[np.asarray(m.convert('L')).astype(int) for m in si]; d=[round(float(np.linalg.norm(tip(S[i+1][2])-tip(S[i][2])))) for i in range(7)]
print('swing: axe head travel between drawings (body is about 100)',d); print('swing: share of picture changed %',[round(100*float((abs(A[i+1]-A[i])>25).sum()/((A[i]<225)|(A[i+1]<225)).sum())) for i in range(7)])
t=[s[1] for s in S]; print('ticks',t,'total',sum(t),'press to impact',sum(t[1:4]),'impact to recover',sum(t[4:7]))
for n,I in(('run',ri),('swing',si)):
    for i,m in enumerate(I): c=Image.new('RGB',(560,560),(237,235,230)); c.paste(m,(20,45)); c.resize((1024,1024),3).save(f'{O}{n}_{i+1}.png')
