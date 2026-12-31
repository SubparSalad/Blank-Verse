import sys; from cast import *
NB=[T_.B,A_.B,F_.B,D_.B,K_.B,H_.B]
def go(f,ps,cols,k=3,**kw):
    ims=[]
    for p in ps: WARN[:]=['']; ims.append(shoot(f if not isinstance(f,list) else f[len(ims)],(f if not isinstance(f,list) else f[len(ims)]).face,p)); print(len(ims)-1,WARN[1:],end=' '); a=ims[-1][...,3]>0; ys,xs=np.nonzero(a); print('x',xs.min()-84,xs.max()-84,'top',148-ys.min())
    view(ims,cols,k,**kw); return ims
if __name__=='__main__':
    F=[f for _,f in SIX]
    if sys.argv[1]=='all': go(F,[f.ready for f in F],3,3)
    elif sys.argv[1]=='turns':
        ps=[];fs=[]
        for n,f in enumerate(F):
            P=dict(yaw=90,pel=(0,NB[n].stand-.6,0),lean=2,fR=(-5.6,6.6,0),fL=(5.6,6.6,0),tR=14,tL=-14,hR=(-17,NB[n].stand-1,4),hL=(17,NB[n].stand-1,4),eR=(-1,-.1,-.5),eL=(1,-.1,-.5),wind=(0,0,0))
            for y in(90,45,0,-45,-90): ps.append(turn(P,y)); fs.append(f)
        go(fs,ps,10,3,crop=(52,28,116,156))
    elif sys.argv[1]=='pick': n=[int(c) for c in sys.argv[2]]; go([F[i] for i in n],[F[i].ready for i in n],len(n),5,crop=(24,14,170,156))
    elif sys.argv[1]=='turn': n=int(sys.argv[2]); f=F[n]; P=dict(yaw=90,pel=(0,NB[n].stand-.6,0),lean=2,fR=(-5.6,6.4,0),fL=(5.6,6.4,0),tR=14,tL=-14,hR=(-17,NB[n].stand-2,4),hL=(17,NB[n].stand-2,4),eR=(-1,-.1,-.5),eL=(1,-.1,-.5),wind=(0,0,0)); go(f,[turn(P,y) for y in(90,45,0,-45,-90)],5,4,crop=(44,20,124,156))
    else:
        f=globals()[sys.argv[1]]; go(f,[f.ready],1,5)
