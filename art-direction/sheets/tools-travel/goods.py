"""Cargo shared by the ferry and the carts: crates, barrels, sacks. n is a tk.N frame; c is the point under the middle of the thing."""
from tk import *
CRATE=Mat('2a1a10 4a3018 6c4a26 8f6a38 b28c50 d0b070',bias=.06); CRATEF=CRATE.w(bias=.16)
STAVE=Mat('22120c 40241a 5e3822 7c5030 9a6c42 bc8e5c',bias=.10); HEADM=STAVE.w(bias=.2)
SACK=Mat('3c2c1e 5e482e 806640 a28656 c0a670 dcc690',bias=.10); SACK2=Mat('362a22 54433a 746052 94806c b4a288 d2c2a6',bias=.08)
HOOP=Mat('16161c 2a2a31 403f44 5a5756 7a736c 9c948a',gloss=.25,bias=.05)
def crate(n,c,s=(13,12,12),turn=0):
    m=n.at(c,ry(turn)); w,h,d=s
    m.box((0,h,0),(w,h,d),.8,boards(CRATE,6,1,0,999,nails=False),g=m.grp())
    for x in (-w,w):
        for z in (-d,d): m.box((x,h,z),(1.7,h+.4,1.7),.4,CRATEF)
    for y in (1.4,2*h-1):
        for z in (-d,d): m.box((0,y,z),(w+.6,1.6,1.4),.4,CRATEF)
        for x in (-w,w): m.box((x,y,0),(1.4,1.6,d+.6),.4,CRATEF)
    m.cone((-w+2,3,d+.9),(w-2,2*h-3,d+.9),1.2,1.2,CRATEF)
def barrel(n,c,r=12.,h=28.,lie=False,turn=0):
    """standing on c, or lying with its axis toward the viewer and c under it; turn: how far it has rolled, in degrees"""
    m=n.at(A(*c)+A(0,r,0),rz(turn)@rx(90)).at((0,-h/2,0)) if lie else n.at(c)
    o=m.o; R=m.R
    staves=STAVE.w(lambda l,q,nn:l+np.where(((np.arctan2(q[:,2],q[:,0])*13/6.283+40)%1)<.14,-.2,0)+grain(q[:,1],np.arctan2(q[:,2],q[:,0])*14,5)*.2)
    g=m.grp(); K=11
    for i in range(K):
        u=i/(K-1); m.ring((0,1.5+u*(h-3),0),(0,1,0),r*(.80+.20*math.sin(u*math.pi))-1.3,2.0,staves,k=1.0,g=g)
    m.disc((0,h/2,0),(0,1,0),r*.62,h/2-1.6,staves,g=g)
    for u in (.10,.30,.70,.90): m.ring((0,1.5+u*(h-3),0),(0,1,0),r*(.80+.20*math.sin(u*math.pi))+.35,1.1,HOOP.w(bias=-.04))
    for y in (1.0,h-1.0):
        m.disc((0,y,0),(0,1,0),r*.74,.9,HEADM.w(lambda l,q,nn:l+np.where((np.abs(q[:,0]-3.5)<.6)|(np.abs(q[:,0]+3.5)<.6),-.18,0)))
def sack(n,c,s=1.,turn=0,m=SACK):
    f=n.at(c,ry(turn)); cl=m.w(lambda l,q,nn:l+(noise(q*.55,1.,3)-.5)*.14); g=f.grp()
    f.ell((0,9*s,0),(11*s,10*s,9*s),cl,k=3,g=g); f.ell((0,3.5*s,0),(12.5*s,4.4*s,10*s),cl,k=3,g=g); f.ell((.5*s,18*s,0),(6.5*s,6*s,5.5*s),cl,k=3,g=g)
    f.ring((.8*s,23*s,0),(.08,1,0),2.9*s,1.1,ROPE); f.ell((1.3*s,26*s,0),(4.4*s,2.6*s,3.4*s),cl,k=1)
