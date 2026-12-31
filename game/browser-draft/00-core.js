'use strict';
// Blank Verse. Core: maths, random numbers, input, main clock.
const W=320,H=240,FPS=30;
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,t)=>a+(b-a)*t,sgn=Math.sign,PI=Math.PI;
let seed=12345;
function srand(s){seed=(s*7919+17)&0x7fffffff||1;}
function rand(){seed=(Math.imul(seed,1103515245)+12345)&0x7fffffff;return (seed>>8)/0x7fffff;}
const rnd=n=>Math.floor(rand()*n)%n,pick=a=>a[rnd(a.length)];
const hash=(x,y,k)=>{let h=Math.imul((x|0)*374761393+(y|0)*668265263+(k|0)*974711,1274126177);h^=h>>>13;h=Math.imul(h,1103515245);return ((h^h>>>16)>>>0)/4294967296;};
const hex=s=>[parseInt(s.slice(1,3),16)/255,parseInt(s.slice(3,5),16)/255,parseInt(s.slice(5,7),16)/255];
const mulc=(c,k)=>[c[0]*k,c[1]*k,c[2]*k];
const css=c=>'rgb('+c.map(v=>clamp(v*255|0,0,255)).join(',')+')';

const el=id=>document.getElementById(id);

// ---- input: ten buttons and a direction, from keys, pad or touch
const BTN=['left','right','up','down','atk','flo','grd','brk','nxt','q1','q2','men','ent','sem'];
const KEYS={ArrowLeft:'left',ArrowRight:'right',ArrowUp:'up',ArrowDown:'down',KeyA:'left',KeyD:'right',KeyW:'up',KeyS:'down',
 KeyJ:'atk',KeyZ:'atk',KeyK:'flo',KeyX:'flo',KeyL:'grd',KeyC:'grd',Space:'brk',ShiftLeft:'brk',ShiftRight:'brk',KeyQ:'nxt',KeyE:'nxt',
 Digit1:'q1',Digit2:'q2',KeyT:'q1',Escape:'men',KeyM:'men',Tab:'men',Backspace:'men',Enter:'ent',KeyV:'sem'};
const PAD={14:'left',15:'right',12:'up',13:'down',1:'atk',0:'flo',2:'grd',4:'brk',5:'nxt',6:'q1',7:'q2',3:'men',9:'ent',8:'sem'};
const held={},pressed={},keyDown={},tapped={},touchDown={},padPrev={},rep={};
let lastDevice='keys';
function bindInput(){
 addEventListener('keydown',e=>{const b=KEYS[e.code];if(!b||e.ctrlKey||e.metaKey||e.altKey)return;e.preventDefault();lastDevice='keys';if(!e.repeat){keyDown[b]=1;tapped[b]=1;}audioOn();});
 addEventListener('keyup',e=>{const b=KEYS[e.code];if(b)keyDown[b]=0;});
 addEventListener('blur',()=>{for(const b of BTN)keyDown[b]=touchDown[b]=0;});
 addEventListener('pointerdown',()=>{try{window.focus();}catch(e){}audioOn();});
}
function pollInput(){
 const pad={};let gps=[];try{gps=navigator.getGamepads?navigator.getGamepads():[];}catch(e){}
 for(const g of gps){if(!g)continue;for(const i in PAD)if(g.buttons[i]&&g.buttons[i].pressed)pad[PAD[i]]=1;
  if(g.axes[0]<-.5)pad.left=1;if(g.axes[0]>.5)pad.right=1;if(g.axes[1]<-.5)pad.up=1;if(g.axes[1]>.5)pad.down=1;}
 for(const b of BTN){
  if(pad[b])lastDevice='pad';
  pressed[b]=!!(tapped[b]||(pad[b]&&!padPrev[b]));tapped[b]=0;
  held[b]=!!(keyDown[b]||pad[b]||touchDown[b]||pressed[b]);padPrev[b]=pad[b];
  rep[b]=held[b]?(rep[b]||0)+1:0;
 }
}
const swallow=()=>{for(const b of BTN)pressed[b]=false;};
const okBtn=()=>pressed.atk||pressed.ent,noBtn=()=>pressed.flo||pressed.men;
const nav=b=>pressed[b]||(rep[b]>9&&rep[b]%3===0); // menu repeat
function rumble(ms,strong){if(!OPT.rumble)return;try{for(const g of navigator.getGamepads())if(g&&g.vibrationActuator)g.vibrationActuator.playEffect('dual-rumble',{duration:ms,strongMagnitude:strong||.3,weakMagnitude:.4});}catch(e){}}

// ---- settings (kept apart from the save books)
const OPT={text:1,music:7,sfx:8,shake:1,rumble:1,hold:1,mono:0};
const store={get(k){try{return JSON.parse(localStorage.getItem('blankverse.'+k));}catch(e){return this.mem[k]?JSON.parse(this.mem[k]):null;}},
 set(k,v){const s=JSON.stringify(v);this.mem[k]=s;try{localStorage.setItem('blankverse.'+k,s);return true;}catch(e){return false;}},mem:{}};
Object.assign(OPT,store.get('options')||{});

// ---- modes: one object at a time owns the screen; a stack lets menus sit on top
const modes=[];const top=()=>modes[modes.length-1];
function push(m){modes.push(m);swallow();return m;}
function pop(m){const i=m?modes.indexOf(m):modes.length-1;if(i>=0)modes.splice(i,1);swallow();}
let ticks=0;
// fades
const Fade={a:0,to:0,col:'#000',sp:.12,cb:null};
function fadeTo(a,cb,col,sp){Fade.to=a;Fade.cb=cb||null;if(col)Fade.col=col;Fade.sp=sp||.12;}
function tickFade(){if(Fade.a!==Fade.to){Fade.a=Fade.a<Fade.to?Math.min(Fade.to,Fade.a+Fade.sp):Math.max(Fade.to,Fade.a-Fade.sp);}
 if(Fade.a===Fade.to&&Fade.cb){const c=Fade.cb;Fade.cb=null;c();}}
