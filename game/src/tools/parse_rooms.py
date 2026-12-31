import json,os,glob,re
FOOT=dict(house=None,tree=(.7,.6),pine=(.7,.6),bush=(.9,.7),barrel=(.8,.7),crate=(.9,.9),crates=(1.7,1),stall=(2.5,1.2),lamp=(.4,.4),well=(1.7,1.5),fountain=(3.3,3.2),bench=(1.6,.6),table=(1.8,1.1),chair=(.5,.5),longtable=None,bed=(1.3,2.2),shelf=(1.8,.6),counter=(3,.9),stove=(1.4,1),rug=0,pillar=(1,1),banner=0,statue=(1.2,1.2),fence=(1,.4),rock=(.9,.7),hulk=(7,2.6),wreckhut=(4,3.4),crane=(1.6,1.2),boat=(3.6,1.4),ship=(8,2.4),tent=(2.8,2),fire=(1.2,1.1),gear=(2.4,.5),pipe=(.6,.6),boiler=(2,1.9),console=(1.8,.8),bigchair=(1.2,1.1),rwindow=0,roundtable=(1.9,1.9),cake=(1.9,1.9),bell=(2.4,1.6),organ=(2.3,.9),conveyor=0,case=(1.3,.9),furnace=(3,1.6),cannon=(2.2,1.2),spikes=(3,1),flag=(.3,.3),sign=(.9,.3),plant=(.6,.6),books=(.6,.5),mapt=(2.6,1.5),shoes=(1.2,.4),laundry=0,foot=None,swing=0,sack=(.6,.6),flowers=0,wheat=0,grave=(.8,.4),rib=(.6,.6),plates=(1.3,1),wheel=(.8,.8),door3=(1.9,.4),bigdoor=(3.4,.5),quilt=(2,.4),rack=(1.6,.4),glowlamp=(.6,.6),waterfall=0,coral=(.9,.6),bucket=(.4,.4),log=(1.5,.5),light=0,barge=(7,2.4))
ENT='npc door trig foe chest obj piston gate lever push belt guard rest enter shop well'.split()
def ent(k,s):
    c='';
    if ' if ' in ' '+s: s,c=(' '+s).split(' if ',1); s=s.strip()
    a=[];kv={}
    for t in s.split():
        if re.match(r'^[a-z_]+=',t): q=t.split('=',1); kv[q[0]]=q[1]
        elif t=='held': kv['held']='1'
        else: a.append(t)
    return dict(t=k,a=a,kv=kv,c=c.strip())
def box(a):
    w,h=int(a[0]),int(a[1]); m=[list('#'*w)]+[list('#'+'.'*(w-2)+'#') for _ in range(h-2)]+[list('#'*w)]
    for q in a[2:]:
        c,t=q.split('='); sd,rg=t.split(':'); f,l=map(int,rg.split('-'))
        for i in range(f,l+1): y,x={'n':(0,i),'s':(h-1,i),'w':(i,0),'e':(i,w-1)}[sd]; m[y][x]=c
    return [''.join(q) for q in m]
def parse(files):
    R={}; r=None; mode=None
    for f in files:
        for ln in open(f).read().split('\n'):
            if mode=='map':
                if ln.strip()=='end': mode=None
                else: r['map'].append(ln)
                continue
            s=ln.strip()
            if not s or s.startswith('//'): continue
            if s.startswith('@@'): k=s[2:].strip(); r=dict(id=k,map=[],key={},put=[],ents=[]); R[k]=r; continue
            a=s.split(None,1); k=a[0]; v=a[1] if len(a)>1 else ''
            if k=='map': mode='map'
            elif k=='box': r['map']=box(v.split())
            elif k=='like': b=R[v]; i=r['id']; r.update({**b,'id':i,'key':dict(b['key']),'put':list(b['put']),'spots':dict(b.get('spots',{})),'ents':list(b['ents']),'map':list(b['map'])})
            elif k=='key': q=v.split(None,1); r['key'][q[0]]=q[1] if len(q)>1 else 'spot'
            elif k=='put': r['put'].append(v)
            elif k=='spot': q=v.split(); r.setdefault('spots',{})[q[0]]=[float(z) for z in q[1].split('=')[-1].split(',')]
            elif k in ENT: r['ents'].append(ent(k,v))
            else: r[k]=v
    for r in R.values():
        w=max(len(x) for x in r['map']); r['map']=[x.ljust(w) for x in r['map']]; h=len(r['map']); r['w']=w; r['h']=h; r['pos']={}; r['solid']=[]
        kind=[[' ']*w for _ in range(h)]; cells={}
        for y in range(h):
            for x in range(w):
                c=r['map'][y][x]; kind[y][x]=c
                if c in r['key'] or c.isalpha(): cells.setdefault(c,[]).append((x,y)); m=re.search(r'\bon=(\S)',r['key'].get(c,'')); kind[y][x]=m[1] if m else '.'
        r['kind']=[''.join(q) for q in kind]; E=list(r['ents'])
        def sol(n,x,y,kv):
            f=FOOT.get(n,(1,1))
            if n=='house': f=(float(kv.get('w',5)),float(kv.get('d',4)))
            if n=='longtable': f=(float(kv.get('w',8)),1.5)
            if n=='foot' or not f: return
            s=float(kv.get('s',1)); r['solid'].append([x-f[0]*s/2,y-f[1]*s/2,f[0]*s,f[1]*s])
        for e in E:
            if 'at' in e['kv']:
                q=[float(z) for z in e['kv'].pop('at').split(',')]; e['x'],e['y']=q[:2]
                if e['t'] in('door','trig','belt'): e['w'],e['h']=(q+[1,1])[2:4]
        for c,p in cells.items():
            xs=[q[0] for q in p]; ys=[q[1] for q in p]; r['pos'][c]=[(min(xs)+max(xs)+1)/2,(min(ys)+max(ys)+1)/2]
            k=r['key'].get(c,'spot').split(None,1); t=k[0]; v=k[1] if len(k)>1 else ''
            v=re.sub(r'\bon=\S\s*','',v)
            if t in('prop','well'):
                n='well' if t=='well' else v.split()[0]; kv=dict(q.split('=',1) for q in v.split() if '=' in q)
                for x,y in p:
                    X,Y=x+.5+float(kv.get('ox',0)),y+.5+float(kv.get('oy',0)); sol(n,X,Y,kv)
                    if t=='well': E.append(dict(t='well',a=[],kv={},c='',x=X,y=Y))
            elif t in ENT:
                e=ent(t,v)
                if t in('door','trig','belt'): E.append({**e,'x':min(xs),'y':min(ys),'w':max(xs)-min(xs)+1,'h':max(ys)-min(ys)+1})
                else:
                    for x,y in p: E.append({**e,'x':x+.5,'y':y+.5})
        for s in r['put']:
            a=s.split()
            if len(a)>3 and float(a[3])==0: sol(a[0],float(a[1]),float(a[2]),dict(q.split('=',1) for q in a[4:] if '=' in q))
        r['E']=E; r['pos'].update(r.get('spots',{}))
    return R
H=os.path.dirname(os.path.abspath(__file__))+'/../data/'
def load(): return parse(sorted(glob.glob(H+'rooms*.txt')))
if __name__=='__main__':
    R=load(); O={}
    for k,r in R.items(): O[k]={q:r[q] for q in r if q not in('map','key','put','ents','spots')}; O[k]['bg']=r.get('bg',k)
    O={k:o for k,o in O.items() if os.path.exists(H+'../game/art/bg/'+o['bg']+'.png')}   # places without a picture stay closed
    json.dump(O,open(H+'../game/data/rooms.json','w'),separators=(',',':')); print(len(O),'rooms')
