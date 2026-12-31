// The 2D page on top of the picture: letters, parchment windows, bars.
let ui;
const F5='0000000000 00005F0000 0007000700 147F147F14 242A7F2A12 2313086462 3649552250 0005030000 001C224100 0041221C00 082A1C2A08 08083E0808 0050300000 0808080808 0060600000 2010080402 3E5149453E 00427F4000 4261514946 2141454B31 1814127F10 2745454539 3C4A494930 0171090503 3649494936 064949291E 0036360000 0056360000 0008142241 1414141414 4122140800 0201510906 324979413E 7E1111117E 7F49494936 3E41414122 7F4141221C 7F49494941 7F09090901 3E41495932 7F0808087F 00417F4100 2040413F01 7F08142241 7F40404040 7F0204027F 7F0408107F 3E4141413E 7F09090906 3E4151215E 7F09192946 4649494931 01017F0101 3F4040403F 1F2040201F 7F2018207F 6314081463 0304780403 6151494543 007F414100 0204081020 0041417F00 0402010204 4040404040 0001020400 2054545478 7F48444438 3844444420 384444487F 3854545418 087E090102 0814545 43C 7F08040478 00447D4000 2040443D00 007F102844 00417F4000 7C04180478 7C08040478 3844444438 7C14141408 081414187C 7C08040408 4854545420 043F444020 3C4040207C 1C2040201C 3C4030403C 4428102844 0C5050503C 4464544C44 0008364100 0000770000 0041360800 0201020402'.replace('0814545 43C','081454543C').split(' ');
const GL={};
for(let i=0;i<F5.length;i++){const c=[];for(let k=0;k<5;k++)c.push(parseInt(F5[i].slice(k*2,k*2+2),16));let a=0,b=4;while(a<4&&!c[a])a++;while(b>a&&!c[b])b--;GL[String.fromCharCode(32+i)]={c:c.slice(a,b+1),w:i?b-a+2:4};}
GL['\u2019']=GL["'"];GL['\u2018']=GL["'"];GL['\u201c']=GL['"'];GL['\u201d']=GL['"'];GL['\u00e9']=GL.e;GL['\u2026']={c:[0x40,0,0x40,0,0x40],w:6};
GL['\u2665']={c:[14,31,62,31,14],w:6};GL['\u25b6']={c:[0x3e,0x1c,8],w:4};GL['\u25bc']={c:[4,12,28,12,4],w:6};GL['\u2605']={c:[36,28,15,28,36],w:6};GL['\u266a']={c:[48,48,63,2,4],w:6};
const sheets={};
function sheet(col){if(sheets[col])return sheets[col];const c=document.createElement('canvas');const keys=Object.keys(GL);c.width=keys.length*6;c.height=8;const g=c.getContext('2d');g.fillStyle=col;keys.forEach((k,i)=>{GL[k].i=i;GL[k].c.forEach((b,x)=>{for(let y=0;y<7;y++)if(b>>y&1)g.fillRect(i*6+x,y,1,1);});});return sheets[col]=c;}
const INK='#201c28',DIM='#806c50',RED='#a83020',PAPER='#d8c8a0',GOLD='#f0d890',CREAM='#f4ecd0';
function textW(s){let w=0;for(const ch of String(s))w+=(GL[ch]||GL['?']).w;return w;}
// align: 0 left, 1 centre, 2 right. sh: shadow colour or 0
function text(s,x,y,col,align,sh,big){s=String(s);col=col||INK;const k=big||1;if(align===1)x-=textW(s)*k>>1;if(align===2)x-=textW(s)*k;x|=0;y|=0;
 for(let p=sh?0:1;p<2;p++){const im=sheet(p?col:sh),o=p?0:1;let X=x+o;for(const ch of s){const g=GL[ch]||GL['?'];if(ch!==' ')ui.drawImage(im,g.i*6,0,5,8,X,y+o,5*k,8*k);X+=g.w*k;}}}
function wrap(s,w){const out=[];for(const par of String(s).split('\n')){let line='';for(const word of par.split(' ')){const t=line?line+' '+word:word;if(textW(t)>w&&line){out.push(line);line=word;}else line=t;}out.push(line);}return out;}
const rect=(x,y,w,h,c)=>{ui.fillStyle=c;ui.fillRect(x|0,y|0,Math.max(0,w|0),Math.max(0,h|0));};
let paperPat=null;
function parch(){if(paperPat)return paperPat;const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');g.fillStyle=PAPER;g.fillRect(0,0,64,64);
 for(let i=0;i<260;i++){g.fillStyle=i&1?'rgba(120,90,50,.10)':'rgba(255,250,225,.16)';g.fillRect(hash(i,1)*64|0,hash(i,2)*64|0,1+hash(i,3)*4|0,1);}return paperPat=ui.createPattern(c,'repeat');}
// a page: parchment, ruled margin, torn lower edge
function page(x,y,w,h,o){o=o||{};x|=0;y|=0;w|=0;h|=0;rect(x+2,y+2,w,h,'rgba(12,8,20,.45)');ui.fillStyle=parch();ui.fillRect(x,y,w,h-2);
 for(let i=0;i<w;i+=3)ui.fillRect(x+i,y+h-2,3,hash(i,w)*3|0);
 rect(x,y,w,1,'#f0e4c0');rect(x,y,1,h-2,'#f0e4c0');rect(x+w-1,y,1,h-2,'#a08860');if(!o.plain)rect(x+4,y+3,1,h-7,'rgba(168,48,32,.45)');
 if(o.title){text(o.title,x+9,y+4,RED);rect(x+8,y+13,w-15,1,'rgba(90,70,45,.6)');}}
function bar(x,y,w,h,k,c,bg){rect(x-1,y-1,w+2,h+2,'#1a1420');rect(x,y,w,h,bg||'#4a3c34');const n=Math.round(w*clamp(k,0,1));rect(x,y,n,h,c);rect(x,y,n,1,'rgba(255,255,255,.35)');}
const marker=(x,y)=>text('\u25b6',x+((ticks>>3)&1),y,RED);
// large hand-cut lettering for titles, drawn once at pixel size
const cutCache={};
function cutText(s,x,y,size,col,align,shadow){const k=s+size+col;let c=cutCache[k];if(!c){c=document.createElement('canvas');let g=c.getContext('2d');const font='bold '+size+'px Georgia,"Times New Roman",serif';g.font=font;c.width=Math.ceil(g.measureText(s).width)+4;c.height=Math.ceil(size*1.4);g=c.getContext('2d');g.font=font;g.textBaseline='top';g.fillStyle='#fff';g.fillText(s,1,2);
  const d=g.getImageData(0,0,c.width,c.height);const rgb=col.match(/\w\w/g).map(v=>parseInt(v,16));for(let i=0;i<d.data.length;i+=4){const on=d.data[i+3]>105;d.data[i]=rgb[0];d.data[i+1]=rgb[1];d.data[i+2]=rgb[2];d.data[i+3]=on?255:0;}g.putImageData(d,0,0);cutCache[k]=c;}
 if(align===1)x-=c.width>>1;if(shadow)cutText(s,x+1,y+1,size,shadow);ui.drawImage(c,x|0,y|0);return c.width;}
