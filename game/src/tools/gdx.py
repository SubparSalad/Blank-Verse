#!/usr/bin/env python3
"""Expand compact one-line GDScript (code/*.gd) into plain indented GDScript (game/src/*.gd)."""
import re,sys,glob,os
KW=re.compile(r'(if|elif|else|for|while|match|static func|func)\b')
def scan(s):
    """top-level positions of ; and : (outside strings, brackets), and comment start"""
    out=[];d=0;i=0
    while i<len(s):
        c=s[i]
        if c in '"\'':
            j=i+1
            while j<len(s) and s[j]!=c: j+=2 if s[j]=='\\' else 1
            i=j+1;continue
        if c=='#': out.append((i,'#'));break
        if c in '([{': d+=1
        elif c in ')]}': d-=1
        elif d==0 and c==';': out.append((i,';'))
        elif d==0 and c==':' and s[i+1:i+2]!='=': out.append((i,':'))
        i+=1
    return out,d
def expand(line):
    ind=len(line)-len(line.lstrip('\t'));s=line.strip()
    if not s or s[0]=='#': return [line]
    marks,depth=scan(s)
    com=''
    if marks and marks[-1][1]=='#': com=s[marks[-1][0]:];s=s[:marks[-1][0]].rstrip()
    if depth!=0: return [line]
    out=[];lv=ind;stack=[];first=True
    while s:
        m=KW.match(s);marks,_=scan(s)
        head=None
        isvar=re.match(r'(var|const|signal|class|extends|@|return|static var)\b',s)
        if m or (first and not isvar):
            for p,k in marks:
                if k==';': break
                if k==':': head=p;break
        if head is not None:
            h=s[:head+1];w=m.group(1) if m else 'pat'
            if w in('else','elif') and stack:
                while stack and stack[-1][0] not in('if','elif'): stack.pop()
                if not stack: raise SystemExit('dangling else: '+line)
                lv=stack.pop()[1]
            out.append('\t'*lv+h);stack.append((w,lv));lv+=1;s=s[head+1:].strip()
        else:
            p=next((p for p,k in marks if k==';'),None)
            st=s if p is None else s[:p]
            st=st.strip();st=re.sub(r'^((?:static )?var \w+)\s*:=',r'\1 =',st)
            if st: out.append('\t'*lv+st)
            s='' if p is None else s[p+1:].strip()
        first=False
    if com: out[0]+='  '+com
    return out
src=sys.argv[1];dst=sys.argv[2];os.makedirs(dst,exist_ok=True)
for f in sorted(glob.glob(src+'/*.gd')):
    o=[];tri=False
    for ln in open(f).read().split('\n'):
        q=ln.count('"""')
        if tri or q%2: o.append(ln); tri^=bool(q%2); continue
        o+=expand(ln)
    open(os.path.join(dst,os.path.basename(f)),'w').write('\n'.join(o))
