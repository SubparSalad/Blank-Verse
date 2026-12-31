import numpy as np
from synth import *
import synth
def tt(s):return np.arange(int(s*SR))/SR
def ns(n):return synth.rng.normal(0,1,n)
def sw(t,f0,f1,k=1):return np.sin(TAU*np.cumsum(f0+(f1-f0)*np.minimum(1,t/t[-1])**k)/SR)
def seq(ins,L,g=.5,tail=.6):
    N=int((max(a+b for a,b,_ in L)+tail)*SR);y=np.zeros(N)
    for a,b,m in L:x=note(ins,m,int(b*SR));i=int(a*SR);x=x[:N-i];y[i:i+len(x)]+=x*g
    return y
def make(A):
    X={};d=lambda t,k:np.exp(-t/k)
    t=tt(.07);X['cur']=np.sin(TAU*900*t)*d(t,.012)*.35+hp(ns(len(t)),4000)*d(t,.006)*.12
    X['ok']=seq('mar',[(0,.05,79),(.05,.1,84)],.55,.15);X['no']=seq('mar',[(0,.05,67),(.06,.1,62)],.5,.15)
    t=tt(.035);X['blip']=np.sin(TAU*620*t)*d(t,.012)*.3
    X['emo']=seq('pizz',[(0,.08,76),(.07,.1,83)],.7,.15);X['skip']=lp(ns(int(.12*SR)),3000)*d(tt(.12),.03)*.6
    t=tt(.25);X['swish']=hp(lp(ns(len(t)),5200),900)*np.sin(np.pi*t/.25)**2*np.exp(-t/.12)*1.3
    t=tt(.22);X['hit']=np.tanh(2*(lp(ns(len(t)),2600)*d(t,.03)+np.sin(TAU*150*t)*d(t,.04)))*.75
    t=tt(.45);X['hitbig']=np.tanh(2.4*(lp(ns(len(t)),1900)*d(t,.07)+sw(t,160,45)*d(t,.12)))*.85
    met=lambda t,f,k:sum(np.sin(TAU*f*q*t)*d(t,k/(1+i*.5)) for i,q in enumerate((1,1.51,2.27,3.13,4.41,5.93)))
    t=tt(.4);X['clank']=met(t,620,.1)*.22+hp(ns(len(t)),3000)*d(t,.01)*.4;t=tt(.7);X['clash']=met(t,830,.22)*.2+hp(ns(len(t)),4000)*d(t,.03)*.5
    t=tt(.25);X['guard']=met(t,340,.05)*.25+lp(ns(len(t)),1500)*d(t,.03)*.6
    t=tt(.8);X['parry']=met(t,1240,.3)*.2+np.sin(TAU*2480*t)*d(t,.3)*.15
    t=tt(1.1);X['hold']=np.tanh(sw(t,900,110,.5)*d(t,.35)*.5+met(t,220,.6)*.12+lp(ns(len(t)),900)*d(t,.15)*.5);
    t=tt(1.2);e=np.minimum(1,t/.05);X['letgo']=np.tanh(1.6*(lp(ns(len(t)),2400)*d(t,.2)*e+sw(t,70,38)*d(t,.4)+met(t,440,.4)*.1*e))*.9
    X['bond']=seq('cel',[(0,.2,74),(.12,.2,78),(.24,.2,81),(.36,.5,86)],.6,.9);X['good']=seq('cel',[(0,.1,79),(.1,.3,86)],.6,.6)
    X['heal']=seq('harp',[(i*.05,.3,72+q) for i,q in enumerate((0,4,7,12,16,19))],.7,.7);X['save']=seq('mar',[(0,.1,67),(.1,.1,71),(.2,.1,74),(.32,.3,79)],.6,.5)
    X['coin']=seq('cel',[(0,.05,95),(.06,.2,100)],.45,.35);X['chest']=seq('pizz',[(0,.1,62),(.08,.1,66),(.16,.1,69),(.24,.2,74)],.9,.4)
    X['card']=np.r_[hp(ns(int(.09*SR)),1800)*np.linspace(0,.5,int(.09*SR)),np.zeros(100)]+0;X['hum']=seq('hum',[(0,.5,57),(.5,.8,62)],.8,.4)
    t=tt(.3);X['lid']=met(t,1800,.06)*.12+met(np.maximum(0,t-.08),1500,.05)*.14*(t>.08)
    t=tt(.5);X['door']=lp(ns(len(t)),700)*(d(t,.05)+.9*(t>.2)*np.exp(-np.abs(t-.2)/.05))*.9
    t=tt(.4);X['push']=lp(ns(len(t)),420)*np.sin(np.pi*t/.4)*2.2;t=tt(.9);X['gate']=lp(ns(len(t)),600)*(t/.9)*1.2*(t<.75)+(t>.75)*met(np.maximum(0,t-.75),180,.1)*.4
    t=tt(.4);X['lever']=met(t,520,.04)*.25+(t>.14)*met(np.maximum(0,t-.14),300,.08)*.4;t=tt(.06);X['tick']=met(t,2100,.012)*.2;X['touch']=X['cur']*1.2
    t=tt(.6);X['fl']=np.sin(TAU*np.cumsum(300+900*(t/.6)**2)/SR)*np.sin(np.pi*t/.6)*.3+hp(lp(ns(len(t)),6000),1500)*np.sin(np.pi*t/.6)**2*.5
    X['chant']=seq('choir',[(0,.7,57),(0,.7,64),(.1,.6,69)],.5,.5);t=tt(.4);X['shot']=hp(ns(len(t)),1200)*d(t,.03)*.7+sw(t,1400,300)*d(t,.09)*.4
    t=tt(.6);X['stone']=np.tanh(3*lp(ns(len(t)),500)*(d(t,.09)+.5*(t>.12)*np.exp(-(t-.12)/.08)))*.8;t=tt(.7);X['whistle']=np.sin(TAU*np.cumsum(1500+500*np.sin(np.pi*t/.7)+30*np.sin(TAU*20*t))/SR)*np.sin(np.pi*t/.7)**.5*.3
    t=tt(1.);X['smoke']=lp(ns(len(t)),1600)*np.sin(np.pi*t)**2*.9;X['fire']=np.tanh(2*lp(ns(len(t)),1300)*d(t,.3)*(1+.6*np.sin(TAU*17*t)))*.8;X['frost']=seq('cel',[(i*.04,.1,98-i*2-(i%3)) for i in range(9)],.35,.6)+0
    X['storm']=np.tanh(3*lp(ns(len(t)),2600)*d(t,.08)+3*lp(ns(len(t)),260)*d(t,.4))*.85;X['bell']=seq('bell',[(0,1.2,55)],1.1,1.2)
    t=tt(.7);X['fell']=sw(t,500,60)*d(t,.25)*.5+lp(ns(len(t)),900)*d(t,.2)*.6;X['down']=seq('brass',[(0,.18,57),(.18,.18,55),(.36,.5,50)],.5,.4)
    X['drum']=seq('mar',[(0,.05,36)],.01,.35);x=drum('T');X['drum'][:len(x)]+=x[:len(X['drum'])]
    t=tt(.2);X['jump']=sw(t,240,620)*np.sin(np.pi*t/.2)*.35;t=tt(.6);X['stomp']=np.tanh(3*(sw(t,90,30)*d(t,.15)+lp(ns(len(t)),700)*d(t,.1)))*.95
    t=tt(1.2);X['alarm']=np.sign(np.sin(TAU*np.where((t*4).astype(int)%2,660,495)*t))*.16;X['alarm']=lp(X['alarm'],2500)
    t=tt(.12);X['step']=lp(ns(len(t)),900)*d(t,.018)*1.1;t=tt(.22);X['land']=np.tanh(2*(lp(ns(len(t)),600)*d(t,.04)+sw(t,130,55)*d(t,.05)))*.7;t=tt(.35);X['warn']=met(t,1480,.09)*.16+np.sin(TAU*2217*t)*d(t,.12)*.12
    for n,y in X.items():
        if A and not('sfx' in A or n in A):continue
        y=np.asarray(y,float);k=min(200,len(y)//4);y[-k:]*=np.linspace(1,0,k);save('s_'+n,np.clip(y,-.97,.97),2)
    print(len(X),'effects')
