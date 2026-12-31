"""Everyone of one place in a row, 3x: python3 lineup.py out.png "Title" slug:row:frame ..."""
import sys,json; from PIL import Image,ImageDraw,ImageFont
T=lambda n:ImageFont.truetype('scratch/w/sk/alegreya-sc800.ttf',n); R_='scratch/w/out/sheets/'
def line(out,title,items,k=3,per=8):
    C=[]
    for it in items:
        s,r,f=it.split(':'); j=json.load(open(R_+s+'/grid.json')); row=[x for x in j['rows'] if x['name'].startswith(r)][0]['row']; a=Image.open(R_+s+'/grid.png').crop((int(f)*160,row*152,int(f)*160+160,row*152+152)); b=a.getbbox(); C.append((j['name'],a.crop((b[0],b[1],b[2],150)).resize(((b[2]-b[0])*k,(150-b[1])*k),0)))
    rows=[C[i:i+per] for i in range(0,len(C),per)]; W=1960; H=92+sum(max(a.height for _,a in r)+78 for r in rows)+10; L=Image.new('RGB',(W,H),(240,230,206)); d=ImageDraw.Draw(L); d.text((40,16),title,font=T(52),fill=(67,38,31)); y=92
    for r in rows:
        h=max(a.height for _,a in r); gap=(W-80-sum(a.width for _,a in r))/max(1,len(r)); x=40+gap/2
        for n,a in r: L.paste(a,(int(x),y+h-a.height),a); tw=d.textlength(n,font=T(28)); d.text((x+a.width/2-tw/2,y+h+10),n,font=T(28),fill=(67,38,31)); x+=a.width+gap
        y+=h+78
    L.save(out); print(L.size)
if __name__=='__main__': line(sys.argv[1],sys.argv[2],sys.argv[3:])
