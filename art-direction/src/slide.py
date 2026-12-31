import sys; sys.path.insert(0,'scratch/w/src'); import move as M
S=M.script(112/M.SC,326/M.SC); tot={}
for i in range(1,len(S)):
    a,b=S[i-1],S[i]
    if a['flip']!=b['flip']: print(i,'turn'); continue
    for n in('nf','ff'):
        A,B=a['q'][n],b['q'][n]; dx=(B[0]-A[0])*M.SC
        if A[1]>-5 and B[1]>-5 and abs(dx)>.35: tot.setdefault(n,[]).append((i,round(dx,1),round(B[2])))
for n,v in tot.items(): print(n,len(v),v)
r=[i for i,e in enumerate(S) if 'run' in e]; print('run',r[0],r[-1],'att',[i for i,e in enumerate(S) if 'att' in e][0])
