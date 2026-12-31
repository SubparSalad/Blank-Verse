"""Sketch sheets: Caz (tidied), townspeople, Severine and the Crane."""
import sys; sys.path.insert(0,'scratch/w/src'); from sketchsheet import *
CR=(240,230,206); INK=(67,38,31)
def clean(im):
    """keep the main figure, drop small detached scraps"""
    a=np.asarray(im).copy(); l,n=nd.label(a[...,3]>100,np.ones((3,3))); z=nd.sum(np.ones_like(l),l,range(1,n+1)); k=np.isin(l,[i+1 for i,v in enumerate(z) if v>=z.max()*.03]); a[...,3]=np.where(k,a[...,3],0); return Image.fromarray(a).crop(Image.fromarray(a).getbbox())
def sil(s,k): q=Image.new('RGBA',s.size,(66,44,60,255)); q.putalpha(s.getchannel('A')); return q.resize((max(1,round(s.width*k)),max(1,round(s.height*k))),Image.LANCZOS)
def head(size,t,sub,col):
    S=Image.new('RGB',size,CR); d=ImageDraw.Draw(S); d.text((60,30),t,font=T(54),fill=col); d.text((62,96),sub,font=B(26),fill=(90,62,48)); return S,d
def put(S,d,s,x,y,n,note='',k=.26,off=0):
    d.ellipse((x-s.width*.42,y-13,x+s.width*.42,y+15),fill=(222,208,176)); S.paste(s,(x-s.width//2+off,y-s.height),s)
    q=sil(s,k); w=max(d.textlength(n,font=T(32)),d.textlength(note,font=B(23))); X0=round(x-(w+18+q.width)/2); S.paste(q,(X0,y+112-q.height),q)
    d.text((X0+q.width+18,y+40),n,font=T(32),fill=INK); d.text((X0+q.width+18,y+78),note,font=B(23),fill=(90,62,48))
if __name__=='__main__':
    ch,rn,cb=pieces('cazchop'),pieces('cazrun'),pieces('cazb'); m=lambda c,f=1.36:crisp(clean(c).resize([round(v*f) for v in clean(c).size],Image.LANCZOS),2)
    X=[('Ready','weight low, axe behind',m(cb[0],1)),('Wind-up','the axe goes back',m(ch[1])),('Drawn back','held, so you see it coming',m(ch[2])),('Strike','all weight forward',m(ch[4])),('Impact','held on the hit',m(cb[1],1)),('Recover','back to ready',m(ch[6])),('Run, reaching','long front leg',m(rn[0])),('Run, pushing off','knee up, off the ground',m(rn[7]))]
    S,d=head((1920,1240),'Caz: a few bold poses','Sketch sheet. Picked from drawings we already have. The small dark shape shows whether each pose reads on its own.',(150,46,38))
    for j,(n,t,s) in enumerate(X): print(n,s.size); put(S,d,s,60+(j%4)*455+215,(545 if j<4 else 1080),n,t)
    S.save(O+'caz_poses.png')
    tw=pieces('town'); print([c.size for c in tw]); 
    N=[('Baker','“You could build with them, and we did.”'),('Old man','has an opinion about it'),('Girl','never walks if she can run'),('Yardhand','seen from behind, on purpose'),('Fisherman','“It isn’t superstition. It’s manners.”'),('Guard','on since midnight')]
    L=[crisp(clean(c),3) for c in tw]; print([s.size for s in L])
    S,d=head((1920,1530),'Townspeople','Sketch sheet. Six drawings we already have, matched to parts in the script. Each has its own outline and one clear mood.',(60,92,66))
    for j,((n,t),s) in enumerate(zip(N,L)): put(S,d,s,340+(j%3)*620,(660 if j<3 else 1370),n,t,.17)
    S.save(O+'townspeople.png')
    sv,cr=pieces('sevb'),pieces('crane'); S,d=head((1920,1150),'Severine, and the first boss','Sketch sheet. Drawings we already have. The Crane is not to scale beside her.',(38,62,120))
    a,b,g=crisp(clean(sv[0]),2),crisp(clean(sv[1]),2),clean(cr[0]); g=g.resize((round(g.width*820/g.height),820),Image.LANCZOS)
    put(S,d,a,260,560,'Severine, ready','straight back, long spear'); put(S,d,b,690,980,'Severine, lunge','one correct, very long step')
    put(S,d,g,1420,985,'The Crane','a wrecked harbour crane that gets up and walks',.13); S.save(O+'severine_crane.png'); print(a.size,b.size,g.size,[c.size for c in sv])
