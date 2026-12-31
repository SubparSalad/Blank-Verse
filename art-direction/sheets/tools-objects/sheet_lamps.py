from lamps import *; from book import *
def L4(**k): return [dict(t=i,**k) for i in range(4)]
F='7 7 7 7'
def I(key,name,what,fn,rows,solid,film=None): return dict(key=key,name=name,what=what,fn=fn,rows=rows,solid=solid,film=film or [r[0] for r in rows],loops={'Burning':3,'Lit and swaying':2,'Ringing':2,'Swinging':2,'Stirred by the wind':2})
def lamp_rows(extra): return [('Out',[dict(lit=0)],'held'),('Catching',[dict(lit=.5),dict(lit=0),dict(lit=.5),dict(lit=1)],'5 4 6 held'),('Burning',[dict()],'held')]+extra
sw=lambda a: [dict(sway=v) for v in(0,a,0,-a)]
def fires(): return [('Cold',[dict(lit=0)],'held'),('Catching',L4(lit=.5),'6 6 6 6'),('Burning',L4(),F)]
ITEMS=[I('lamp-street','Street lamp','streets and squares',street,lamp_rows([]),[18,18]),
 I('lamp-wall','Wall lantern','beside a door or along a passage',wall,lamp_rows([('Stirred by the wind',sw(9),'14 10 14 10')]),None),
 I('lamp-hanging','Hanging lantern','under a beam; hang it at any height',hanging,lamp_rows([('Swinging',sw(11),'14 10 14 10')]),None),
 I('torch','Torch','old stone places',torch,fires(),None),
 I('brazier','Brazier','gates, camps and halls',brazier,fires(),[34,34]),
 I('candle','Candle','tables and sills',candle,[('Out',[dict(lit=0)],'held'),('Burning',L4(),F)],None),
 I('lamp-string','String of lamps','festivals and market nights',string,[('Dark',[dict(lit=0)],'held'),('Lit and swaying',L4(),'18 18 18 18')],None),
 I('bell-desk','Desk bell','ring for the innkeeper',desk_bell,[('Waiting',[dict()],'held'),('Struck',[dict(press=1),dict(press=.3,ring=.9),dict(ring=-.9),dict(ring=.5),dict()],'6 4 4 4 held')],None),
 I('bell-great','Great bell','pull the red rope. A cracked one has turned green and lost it',great_bell,[('Still',[dict()],'held'),('Ringing',[dict(swing=v) for v in(8,20,8,-8,-20,-8)],'8 6 8 8 6 8'),('Cracked and silent',[dict(cracked=1)],'held')],[66,18])]
pick=lambda: [('Lying there',[dict()],'held'),('Glinting',[dict(g=v) for v in(0,.55,1,.55,0)],'40 4 6 4 40')]
def pk(key,name,fn,what='pick it up',extra=()): return I(key,name,what,fn,pick()+list(extra),None,['Glinting'])
POST=[I('post-box','Post box','drop a letter in the brass mouth. The red flag stands up when there is post for you',post_box,
   [('Waiting',[dict()],'held'),('A letter goes in',[dict(jolt=.8),dict(jolt=-.8),dict(jolt=.4),dict()],'5 5 5 held'),('Post for you',[dict(flag=v) for v in(.3,.75,1.12,1)],'6 5 6 held'),('Opening',[dict(flag=1,full=1,o=v) for v in(.15,.5,1.06,1)],'6 5 5 held'),('Opened, a letter inside',[dict(o=1,flag=1,full=1)],'held'),('Opened, empty',[dict(o=1)],'held')],[16,16]),
 pk('item-letter','Letter',letter,'a sealed one somebody dropped'),pk('item-parcel','Parcel',parcel),pk('item-purse','Purse',purse),
 pk('item-bottle','Bottle',bottle,'three colours',[(f'{n}',[dict(col=i)],'held') for i,n in((1,'Green'),(2,'Purple'))]),
 pk('item-herb','Herb',herb),pk('item-bread','Loaf',bread),
 pk('item-key','Key',key,'brass, or iron',[('Iron',[dict(kind=1)],'held')]),pk('item-ring','Ring',ring),pk('item-bundle','Bundle',bundle,'somebody packed this')]
if __name__=='__main__':
    laid=page('lamps','Lamps, torches and bells','# drawings. A burning lamp means there is still something here. Caz stands beside them for size. Times are in sixtieths of a second.',ITEMS,big=((240,240),(110,50))); film('lamps_moving',laid,8,W=960,H=480)
    laid=page('ground','Post, and things lying on the ground','# drawings. Small things are drawn a little bigger than life so they can be seen. Caz stands beside them for size. Times are in sixtieths of a second.',POST,big=((200,160),(100,40))); film('ground_moving',laid,5,W=640,H=360,k=3)
