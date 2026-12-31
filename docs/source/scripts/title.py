from dusk import *; import ui_hd as U
def titleui():
    F='font-family="AlegSC" font-weight="800" font-size="150" letter-spacing="5"'
    lg='<linearGradient id="lg" x1="0" y1="0" x2="0" y2="1"><stop offset=".25" stop-color="#fffbe6"/><stop offset=".6" stop-color="#ffd67c"/><stop offset=".95" stop-color="#ee7a3a"/></linearGradient>'
    t=''.join(f'<path d="M0 {92+i*20}C300 {60+i*20} 700 {124+i*20} 1040 {82+i*20}" stroke="#ffe6b0" stroke-width="2" fill="none" opacity=".55"/>' for i in range(5))
    t+=f'<text x="70" y="180" {F} stroke="#1a1026" stroke-width="26" stroke-linejoin="round" stroke-opacity=".6">Blank Verse</text><text x="70" y="174" {F} fill="url(#lg)" stroke="#54231c" stroke-width="13" stroke-linejoin="round" paint-order="stroke"><tspan fill="#2a1c3c" stroke="#ffe3a4" stroke-width="7">B</tspan>lank Verse</text>'
    t+='<g transform="translate(958,58)" fill="#ffd98a" stroke="#54231c" stroke-width="1.6"><use href="#nt" width="44" height="70"/></g>'
    b=lg+f'<g transform="translate(174,2) scale(.90)">{t}</g>'
    for i,s in enumerate(('A New Song','Go On Singing','Where It Left Off','Options')):
        b+=f'<text x="820" y="{508+i*45}" font-family="AlegSC" font-weight="800" font-size="33" fill="{"#fff4d2" if i==0 else "#f3d3ae"}" stroke="#2b1430" stroke-width="6" stroke-linejoin="round" paint-order="stroke" letter-spacing=".6">{s}</text>'
    b+='<g transform="translate(784,476)" fill="#ffcf73" stroke="#4a1f22" stroke-width="2"><use href="#nt" width="24" height="38"/></g>'
    return U.render(b,'title')
def title(ui=True):
    st=(690,196); o,amb,T,raw,hz=duskbase(star=st,ext=True,pool=.5); SX,SY=T(*st); s=fig('cazf',2,.25,sat=1.0); X,Y=322,690
    L=[(SX,SY,620,(1.,.55,.30),1.25),(-60,260,600,(1.,.50,.22),.9)]
    v=np.zeros((H,W)); groundshadow(o,s,X,Y,[(SX,SY,300,(1,1,1),1.)],.55)
    put(o,relit(s,X,Y,amb*.62,L,rimk=1.9,flat=.55),X,Y)
    a=tone(o*1.75,2.4); glow(a,[(X+34,Y-222,26,(1,.6,.24),.45)]); bloom(a,.74,16,.40)
    a*=1-np.clip((170-yy)/170,0,1)[...,None]*.30; vignette(a,.36)
    if ui: over(a,titleui())
    return a
if __name__=='__main__': img(title()).save(P+'hd/title.png')
