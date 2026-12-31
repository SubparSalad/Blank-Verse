import json,re,os,glob,sys
import numpy as np
from PIL import Image
SH='art-direction/sheets/'; OUT='scratch/ui/app/img/'
HERO={'caz':'caz','sev':'severine','zen':'zenobia','bri':'briska','eva':'evariste','tor':'torquil'}
WANT={'ready':r'^Ready','wait':r'^Waiting','run':r'^Run','a1':r'^Attack 1','a2':r'^Attack 2','a3':r'^Attack 3','hold':r'hold a foe|^Hold a foe','item':r'^Use an item','hit':r'^Hit, high','guard':r'^Guard','win':r'^Victory','down':r'^Stand down','side':r'^Stand side','half':r'half turned$','walk':r'^Walk side','talk':r'^Talk','sit':r'^Sit','laugh':r'^Laugh','think':r'^Think','nod':r'^Nod','wow':r'^Surprise','sleep':r'^Sleep'}
EXTRA={'caz':{'f1':'Hullsplitter','f2':'Bring Them Home','go':'^Let Go'},'sev':{'f1':'Good Posture','f2':'Close Ranks','go':'^Let Go'},'zen':{'f1':'Flourish, a verse','f2':'Sixty-Four'},'bri':{'f1':'Both Pockets','f2':'Family Argument','go':'^Let Go'},'eva':{'f1':'Flourish, a wall','f2':'Bend Your'},'tor':{'f1':'Flourish, forgive','f2':'Letters'}}
def times(s,n):
    t=[int(x) for x in re.findall(r'\d+',str(s))]
    if len(t)<n: t=(t or [30])+[ (t or [30])[-1] ]*(n-len(t or [30]))
    return t[:n]
def pack(key,rows,cell,foot):
    # rows: {name:[(path)...],times}
    ims={k:[Image.open(p).convert('RGBA') for p in v[0]] for k,v in rows.items()}
    bb=None
    for v in ims.values():
        for a in v:
            b=a.getbbox()
            if b: bb=b if bb is None else (min(bb[0],b[0]),min(bb[1],b[1]),max(bb[2],b[2]),max(bb[3],b[3]))
    w,h=bb[2]-bb[0],bb[3]-bb[1]
    # shelf pack, frames of a row side by side; rows wrap at ~1800
    maxw=max(1,1920//w); idx={}; slots=[]
    for k,v in ims.items():
        idx[k]={'i':len(slots),'t':rows[k][1]}; slots+=v
        idx[k]['n']=len(v)
    cols=min(maxw,len(slots)); r=(len(slots)+cols-1)//cols
    im=Image.new('RGBA',(cols*w,r*h))
    for i,a in enumerate(slots): im.paste(a.crop(bb),((i%cols)*w,(i//cols)*h))
    q=im.quantize(255,method=Image.Quantize.FASTOCTREE,dither=0) 
    # keep hard alpha
    n=len(im.getcolors(1<<24) or []) 
    im.save(OUT+key+'.png',optimize=True) if n>255 else q.save(OUT+key+'.png',optimize=True)
    print(key,im.size,n,os.path.getsize(OUT+key+'.png')//1024,'KB')
    return {'w':w,'h':h,'fx':foot[0]-bb[0],'fy':foot[1]-bb[1],'c':cols,'r':idx}
M={}
for k,f in HERO.items():
    d=json.load(open(SH+f+'/grid.json')); rows={}
    pats=dict(WANT); pats.update(EXTRA[k])
    for name,p in pats.items():
        for r in d['rows']:
            if re.search(p,r['name']):
                fs=sorted(glob.glob(SH+f+'/frames/%02d_*.png'%(r['row']+1)),key=lambda q:int(re.search(r'_(\d+)\.png$',q).group(1)))
                if fs: rows[name]=(fs,times(r['times'],len(fs))); break
    for s in (2,3):
        g=SH+f+f'/style-{s}/'; dd=json.load(open(g+'grid.json'))
        for r in dd['rows']:
            if r['name'].startswith('Ready'):
                fs=sorted(glob.glob(g+'frames/%02d_*.png'%(r['row']+1)),key=lambda q:int(re.search(r'_(\d+)\.png$',q).group(1)))
                if fs: rows[f's{s}']=(fs,times(r['times'],len(fs)))
    miss=[n for n in pats if n not in rows]; print(k,'missing',miss, 'styles',[n for n in rows if n in('s2','s3')])
    M[k]=pack(k,rows,d['cell'],d['foot'])
def folk(key,f,pat):
    j=glob.glob(SH+f+'/grid.json')+glob.glob(SH+f+f'/{f}.json'); d=json.load(open(j[0]))
    ps=sorted(glob.glob(SH+f+'/frames/*.png')); rows={}
    for n,p in pat.items():
        fs=[q for q in ps if re.search(p,os.path.basename(q))]
        fs.sort(key=lambda q:int(re.search(r'_(\d+)\.png$',q).group(1)))
        rn=[r for r in d.get('rows',[]) if re.search(p, re.sub(r'[^a-z0-9]+','_',('_'+str(r.get('name','')).lower()+'_')))] if isinstance(d.get('rows'),list) else []
        t=times(rn[0].get('times',rn[0].get('ticks','10')) if rn else '12',len(fs)) ; rows[n]=(fs,t)
    a=Image.open(ps[0]); foot=d.get('foot') or d.get('anchor') or [a.width//2,a.height-14]
    print(f,{k:d[k] for k in d if k!='rows'} if len(str(d))<9000 else list(d)[:8]); M[key]=pack(key,rows,None,foot)
folk('anchor','anchorman',{'ready':'_idle_','run':'_run_','warn':'_warning_1_','a1':'_attack_1_','hit':'_hit_','held':'_held','out':'_defeated_','stag':'_staggered_'})
folk('crab','tide-crab',{'ready':'_idle_','warn':'_warning_1_','a1':'_attack_1_','hit':'_hit_','held':'_held','out':'_defeated_','stag':'_staggered_'})
folk('shop','merchant',{'down':'_stand_down_','side':'_stand_side','talk':'_talk_','wares':'_sets_out','special':'_this_ones','coins':'_counts','deal':'_deal','laugh':'_laugh'})
folk('salt','old-salt',{'down':'_stand_down_','side':'_stand_side','talk':'_talk_','laugh':'_laugh'})
folk('pottle','pottle',{'down':'_stand_down_','side':'_stand_side','hop':'_happy_hop','walk':'_walk_side','sit':'_sit_','sleep':'_sleep'})
d=json.load(open(SH+'effects/hits/grid.json')); rows={}
for n,i in {'light':0,'heavy':1,'last':2,'cut':3,'thrust':4}.items():
    r=d['rows'][i]; rows[n]=([SH+'effects/hits/frames/'+q for q in r['frames']],times(r['times'],len(r['frames'])))
M['fx']=pack('fx',rows,None,d['anchor'])
json.dump(M,open('scratch/ui/build/atlas.json','w'))
for b,n in (('bgtown','town'),('bgstrand','strand')):
    Image.open(f'art-direction/source-art/{b}.png').convert('RGB').save(OUT+n+'.jpg',quality=88,optimize=True)
