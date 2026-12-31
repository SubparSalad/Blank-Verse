# every tune in the game. mel -> the layer that drops out during a Hold
SEVEN="f#4/2 a4/3 f#4 | e4/2 d4/4 | b3/2 d4/2 g4/2 | f#4/3 e4/3 | a4/2 c#5/3 a4 | b4/2 g4/2 d4/2 | e4/2 f#4 g4 e4/2 | d4/6"
SEVENH="d4/2 f#4/3 d4 | c#4/2 b3/4 | g3/2 b3/2 d4/2 | d4/3 c#4/3 | f#4/2 a4/3 f#4 | g4/2 d4/2 b3/2 | c#4/2 d4 e4 c#4/2 | a3/6"
GILLY="a4/4 d5/2 | c#5/3 b4 f#4/2 | b4/4 a4 g4 | a4/2 e4/4 | f#4 a4 c#5/2 e5/2 | d5/4 b4/2 | a4 b4 c#5/2 e5/2 | d5/6"
T=dict(seven=SEVEN,sevenh=SEVENH,gilly=GILLY)
VC="D Bm G A F#m G A7 D"
LULL="e4/3 g4 f#4 e4 | b4/4 a4/2 | g4/3 a4 g4 f#4 | e4/6 | c5/3 b4 a4 g4 | b4/4 e4/2 | f#4/2 g4 f#4 d#4/2 | e4/6"
LC="Em Em C Em Am Em B7 Em"
S={}
def ver(mel,pat,dr=(),ch=VC):return dict(ch=ch,mel=mel,pat=pat,dr=dr)
br=["B:x.o.o.|x.o.ox","K:x.....|x...o."]
S['title']=dict(bpm=126,m=6,tunes=T,order="i a b c d e f g h",rev=.45,size=1.2,sec=dict(
 i=dict(ch="D D G A",pat=[('harp',.4,"123454")],mel=()),
 a=ver([('clar',.5,'seven')],[('harp',.4,"123454"),('bass',.4,"r.....")]),
 b=ver([('accd',.6,'seven')],[('gtr',.4,"r.x.x."),('bass',.5,"r...f.")],br),
 c=ver([('fid',.55,'seven',12),('accd',.3,'sevenh')],[('gtr',.4,"r.x.xx"),('bass',.5,"r...f."),('str',.25,"x.....")],br),
 d=ver([('hum',.6,'seven'),('hum',.45,'sevenh')],[('gtr',.45,"1.2.3."),('bass',.5,"r.....")],["K:x.....","P:..x.x."]),
 e=ver([('horn',.6,'seven'),('fid',.3,'sevenh',12)],[('str',.4,"x....."),('gtr',.4,"r.x.x."),('bass',.6,"r...f.")],br+["J:..o.o."]),
 f=ver([('tpt',.55,'seven',12),('choir',.5,'seven'),('accd',.4,'sevenh')],[('str',.45,"x....."),('gtr',.5,"r.x.xx"),('bass',.7,"r.f.r."),('tuba',.3,"r.....")],["K:X.....|X...x.","S:..x.x.|..x.xo","C:o.....|......|......|......|......|......|......|......"]),
 g=ver([],[('bass',.6,"r...f.")],["B:x.o.o.|x.o.ox"]),
 h=dict(ch="G A D D",mel=[('clar',.45,"b3/2 d4/2 g4/2 | f#4 g4 a4/4 | d4/6 | r/6")],pat=[('harp',.4,"123454"),('bass',.4,"r.....")])))
S['supper']=dict(bpm=118,m=6,tunes=T,tr=-2,order="a b g b",rev=.25,sec=dict(
 a=ver([('hum',.8,'seven')],[('gtr',.45,"r.x.x."),('bass',.4,"r...f.")],["P:..o.o."]),
 b=ver([('hum',.7,'seven'),('hum',.5,'sevenh'),('fid',.4,'seven',12)],[('gtr',.5,"r.x.xx"),('bass',.5,"r...f."),('accd',.25,"..x.x.")],["P:..x.x.","J:x.o.o."]),
 g=ver([],[('gtr',.4,"r.x.x."),('bass',.5,"r...f.")],["P:..o.o."])))
S['swing']=dict(bpm=132,m=6,tunes=T,order="g a b c e",rev=.5,size=1.3,vol=.7,sec=dict(
 g=ver([],[('bass',.6,"r...f.")],["B:x.o.o.|x.o.ox"]),
 a=ver([('whis',.6,'gilly')],[('bass',.6,"r...f."),('harp',.4,"123454")],["B:x.o.o.|x.o.ox"]),
 b=ver([('fid',.6,'gilly'),('horn',.4,'seven')],[('bass',.6,"r...f."),('gtr',.5,"r.x.xx"),('str',.35,"x.....")],br),
 c=ver([('tpt',.6,'gilly'),('choir',.6,'gilly'),('accd',.4,'seven')],[('bass',.7,"r.f.r."),('gtr',.5,"r.x.xx"),('str',.5,"x....."),('tuba',.4,"r...f.")],["K:X.....|X...x.","S:..x.x.|..x.xo","J:x.x.x.","C:x.....|......|......|......"]),
 e=ver([('tpt',.6,'gilly',2),('choir',.7,'gilly',2),('fid',.5,'seven',14),('horn',.5,'sevenh',2)],[('bass',.7,"r.f.r."),('gtr',.5,"r.x.xx"),('str',.6,"x....."),('tuba',.5,"r...f."),('bell',.4,"R.....|......")],["K:X.....|X...x.","S:..x.x.|..x.xo","J:x.x.x.","C:x.....|......"],ch="E C#m A B G#m A B7 E")))
HA="a4/3 d5/3 a4/2 | f#5/3 e5 d5/2 a4/2 | c5/3 g4/3 c5/2 | b4/3 a4 g4/2 a4/2 | a4/3 d5/3 a4/2 | f#5/3 g5 a5/4 | f5/3 d5/3 bb4/2 | c5/2 d5/2 e5/4"
HAh="f#4/3 a4/3 f#4/2 | d5/3 c#5 a4/2 f#4/2 | e4/3 e4/3 g4/2 | g4/3 f#4 d4/2 f#4/2 | f#4/3 a4/3 f#4/2 | d5/3 e5 f#5/4 | d5/3 bb4/3 f4/2 | g4/2 g4/2 c5/4"
HB="d5/2 c#5 b4/3 f#4/2 | g4/2 b4/2 d5/4 | c#5/2 b4 a4/3 e5/2 | c#5/6 a4/2 | b4/2 d5/2 g5/3 f#5 | e5/3 d5 b4/4 | a4 b4 c#5 d5 e5/2 a5/2 | a5/6 r/2"
HC="b4/4 d5/2 g4/2 | a4/4 e4/4 | f#4/2 b4/2 c#5/2 d5/2 | c#5/4 b4/4 | g4/2 b4/2 d5/2 e5/2 | c#5/2 a4/2 e5/4 | f#5/4 e5/2 d5/2 | a4/4 a4 b4 c#5 e5"
rock=["K:X..x..x.X...x...","S:....X.......X...","H:x.x.x.x.x.x.x.x."]
S['battle1']=dict(bpm=176,m=8,tunes=dict(a=HA,ah=HAh,b=HB,c=HC),order="i a a2 b c a2 b",rev=.22,size=.8,vol=.68,sec=dict(
 i=dict(ch="D C G A",mel=[('tpt',.6,"d5 d5 r d5 r a4 d5/2 | c5 c5 r c5 r g4 c5/2 | b4 b4 r b4 r g4 b4/2 | a4 b4 c#5 e5 a5/4")],pat=[('brass',.45,"xx.x.xx."),('sbass',.6,"rrRrrRrR")],dr=["K:X.X..X..X.X.....","S:....X.......X.XX","C:x..............."]),
 a=dict(ch="D D C G D D Bb C",mel=[('tpt',.62,'a')],pat=[('sbass',.6,"rrRrrRrf"),('gtr',.4,"x.xx.xx."),('str',.3,"x...x..."),('brass',.25,"..x...xx")],dr=rock+["C:x...|....|....|....|....|....|....|...."]),
 a2=dict(ch="D D C G D D Bb C",mel=[('tpt',.6,'a'),('brass',.45,'ah'),('fid',.3,'a',12)],pat=[('sbass',.6,"rrRrrRrf"),('gtr',.4,"x.xx.xx."),('str',.35,"x...x...")],dr=rock+["J:..x...x."]),
 b=dict(ch="Bm G A F#m G Em A A7",mel=[('fid',.55,'b'),('horn',.5,'b')],pat=[('sbass',.6,"r.rrr.rf"),('str',.4,"x..x..x."),('mand',.35,"xxxxxxxx")],dr=["K:X...x...X..x..x.","S:....X.......X..o","J:x.x.x.x.","C:x...|....|....|....|....|....|....|...."]),
 c=dict(ch="G A Bm Bm G A D A",mel=[('flute',.6,'c')],pat=[('bass',.6,"r...f.R."),('gtr',.45,"12342343"),('str',.25,"x.......")],dr=["K:x.......x.......","H:o.x.o.x.","s:....x.......x..."])))
S['battle2']=dict(bpm=150,m=6,unit=1,tr=0,order="i a b a c b",rev=.25,vol=.68,tunes=dict(
 a="e5/2 d5 b4/3 | g4/2 a4 b4/3 | c5/2 b4 a4 g4 a4 | b4/6 | e5/2 f#5 g5/3 | f#5/2 e5 d5/3 | c5 d5 c5 a4 b4 c5 | b4/6",
 b="g5/4 f#5 e5 | d5/4 b4/2 | c5/2 e5/2 g5/2 | f#5/6 | e5/3 d5/3 | c5/3 b4/3 | a4 b4 c5 d5 e5 f#5 | d#5/3 b4/3",
 c="b4/6 | a4/3 g4/3 | f#4/4 g4 a4 | b4/6 | c5/3 a4/3 | b4/3 g4/3 | a4/3 f#4/3 | b4 c5 d5 d#5 e5 f#5"),sec=dict(
 i=dict(ch="Em Em C D",mel=[('brass',.6,"e4 e4 e4 g4 e4 b4 | e4 e4 e4 g4 b4 e5 | c4 c4 c4 e4 g4 c5 | d4 d4 f#4 a4 d5 f#5")],pat=[('sbass',.6,"rrrrrr"),('str',.3,"x.....")],dr=["K:X..X..","T:X.xxxx","C:X....."]),
 a=dict(ch="Em G C B7 Em D Am B",mel=[('fid',.6,'a'),('tpt',.35,'a')],pat=[('sbass',.6,"r.Rr.R"),('gtr',.45,"xxxxxx"),('horn',.3,"x..x..")],dr=["K:X..x..|X..x.x","S:...X..","H:x.xx.x"]),
 b=dict(ch="C G C D Am G Am B",mel=[('tpt',.6,'b'),('choir',.4,'b')],pat=[('sbass',.6,"r..r.f"),('str',.45,"x..x.."),('mand',.35,"x.xx.x")],dr=["K:X..x..","S:...X.o","J:x.xx.x","C:x.....|......|......|......"]),
 c=dict(ch="Em D Bm Em Am Em D B",mel=[('clar',.6,'c')],pat=[('bass',.6,"r.f.R."),('pizz',.6,"123432")],dr=["K:x.....","t:...x.x","J:o..o.."])))
S['battle3']=dict(bpm=164,m=8,order="i a b a c",rev=.35,size=1.1,vol=.7,tunes=dict(
 a="d5/3 c5 a4/4 | f4/2 g4/2 a4/4 | bb4/3 a4 g4/2 f4/2 | a4/8 | d5/3 e5 f5/4 | e5/2 d5/2 c5/4 | bb4/2 d5/2 g5/2 f5/2 | e5/4 c#5/4",
 b="f5/6 e5 d5 | c5/4 a4/4 | bb4/2 c5/2 d5/4 | a4/8 | g4/3 a4/3 bb4/2 | a4/3 d5/3 f5/2 | e5/2 f5/2 g5/2 e5/2 | a5/8",
 c="a4/4 f4/4 | g4/4 e4/4 | f4/4 d5/4 | c#5/8 | d5/4 a4/4 | bb4/4 g4/4 | a4/2 bb4/2 a4/2 g4/2 | a4/4 a4 b4 c#5 e5"),sec=dict(
 i=dict(ch="Dm Dm Bb A",mel=[('horn',.6,"d4/3 d4/3 a4/2 | d4/3 d4/3 c5/2 | bb4/3 f4/3 d4/2 | e4/2 g4/2 c#5/4")],pat=[('sbass',.65,"rrrrrrrr"),('str',.4,"xx.xx.x.")],dr=["K:X..X..X.","T:x.xxx.xx","C:X.......|........"]),
 a=dict(ch="Dm F Gm A Dm Am Bb A",mel=[('tpt',.6,'a'),('fid',.4,'a')],pat=[('sbass',.6,"r.rrr.rR"),('str',.4,"xxx.xxx."),('gtr',.3,"x.xxx.xx")],dr=["K:X.x...x.X.x.....","S:....X.......X.o.","H:xxxxxxxxxxxxxxxx"]),
 b=dict(ch="Bb F Gm Dm Gm Dm A A7",mel=[('choir',.8,'b'),('horn',.5,'b')],pat=[('sbass',.6,"r.f.r.f."),('str',.45,"x...x..."),('harp',.4,"12345432")],dr=["K:X...X...","S:..X...X.","J:.x.x.x.x","C:X...|....|....|...."]),
 c=dict(ch="Dm C Bb A Dm Gm Dm A",mel=[('clar',.6,'c')],pat=[('pizz',.7,"1.2.3.2."),('bass',.6,"r...r.f.")],dr=["K:x...x...","t:......xx","s:..x...x."])))
S['boss']=dict(bpm=158,m=8,order="i a b a c b",rev=.3,vol=.7,tunes=dict(
 a="e4 e4 g4/2 a4 g4 e4/2 | bb4/3 a4/3 g4/2 | e4 e4 g4/2 a4 b4 d5/2 | c5/3 b4/3 g4/2 | e4 e4 g4/2 a4 g4 e4/2 | e5/3 d5/3 bb4/2 | c5/2 b4/2 a4/2 g4/2 | f#4/4 b4/4",
 b="g5/3 f#5 e5/4 | c5/2 d5/2 e5/4 | d5/3 c5 b4/4 | b4/2 c#5/2 d#5/4 | e5/3 f#5 g5/4 | a5/3 g5 e5/4 | f#5/2 e5/2 d5/2 c5/2 | b4/4 d#5/4",
 c="e5/6 r/2 | d5/6 r/2 | c5/3 b4/3 a4/2 | b4/8 | g4/3 a4/3 b4/2 | c5/3 d5/3 e5/2 | f#5/4 d#5/4 | b4 c#5 d#5 e5 f#5 g5 a5 b5"),sec=dict(
 i=dict(ch="E5 E5",mel=[('tuba',.8,"e3 r e3 g3 r a3 bb3 a3 | e3 r e3 g3 r d4 b3 g3")],pat=[('sbass',.5,"r.rr.rrr")],dr=["K:X..X..X.","A:x...x...","S:......xX"]),
 a=dict(ch="Em Em Em C Em Em Am B",mel=[('brass',.7,'a')],pat=[('sbass',.65,"r.rR.rRr"),('gtr',.4,"x.xx.xx.")],dr=["K:X..X..X.X..X....","S:....X.......X...","A:x.......o.......","H:x.x.x.x.x.x.x.x."]),
 b=dict(ch="C C G B7 Em Am D B",mel=[('tpt',.6,'b'),('fid',.45,'b')],pat=[('sbass',.6,"rrRrrRrR"),('str',.45,"x..x..x."),('horn',.3,"x...x...")],dr=["K:X...x...X..x..x.","S:....X.......X.oo","J:x.x.x.x.","C:x...|....|....|...."]),
 c=dict(ch="Em D Am B C Am B B7",mel=[('choir',.8,'c')],pat=[('sbass',.6,"r.r.r.r."),('mar',.5,"12343212"),('str',.35,"x.......")],dr=["T:X..x..X.","t:.....x.x","A:x..."])))
S['lull']=dict(bpm=84,m=6,tunes=dict(l=LULL),order="a b",rev=.6,size=1.4,vol=.5,sec=dict(
 a=ver([('clar',.8,'l')],[],ch=LC),b=ver([('clar',.75,'l')],[('harp',.35,"1.2.3."),('str',.18,"x.....")],ch=LC)))
S['lastboss']=dict(bpm=148,m=6,tunes=dict(l=LULL,s="b4/2 e5/3 b4 | a4/2 g4/4 | e4/2 g4/2 c5/2 | b4/3 a4/3 | c5/2 e5/3 c5 | b4/2 g4/2 e4/2 | f#4/2 g4 a4 f#4/2 | e4/6"),order="i a a2 b a2",rev=.4,size=1.3,vol=.72,sec=dict(
 i=dict(ch="Em Em",pat=[('bell',.5,"R.....")],mel=()),
 a=ver([('clar',.7,'l',12),('clar',.5,'l')],[('sbass',.55,"r.rr.r"),('pizz',.6,"123432")],["T:X..x.x","s:..x..x"],LC),
 a2=ver([('choir',.8,'l',12),('horn',.6,'l')],[('sbass',.6,"rrrrrr"),('str',.5,"x..x.."),('tuba',.4,"r.....")],["K:X..X..","S:...X.o","T:x.xx.x","C:X.....|......"],LC),
 b=ver([('tpt',.6,'s'),('fid',.45,'s')],[('sbass',.6,"r.Rr.R"),('gtr',.45,"xxxxxx"),('str',.4,"x.....")],["K:X..x..","S:...X..","J:x.xx.x","C:x.....|......|......|......"],LC)))
S['win']=dict(bpm=168,m=8,order="f a a",rev=.3,vol=.6,tunes=dict(a="f#5/2 d5/2 a4/2 d5/2 | e5/3 c#5 a4/4 | b4/2 d5/2 g5/2 f#5/2 | e5/4 a4/2 c#5/2"),sec=dict(
 f=dict(ch="D G A D",mel=[('tpt',.7,"d5 r a4 d5 f#5/2 e5 f#5 | g5/3 d5/3 b4/2 | a4 b4 c#5/2 e5/2 g5/2 | f#5/4! r/4")],pat=[('brass',.5,"x.xxx.x."),('sbass',.5,"r.rrr.R.")],dr=["K:X.XX..X.","S:X.oxX.xx|X...X...|xxxxxxxx|X.......","C:X.......|........|........|X......."]),
 a=dict(ch="D A G A",mel=[('accd',.5,'a')],pat=[('tuba',.5,"r...f..."),('mand',.4,"..x...xx"),('pizz',.5,"1.3.2.3.")],dr=["K:x...x...","s:..x...xo","J:..x...x."])))
S['road']=dict(bpm=138,m=8,order="i a b a2 c b",rev=.35,size=1.1,tunes=dict(
 a="d4/2 g4/3 a4 b4/2 | d5/3 b4 a4/4 | c5/2 b4 a4 g4/2 e4/2 | a4/6 d4/2 | e4/2 g4/3 a4 c5/2 | b4/3 d5 g5/4 | f#5/2 e5/2 d5 c5 a4/2 | g4/6 r/2",
 b="e5/3 d5 b4/4 | c5/2 d5/2 e5/4 | d5/3 b4 g4/4 | a4/8 | e5/3 f#5 g5/4 | f#5/2 d5/2 b4/4 | c5/2 b4/2 a4/2 g4/2 | f#4/4 a4/4",
 c="b4/6 a4 g4 | d5/8 | c5/6 b4 a4 | e5/8 | c5/2 d5/2 e5/2 g5/2 | f#5/4 d5/4 | e5/2 c5/2 a4/2 f#4/2 | d4/4 r/4"),sec=dict(
 i=dict(ch="G C G D",pat=[('gtr',.5,"x..xx.xx"),('bass',.4,"r...r...")],mel=(),dr=["J:..o...o."]),
 a=dict(ch="G G C D C G D G",mel=[('whis',.6,'a',12)],pat=[('gtr',.45,"x.xxx.xx"),('bass',.55,"r..rf..."),('mand',.25,"..x...x.")],dr=["K:x...x...","J:..x...x.","s:....x..."]),
 a2=dict(ch="G G C D C G D G",mel=[('fid',.55,'a',12),('horn',.45,'a')],pat=[('gtr',.45,"x.xxx.xx"),('bass',.55,"r..rf.R."),('str',.3,"x.......")],dr=["K:X...x.x.","S:..x...x.","J:x.x.x.x."]),
 b=dict(ch="Em C G D Em Bm Am D",mel=[('fid',.55,'b'),('accd',.35,'b')],pat=[('gtr',.4,"x.xxx.xx"),('bass',.55,"r...f.r."),('str',.35,"x.......")],dr=["K:x...x..x","S:..x...x.","J:..x...x."]),
 c=dict(ch="G Bm C Am C D Am D",mel=[('clar',.6,'c')],pat=[('harp',.45,"12345432"),('bass',.5,"r.......")],dr=["J:o...o..."])))
S['strand']=dict(bpm=104,m=6,order="i a b a c",tr=5,rev=.4,tunes=dict(a=SEVEN,
 b="g4/2 b4/3 d5 | c#5/2 a4/4 | b4/2 a4 f#4 d4/2 | e4/6 | g4/2 a4/2 b4/2 | a4/2 f#4/4 | e4 f#4 g4/2 c#4/2 | d4/6",c="f#4/6 | e4/2 d4/4 | b3/6 | r/6 | g4/4 f#4/2 | e4/2 a3/4 | d4/6 | r/6"),sec=dict(
 i=dict(ch="D G",pat=[('gtr',.5,"1.2.3.")],mel=()),
 a=ver([('accd',.5,'a',-12)],[('gtr',.5,"r.x.x."),('bass',.45,"r.....")],["J:..o.o."]),
 b=ver([('clar',.55,'b',-12)],[('gtr',.5,"123432"),('bass',.45,"r...f."),('str',.2,"x.....")],["J:..o.o."],"G A Bm A G D A7 D"),
 c=ver([('whis',.45,'c')],[('gtr',.5,"1.2.3."),('bass',.4,"r.....")],ch="D Bm G G G A D D")))
S['underfoot']=dict(bpm=120,m=8,sw=.18,order="a b a2 c",rev=.25,tunes=dict(
 a="c5 r a4 c5 r g4 a4/2 | f4 g4 a4 c5 r d5 c5/2 | bb4 r d5 bb4 r f4 g4/2 | a4 bb4 b4 c5/3 r/2 | c5 r a4 c5 r g4 a4/2 | f5 r e5 d5 r c5 a4/2 | bb4 a4 g4 bb4 a4 g4 e4 g4 | f4/2 c5 f5 r/4",
 b="d5/3 c5 a4/4 | bb4/3 a4 f4/4 | g4 a4 bb4 d5 c5/2 bb4/2 | a4/6 r/2 | d5/3 e5 f5/4 | e5/2 c5/2 a4/4 | g4 bb4 d5 f5 e5/2 d5/2 | c5/6 r/2",
 c="f4/4 a4/4 | g4/2 bb4/2 c5/4 | a4/4 f4/4 | e4/2 g4/2 c5/4 | f4/4 c5/4 | d5/2 c5/2 bb4/4 | a4/2 g4/2 e4/2 g4/2 | f4/6 r/2"),sec=dict(
 a=dict(ch="F F Bb F F Dm C7 F",mel=[('clar',.6,'a')],pat=[('tuba',.6,"r...f..."),('mand',.4,"..x...x."),('pizz',.5,"1.3.2.3.")],dr=["K:x...x...","s:..x...x.","W:.....x.o"]),
 a2=dict(ch="F F Bb F F Dm C7 F",mel=[('accd',.5,'a'),('fid',.35,'a')],pat=[('tuba',.6,"r...f..."),('mand',.4,"..x...x.")],dr=["K:x...x...","s:..x...xo","J:..x...x."]),
 b=dict(ch="Dm Bb Gm F Dm F Gm C",mel=[('fid',.55,'b')],pat=[('tuba',.5,"r...f..."),('accd',.25,"..x...x."),('pizz',.5,"12321232")],dr=["K:x...x...","s:..x...x."]),
 c=dict(ch="F C F C F Bb C7 F",mel=[('horn',.55,'c')],pat=[('bass',.5,"r...r.f."),('mar',.5,"1.23.21.")],dr=["s:..o...o.","W:x..x..x."])))
S['inn']=dict(bpm=92,m=6,order="a b",tr=0,rev=.35,tunes=dict(a="g4/3 e4/3 | f4/2 a4/2 c5/2 | b4/3 g4/3 | c5/6 | a4/3 c5/3 | g4/2 e4/4 | f4/2 e4/2 d4/2 | c4/6",b="e5/4 d5 c5 | a4/6 | d5/4 c5 b4 | g4/6 | c5/2 a4/2 f4/2 | e4/2 g4/4 | a4/2 b4/2 d5/2 | c5/6"),sec=dict(
 a=dict(ch="C F G C F C G7 C",mel=[('clar',.5,'a')],pat=[('pno',.45,"1.3.2."),('bass',.4,"r.....")]),
 b=dict(ch="Am F G C F C G C",mel=[('accd',.45,'b')],pat=[('pno',.45,"r.x.x."),('bass',.4,"r.....")],dr=["B:..o.o."])))
S['camp']=dict(bpm=80,m=8,order="a b",tr=0,rev=.35,tunes=dict(a="d4/2 f#4/2 a4/4 | b4/3 a4 f#4/4 | g4/2 f#4/2 e4/2 d4/2 | e4/8 | f#4/2 a4/2 d5/4 | c#5/3 a4 f#4/4 | g4/2 b4/2 a4/2 e4/2 | d4/8",b="b4/4 g4/4 | a4/6 f#4/2 | g4/2 e4/2 b4/4 | a4/8 | b4/4 d5/4 | a4/4 f#4/4 | e4/2 f#4/2 g4/2 c#4/2 | d4/8"),sec=dict(
 a=dict(ch="D Bm G A D F#m G D",mel=[('whis',.45,'a',12)],pat=[('gtr',.55,"12343212")]),
 b=dict(ch="G D Em A G D A7 D",mel=[('clar',.5,'b')],pat=[('gtr',.55,"r.2.3.2."),('str',.18,"x.......")])))
S['stride']=dict(bpm=112,m=8,order="i a b a c",rev=.5,size=1.4,tunes=dict(a="e4/2 g4 a4 b4/4 | r/2 b4 a4 g4/2 e4/2 | f#4/2 a4 b4 c5/4 | b4/8 | e4/2 g4 a4 b4/2 e5/2 | d5/2 b4/2 g4/4 | a4/2 g4/2 f#4/2 d4/2 | e4/8",b="g4/4 c5/4 | b4/2 a4/2 g4/4 | a4/2 c5/2 e5/4 | d5/4 b4/4 | g4/4 e5/4 | d5/2 c5/2 b4/4 | c5/2 b4/2 a4/2 f#4/2 | b4/8",c="r/8 | e5/4 b4/4 | r/8 | d5/4 a4/4 | r/8 | g4/4 b4/4 | a4/4 f#4/4 | e4/8"),sec=dict(
 i=dict(ch="Em Em",pat=[('mar',.5,"1.3.2.3.")],mel=(),dr=["A:x.......","F:....x..."]),
 a=dict(ch="Em Em D Em Em G D Em",mel=[('clar',.55,'a')],pat=[('mar',.5,"1.3.2.3."),('bass',.6,"r..r..r.")],dr=["A:x.......|x.....o.","F:....x...","W:..x..x.x","T:x......."]),
 b=dict(ch="C G Am G C G Am B",mel=[('horn',.5,'b')],pat=[('mar',.45,"1.3.2.3."),('bass',.6,"r...f..."),('str',.25,"x.......")],dr=["A:x...o...","F:......x.","T:x..x...."]),
 c=dict(ch="Em Em D D Em G D Em",mel=[('flute',.5,'c')],pat=[('bass',.55,"r.....r."),('pizz',.6,"1...3.2.")],dr=["A:x.......|........","F:....x...|........"])))
S['kessel']=dict(bpm=112,m=8,order="i a a2 b a2",rev=.4,size=1.2,tunes=dict(a="bb4/3 f4 bb4/2 c5/2 | d5/3 c5 bb4/4 | eb5/3 d5 c5/2 bb4/2 | c5/6 f4/2 | bb4/3 f4 bb4/2 d5/2 | f5/3 eb5 d5/4 | c5/2 eb5/2 d5/2 c5/2 | bb4/6 r/2",b="g4/4 bb4/4 | a4/2 g4/2 d4/4 | eb4/2 g4/2 bb4/2 c5/2 | d5/8 | eb5/3 d5 c5/4 | d5/3 c5 bb4/4 | c5/2 bb4/2 a4/2 g4/2 | f4/4 a4/4"),sec=dict(
 i=dict(ch="Bb F",pat=[('tuba',.6,"r.f.r.f.")],mel=(),dr=["S:x.xxx.x.xxx.x.x."]),
 a=dict(ch="Bb Bb Eb F Bb Bb F Bb",mel=[('horn',.6,'a')],pat=[('tuba',.6,"r.f.r.f."),('brass',.25,".x.x.x.x")],dr=["K:X...x...","S:..x.x.xxx.x.x.x."]),
 a2=dict(ch="Bb Bb Eb F Bb Bb F Bb",mel=[('tpt',.55,'a'),('flute',.35,'a',12)],pat=[('tuba',.6,"r.f.r.f."),('brass',.25,".x.x.x.x"),('str',.3,"x...x...")],dr=["K:X...x...","S:..x.x.xxx.x.x.x.","J:x.x.x.x.","C:x...|....|....|...."]),
 b=dict(ch="Gm D Eb D Cm Gm Eb F",mel=[('clar',.6,'b')],pat=[('bass',.5,"r...f..."),('str',.35,"x.......")],dr=["S:o...o.o."])))
S['vesp']=dict(bpm=96,m=6,order="a b a c",rev=.6,size=1.4,tunes=dict(a="a4/3 e5/3 | d5/2 c5 b4/3 | c5/3 a4/3 | g#4/6 | a4/3 e5/3 | f5/2 e5 d5/3 | c5/2 b4 g#4/3 | a4/6",b="e5/4 f5/2 | e5/2 c5/4 | d5/4 e5/2 | d5/2 b4/4 | c5/2 a4/2 f4/2 | e4/2 a4/4 | b4/2 c5/2 g#4/2 | a4/6",c="r/6 | e5/3 d#5/3 | r/6 | d5/3 c#5/3 | r/6 | c5/3 b4/3 | g#4/6 | a4/6"),sec=dict(
 a=dict(ch="Am G F E Am Dm E Am",mel=[('flute',.55,'a')],pat=[('harp',.5,"123454"),('bass',.4,"r.....")]),
 b=dict(ch="F C G Em F Am E Am",mel=[('fid',.45,'b')],pat=[('harp',.45,"135431"),('str',.25,"x....."),('bass',.4,"r...f.")]),
 c=dict(ch="Am Am G A F F E Am",mel=[('cel',.5,'c')],pat=[('pizz',.5,"1.3.2."),('choir',.2,"x.....")])))
S['lowroad']=dict(bpm=100,m=8,order="a b a c",rev=.5,size=1.2,tunes=dict(a="c5/3 g4/3 bb4/2 | ab4/2 g4/2 f4/4 | eb4/2 f4/2 g4/4 | d4/8 | c5/3 g4/3 bb4/2 | c5/2 d5/2 eb5/4 | d5/2 c5/2 bb4/2 ab4/2 | g4/8",b="eb5/4 d5/4 | c5/2 bb4/2 g4/4 | ab4/2 c5/2 eb5/4 | d5/8 | f5/3 eb5 d5/4 | eb5/2 c5/2 g4/4 | ab4/2 g4/2 f4/2 d4/2 | c4/8",c="r/8 | g4/8 | r/8 | ab4/8 | r/8 | f4/4 ab4/4 | g4/4 b4/4 | c5/8"),sec=dict(
 a=dict(ch="Cm Fm Cm G Cm Eb Bb G",mel=[('horn',.55,'a')],pat=[('bass',.6,"r..r..f."),('pizz',.6,"1.2.3.2.")],dr=["T:x..x....","B:....x..."]),
 b=dict(ch="Ab Eb Ab G Bb Cm Fm Cm",mel=[('fid',.5,'b')],pat=[('bass',.55,"r...f..."),('str',.35,"x......."),('gtr',.35,"12321232")],dr=["T:x..x....","J:..o...o."]),
 c=dict(ch="Cm Cm Fm Ab Fm Fm G Cm",mel=[('clar',.5,'c')],pat=[('bass',.55,"r......."),('cel',.35,"1.3.2...")],dr=["T:x......."])))
S['sola']=dict(bpm=150,m=6,order="a b a c",rev=.4,size=1.2,tunes=dict(a="e5/4 c#5/2 | b4/4 a4/2 | f#4/2 a4/2 d5/2 | c#5/6 | e5/4 f#5/2 | a5/4 e5/2 | d5/2 c#5/2 b4/2 | a4/6",b="c#5/2 b4 a4 c#5/2 | f#5/6 | b4/2 a4 g#4 b4/2 | e5/6 | d5/2 f#5/2 a5/2 | g#5/2 e5/4 | f#5/2 e5/2 d5/2 | b4/3 g#4/3",c="f5/4 c5/2 | a4/4 c5/2 | bb4/2 d5/2 f5/2 | e5/6 | f5/4 g5/2 | a5/2 f5/4 | b4/2 d5/2 g#5/2 | e5/6"),sec=dict(
 a=dict(ch="A E D A A F#m E A",mel=[('fid',.5,'a')],pat=[('harp',.5,"r.x.x."),('str',.35,"..x.x."),('bass',.5,"r.....")],dr=["J:..o.o."]),
 b=dict(ch="F#m Bm E A D E Bm E",mel=[('flute',.55,'b'),('clar',.35,'b',-12)],pat=[('harp',.5,"123454"),('bass',.5,"r...f."),('str',.25,"x.....")],dr=["J:x.o.o."]),
 c=dict(ch="F F Bb C F F E E",mel=[('horn',.5,'c',-12),('fid',.4,'c')],pat=[('str',.45,"x....."),('harp',.5,"123454"),('bass',.5,"r.....")],dr=["J:x.o.o.","C:o.....|......|......|......|......|......|......|......"])))
S['ember']=dict(bpm=126,m=8,order="i a b a c",rev=.35,tunes=dict(a="b4/2 d5 e5 f#5/2 e5/2 | d5/2 b4/2 a4/4 | g4/2 a4/2 b4/2 d5/2 | c#5/6 a4/2 | b4/2 d5 e5 f#5/2 a5/2 | g5/2 f#5/2 e5/4 | d5/2 c#5/2 b4/2 a#4/2 | b4/8",b="f#5/4 d5/4 | e5/3 d5 c#5/4 | d5/2 b4/2 g4/4 | a4/6 r/2 | f#5/4 a5/4 | g5/2 f#5/2 e5/4 | d5/2 e5/2 c#5/4 | f#4/4 a#4/4",c="b4/8 | r/4 a4/4 | g4/8 | r/4 f#4/4 | e4/4 g4/4 | b4/4 e5/4 | c#5/4 a#4/4 | b4/8"),sec=dict(
 i=dict(ch="Bm Bm",pat=[('sbass',.5,"r.rr.r.r")],mel=(),dr=["A:x...x.x.","F:..x...x.","K:x...x..."]),
 a=dict(ch="Bm G G A Bm Em F# Bm",mel=[('fid',.55,'a')],pat=[('sbass',.5,"r.rr.r.r"),('gtr',.4,"x..x..x.")],dr=["A:x...x.x.","F:..x...x.","K:X...x..."]),
 b=dict(ch="D A G D D Em A F#",mel=[('brass',.5,'b')],pat=[('sbass',.5,"r.r.f.r."),('str',.35,"x..x..x."),('mand',.3,"x.xxx.xx")],dr=["K:X..x..x.","S:....x...","A:x.......","J:x.x.x.x."]),
 c=dict(ch="Bm A G F# Em Em F# Bm",mel=[('clar',.55,'c')],pat=[('bass',.5,"r...r..."),('mar',.5,"1.3.2.3.")],dr=["A:x.......","F:....x..."])))
S['amber']=dict(bpm=66,m=8,order="a b",rev=.9,size=1.6,vol=.5,tunes=dict(a="b4/4 f#4/4 | r/2 e4/2 a4/4 | g4/4 d5/4 | c#5/8 | b4/4 e5/4 | r/2 d5/2 a4/4 | b4/8 | r/8",b="d5/8 | a4/4 c#5/4 | b4/8 | r/8 | g4/4 f#4/4 | e4/8 | f#4/8 | r/8"),sec=dict(
 a=dict(ch="GM7 A6 GM7 F#m7 GM7 D Em9 Asus",mel=[('cel',.6,'a',12)],pat=[('choir',.3,"x......."),('harp',.3,"1..3..5.")]),
 b=dict(ch="GM7 F#m7 GM7 A6 GM7 A6 Bm7 Bm7",mel=[('bell',.45,'b')],pat=[('choir',.35,"x......."),('harp',.3,"5..3..1.")])))
S['bells']=dict(bpm=88,m=8,order="a b a c",rev=.8,size=1.6,tunes=dict(a="e5/4 b4/4 | c5/2 d5/2 e5/4 | g5/4 f#5/4 | e5/8 | d5/4 a4/4 | b4/2 c5/2 d5/4 | e5/4 b4/4 | b4/8",b="g4/3 a4 b4/4 | e5/4 d5/4 | c5/3 b4 a4/4 | b4/8 | g4/3 a4 b4/4 | g5/4 e5/4 | f#5/4 d#5/4 | e5/8",c="r/8 | b4/4 b4/4 | r/8 | a4/4 a4/4 | r/8 | g4/4 g4/4 | f#4/8 | e4/8"),sec=dict(
 a=dict(ch="Em C G Em D G C B",mel=[('bell',.6,'a')],pat=[('str',.3,"x......."),('bass',.5,"r.......")]),
 b=dict(ch="Em C Am B Em C B Em",mel=[('horn',.55,'b')],pat=[('choir',.35,"x......."),('harp',.4,"12345432"),('bass',.5,"r...r...")],dr=["T:x......."]),
 c=dict(ch="Em Em Am Am C C B Em",mel=[('choir',.6,'c')],pat=[('bell',.4,"R......."),('bass',.5,"r.......")],dr=["T:x.....x."])))
def wk(k):   # chapter 5: no melody, and one instrument leaves on every floor
    P=[('tuba',.5,"r.....r."),('gtr',.45,"x..x..x."),('mar',.45,"1.3.2.3."),('brass',.3,"x......."),('fid',.35,"1.......|2......."),('clar',.35,"3.......|1.......")]
    return dict(bpm=104,m=8,order="a a",rev=.5,size=1.3,sec=dict(a=dict(ch="Bm Bm G A Bm F#m G F#",mel=(),pat=[('bass',.5,"r..r..r.")]+P[k:],dr=["K:x.....x.","B:..o...o."])))
for k in range(6):S['wick%d'%k]=wk(k)
S['sad']=dict(bpm=66,m=8,order="a b",rev=.6,size=1.3,vol=.5,tunes=dict(a="f#4/3 g4 a4/4 | d5/4 c#5/2 b4/2 | a4/3 g4 f#4/4 | e4/8 | f#4/3 g4 a4/4 | f#5/4 e5/2 d5/2 | c#5/2 b4/2 a#4/4 | b4/8",b="d5/6 c#5/2 | b4/4 f#4/4 | g4/6 b4/2 | a4/8 | g4/2 a4/2 b4/2 d5/2 | c#5/4 a4/4 | b4/2 a4/2 g4/2 e4/2 | f#4/8"),sec=dict(
 a=dict(ch="D Bm D A D Bm F# Bm",mel=[('fid',.5,'a')],pat=[('pno',.5,"1.2.3.2.")]),
 b=dict(ch="Bm F#m G D G A Em F#",mel=[('clar',.5,'b')],pat=[('pno',.45,"1.2.3.2."),('str',.3,"x.......")])))
S['tense']=dict(bpm=100,m=8,order="a b",rev=.5,vol=.5,tunes=dict(a="r/4 e4 f4 e4/2 | r/8 | r/4 g4 ab4 g4/2 | r/8",b="b4/4 c5/4 | b4/8 | a4/4 g#4/4 | a4/8"),sec=dict(
 a=dict(ch="Em Em Em F",mel=[('clar',.5,'a')],pat=[('bass',.6,"r.r...r."),('str',.25,"x.......")],dr=["T:x.....x."]),
 b=dict(ch="Em C E Am",mel=[('horn',.45,'b')],pat=[('bass',.6,"r.r...r."),('pizz',.5,"1.2.1.3."),('str',.3,"x.......")],dr=["T:x..x..x."])))
S['joke']=dict(bpm=132,m=8,sw=.15,order="a a2",rev=.2,vol=.55,tunes=dict(a="g4 r e4 r c4/2 e4 g4 | a4 r f4 r d4/2 r/2 | b4 a4 g4 f4 e4 r d4 r | c4/2 g4 g#4 a4 b4 c5/2"),sec=dict(
 a=dict(ch="C F G C",mel=[('clar',.6,'a')],pat=[('tuba',.6,"r...f..."),('pizz',.5,"..x...x.")],dr=["W:x..x..x."]),
 a2=dict(ch="C F G C",mel=[('whis',.5,'a',12),('clar',.5,'a')],pat=[('tuba',.6,"r...f..."),('mand',.4,"..x...x.")],dr=["W:x..x..x.","s:..x...x.","K:x...x..."])))
S['hope']=dict(bpm=96,m=8,order="a b",tr=0,rev=.5,size=1.2,tunes=dict(a="d4/2 f#4/2 a4/2 b4/2 | a4/6 f#4/2 | g4/2 a4/2 b4/2 d5/2 | a4/8 | d5/3 c#5 b4/4 | a4/3 f#4 d4/4 | e4/2 g4/2 f#4/2 e4/2 | e4/4 a4/4",b="f#5/4 e5/2 d5/2 | c#5/4 a4/4 | b4/2 c#5/2 d5/2 e5/2 | f#5/8 | g5/4 f#5/2 e5/2 | f#5/4 d5/4 | e5/2 d5/2 c#5/4 | d5/8"),sec=dict(
 a=dict(ch="D D G D Bm D Em A",mel=[('horn',.55,'a')],pat=[('harp',.45,"12345432"),('bass',.45,"r.......")]),
 b=dict(ch="D F#m G Bm Em Bm A D",mel=[('fid',.5,'b'),('horn',.4,'b',-12)],pat=[('str',.45,"x...x..."),('harp',.45,"12345432"),('bass',.5,"r...f..."),('choir',.2,"x.......")],dr=["K:x......x","J:..x...x.","C:x...|....|....|....|....|....|....|...."])))
S['credits']=dict(S['title'],bpm=134,order="a b c gg c2 e gg f2 swing swing h")
S['credits']['sec']=dict(S['title']['sec'],gg=ver([('whis',.6,'gilly')],[('bass',.6,"r...f."),('gtr',.4,"r.x.x.")],br),swing=S['swing']['sec']['c'],c2=S['title']['sec']['d'],f2=S['title']['sec']['f'])
