from town import *; from book import *
NM={-32:'turned left',32:'turned right'}
def T_(rows,names): return rows+[(f'{r[0]}, {NM[y]}',r[1][:1],'held',y) for y in(-32,32) for r in rows if r[0] in names]
P4=[0,.25,.5,.75]; W='10 10 10 10'
def I(key,name,what,fn,rows,solid): return dict(key=key,name=name,what=what,fn=fn,rows=rows,solid=solid,film=[r[0] for r in rows if 'turned' not in r[0]],loops={'In the wind':4,'Flying':4,'Fluttering':4,'Turning':3,'Pumping':3,'Swinging':2,'Open, in the wind':4})
def sign(k,n,what): return I(f'sign-{k}',n,what,shop_sign,[('Still',[dict(kind=k)],'held'),('Swinging',[dict(kind=k,sw=v) for v in(0,9,0,-9)],'16 12 16 12')],[12,10])
SIGNS=[sign('loaf','Baker\'s sign','bread sold here'),sign('bottle','Apothecary\'s sign','bottles and cures'),sign('axe','Smith\'s sign','arms and tools'),sign('bed','Inn sign','a bed for the night'),sign('fish','Fishmonger\'s sign','the catch'),
 I('signpost','Signpost','read it at a crossroads',signpost,T_([('Still',[dict()],'held'),('Bumped',[dict(jolt=v) for v in(1,-.7,.35,0)],'4 4 4 held')],['Still']),[16,16]),
 I('flag','Banner on a pole','red, green or plum',banner,[('Hanging',[dict(droop=1)],'held'),('Stirring',[dict(droop=.5,ph=v) for v in P4],'14 14 14 14'),('Flying',[dict(ph=v) for v in P4],W),('Green',[dict(col=1)],'held'),('Plum',[dict(col=2)],'held')],[14,14]),
 I('bunting','Bunting','strung up for a fair',bunting,[('Still',[dict(still=1)],'held'),('Fluttering',[dict(ph=v) for v in P4],W)],None),
 I('weathervane','Weather vane','a brass fish shows the wind',vane,[('Turning',[dict(a=45*i) for i in range(8)],'14 14 14 14 14 14 14 14')],[26,26]),
 I('washing','Washing line','back yards',washing,[('Still',[dict(still=1)],'held'),('In the wind',[dict(ph=v) for v in P4],'12 12 12 12')],None),
 I('notice-board','Notice board','jobs and news. A brass pin and a glow mark a new one',notice,T_([('Notices up',[dict()],'held'),('Stirred',[dict(flut=v) for v in(1,0,-.6,0)],'8 8 8 held'),('A new one',[dict(n=4,new=1)],'held'),('Cleared',[dict(n=0)],'held')],['Notices up']),[58,8])]
MARKET=[I('water-wheel','Water wheel','it turns a mill, or a machine behind the wall',water_wheel,[('Turning',[dict(a=7.5*i) for i in range(8)],'7 7 7 7 7 7 7 7'),('Jammed with a beam',[dict(stuck=1)],'held')],[84,34]),
 I('draw-well','Drawing well','turn the brass handle',draw_well,T_([('Waiting',[dict()],'held'),('Letting down',[dict(d=v,turn=90*i) for i,v in enumerate((.2,.45,.7,1),1)],'8 8 8 held'),('Winding up',[dict(d=v,turn=-90*i,full=1) for i,v in enumerate((.75,.5,.25,0),1)],'10 10 10 held'),('Full bucket',[dict(full=1)],'held')],['Waiting']),[42,42]),
 I('hand-pump','Hand pump','pull the brass knob',pump,[('Still',[dict()],'held'),('Pumping',[dict(p=v,water=w,t=i) for i,(v,w) in enumerate(((0,1),(.5,1),(1,1),(.5,1)))],'8 8 8 8'),('Bucket full',[dict(water=2)],'held')],[40,24]),
 I('market-stall','Market stall','the awning rolls down when the market opens',awning,T_([('Open',[dict()],'held'),('Open, in the wind',[dict(ph=v) for v in P4],W),('Opening up',[dict(o=v) for v in(0,.2,.45,.72,1.05,1)],'8 7 6 6 6 held'),('Shut for the night',[dict(o=0,goods=0)],'held'),('Green awning',[dict(col=1)],'held'),('Plum awning',[dict(col=2)],'held')],['Open','Shut for the night']),[96,30])]
if __name__=='__main__':
    B=dict(big=((260,250),(130,55)))
    laid=page('signs','Signs, flags and washing','# drawings. What a town hangs out in the wind. Caz stands beside them for size. Times are in sixtieths of a second.',SIGNS,**B); film('signs_moving',laid,8,W=960,H=720)
    laid=page('market','Water, wells and market stalls','# drawings. Brass is the part you touch. Caz stands beside them for size. Times are in sixtieths of a second.',MARKET,**B); film('market_moving',laid,8,W=640,H=360)
