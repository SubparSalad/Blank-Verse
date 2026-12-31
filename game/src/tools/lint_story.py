# Checks the story text: jumps, commands, looks, poses, sounds, music, fights, line length and words we never use.
import re,sys,glob,os,json
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));D=open(B+'/code/data.gd').read();S=open(B+'/code/story.gd').read()
looks=set(json.load(open(B+'/data/looks.json')));snd={f[:-4] for f in os.listdir(B+'/game/snd')}
cast=set(re.findall(r'"([A-Z0-9?]+)": \["[^"]*", "[a-z]*"',D));cmds=set(re.findall(r'"([a-z]+)"',"\n".join(l for l in S.split('\n') if re.match(r'\t\t"[a-z]+"',l) for l in [l.split(':')[0]])))
foes=set(re.findall(r'^\t"([a-z]+)": \{"name": "[^"]*", "look"',D,re.M))
ban=re.compile(r'swordian|\bartes?\b|\bTP\b|materia\b|limit break|chocobo|moogle|dragon gene|einherjar|deathblow|heraldry|symbology|playstation|sony|namco|\btales of\b|sorcerer|killer move|private action',re.I)
prev='';lab={};jump=[];spots={};err=[];n=0;room='?'
for f in sorted(glob.glob(B+'/data/story*.txt'))+[B+'/data/asides.txt',B+'/data/errands.txt']:
  for i,l in enumerate(open(f),1):
    l=l.strip();w=f'{os.path.basename(f)}:{i}'
    if not l or l.startswith('//'): continue
    if ban.search(l): err.append(f'{w} banned word: {l}')
    if '—' in l and not re.search(r'—(["”]|$)|: —|“—|— ',l) : pass
    if l.startswith('== '):
      k=l[3:].split(' if ')[0].strip(); k2=k+('' )
      if k in lab: err.append(f'{w} label twice {k}')
      lab[k]=w;continue
    if l.startswith('@'):
      c=l[1:].split()
      if c[0] not in cmds: err.append(f'{w} unknown command {c[0]}')
      if c[0] in('goto','call'): jump.append((c[1],w))
      if '->' in l: jump+= [(t.strip(),w) for t in re.findall(r'->\s*([\w:-]+)',l)]
      if c[0]=='sfx' and 's_'+c[1] not in snd: err.append(f'{w} no sound {c[1]}')
      if c[0]=='music' and c[1]!='-' and 'm_'+c[1] not in snd: err.append(f'{w} no music {c[1]}')
      if c[0]=='battle': err+= [f'{w} no foe {x}' for x in c[1].split(',') if x not in foes]
      if c[0]=='room': room=c[1]
      for x in c[1:]:
        if x.startswith(':'): spots.setdefault(room,set()).add(x[1:])
      continue
    n+=1
    t=l[2:] if l.startswith('> ') else None
    if t is None:
      m=re.match(r'^([^:]+?)(/\w+)?: (.*)$',l)
      if not m: err.append(f'{w} cannot read: {l}');continue
      who,t=m[1],m[3]
      if '=' in who:
        k=who.split('=')[1]
        if k and k not in looks: err.append(f'{w} no look {k}')
      elif who not in cast: err.append(f'{w} not in the cast: {who}')
    if len(t)>250: err.append(f'{w} long ({len(t)})')
for k,w in jump:
  if k not in lab and k not in('-','end'): err.append(f'{w} jump to nowhere: {k}')
# who is on stage: every actor a scene moves must have been put there, or live in some place
sys.path.insert(0,B+'/tools');import parse_rooms as P
R=P.load();live={e['a'][0] for r in R.values() for e in r['E'] if e['t']=='npc'}|{'me','-','pottle'}
for f in sorted(glob.glob(B+'/data/story*.txt')):
  on=set();here=None
  for i,l in enumerate(open(f),1):
    c=l.strip()[1:].split() if l.startswith('@') else []
    if l.startswith('== '): 
      if not prev.startswith('@goto'): on=set();here=None
    if l.strip() and not l.startswith('=='): prev=l
    if not c: continue
    if c[0]=='room':
      on=set();here=c[1]
      if here not in R: err.append(f'{os.path.basename(f)}:{i} no place {here}')
    if c[0]=='put': on.add(c[1])
    if c[0] in('walk','run','pose','dir','emo','hop') and c[1] not in on|live: err.append(f'{os.path.basename(f)}:{i} not on stage: {c[1]}')
    if here in R:
      for x in c[1:]:
        if x[0]==':' and x[1:] not in R[here]['pos']: err.append(f'{os.path.basename(f)}:{i} {here} has no spot {x}')
print('\n'.join(err) or 'no faults');print(n,'lines,',len(lab),'labels')
if '-s' in sys.argv: [print(r,' '.join(sorted(v))) for r,v in spots.items()]
