import sys; sys.path.insert(0,'scratch/w/src'); import move as M, numpy as np
S=M.script(112/M.SC,326/M.SC); R=[]
for i,e in enumerate(S):
    ls=M.layers(e['q'],e['cape'],e['hair'],e['order']); L={n:k for n,k,*_ in reversed(ls) if k is not None}; legs=[k for n,k,*_ in ls if n=='leg']; g=lambda p:(e['mx']-p[0] if e['flip'] else p[0],p[1])
    R.append([g(p) for p in (e['q']['P'],legs[0][1],legs[1][1],legs[0][2],legs[1][2],L['arm'][1],L['garm'][1],L['arm'][3],L['garm'][3],L['head'][1],L['cape'][3])])
R=np.array(R)*M.SC; a=np.hypot(*np.moveaxis(np.diff(R,2,axis=0),-1,0)); fl=[i for i in range(1,len(S)) if S[i]['flip']!=S[i-1]['flip']]
for f in fl: a[f-2:f]=0
for j,n in enumerate(['hips','far knee','near knee','far ankle','near ankle','elbow','far elbow','hand','fist','head','cape tip']): o=np.argsort(-a[:,j])[:7]; print(n,[(int(i+1),round(float(a[i,j]),1)) for i in o])
