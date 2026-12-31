// A small renderer with the habits of 1997 hardware: whole-pixel vertices, affine texture, 15-bit dithered colour, 320x240.
const V=10;
let gl,prog,U={},atlasTex;
const Cam={eye:[0,6,9],at:[0,1,0],fov:.75,vp:null,fog:[.5,.6,.65],near:14,far:40,sat:1,lum:1};
const VS=`attribute vec3 p;attribute vec3 t;attribute vec4 c;uniform mat4 vp;varying vec3 uvw;varying vec4 col;varying float til;varying float dep;
void main(){vec4 q=vp*vec4(p,1.);dep=q.w;if(q.w>.05){vec2 s=q.xy/q.w;s=floor(s*vec2(160.,120.)+.5)/vec2(160.,120.);q.xy=s*q.w;}
gl_Position=q;float w=max(q.w,.05);uvw=vec3(t.xy*w,w);til=t.z;col=c;}`;
const FS=`precision highp float;varying vec3 uvw;varying vec4 col;varying float til;varying float dep;uniform sampler2D tx;uniform vec3 fog;uniform vec4 fp;
float bay(vec2 p){vec2 a=mod(p,2.),b=mod(floor(p/2.),2.);float x=a.x*2.+a.y*3.-a.x*a.y*4.;float y=b.x*2.+b.y*3.-b.x*b.y*4.;return (x*4.+y)/16.;}
void main(){vec4 c=col;if(til>=0.){vec2 uv=uvw.xy/uvw.z;float t=floor(til+.5);vec2 cell=vec2(mod(t,16.),floor(t/16.));vec2 f=floor(fract(uv)*32.)+.5;
vec4 k=texture2D(tx,(cell*32.+f)/512.);if(k.a<.5)discard;c.rgb*=k.rgb*1.35;}
c.rgb=min(c.rgb,1.);float g=dot(c.rgb,vec3(.3,.55,.15));c.rgb=mix(vec3(g),c.rgb,fp.z)*fp.w;
float d=clamp((dep-fp.x)/(fp.y-fp.x),0.,1.);c.rgb=mix(c.rgb,fog*fp.w,d);
c.rgb=floor(c.rgb*31.+bay(floor(gl_FragCoord.xy)))/31.;gl_FragColor=c;}`;
function initGL(cv){
 gl=cv.getContext('webgl',{antialias:false,alpha:false,preserveDrawingBuffer:true});if(!gl)return false;
 const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(o));return o;};
 prog=gl.createProgram();gl.attachShader(prog,sh(gl.VERTEX_SHADER,VS));gl.attachShader(prog,sh(gl.FRAGMENT_SHADER,FS));
 gl.bindAttribLocation(prog,0,'p');gl.bindAttribLocation(prog,1,'t');gl.bindAttribLocation(prog,2,'c');gl.linkProgram(prog);gl.useProgram(prog);
 for(const n of ['vp','tx','fog','fp'])U[n]=gl.getUniformLocation(prog,n);
 for(let i=0;i<3;i++)gl.enableVertexAttribArray(i);
 gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LEQUAL);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);
 atlasTex=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,atlasTex);
 gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,buildAtlas());
 for(const [k,v] of [[gl.TEXTURE_MIN_FILTER,gl.NEAREST],[gl.TEXTURE_MAG_FILTER,gl.NEAREST],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v);
 return true;
}
// 3x4 matrices: [x axis, y axis, z axis, origin]
const M_ID=[1,0,0,0,1,0,0,0,1,0,0,0];
function mMul(a,b){const r=new Array(12);for(let c=0;c<4;c++){const x=b[c*3],y=b[c*3+1],z=b[c*3+2];for(let i=0;i<3;i++)r[c*3+i]=a[i]*x+a[3+i]*y+a[6+i]*z+(c===3?a[9+i]:0);}return r;}
const mT=(m,x,y,z)=>mMul(m,[1,0,0,0,1,0,0,0,1,x,y,z]);
const mS=(m,x,y,z)=>mMul(m,[x,0,0,0,y===undefined?x:y,0,0,0,z===undefined?x:z,0,0,0]);
const mRX=(m,a)=>{const c=Math.cos(a),s=Math.sin(a);return mMul(m,[1,0,0,0,c,s,0,-s,c,0,0,0]);};
const mRY=(m,a)=>{const c=Math.cos(a),s=Math.sin(a);return mMul(m,[c,0,-s,0,1,0,s,0,c,0,0,0]);};
const mRZ=(m,a)=>{const c=Math.cos(a),s=Math.sin(a);return mMul(m,[c,s,0,-s,c,0,0,0,1,0,0,0]);};
const LDIR=(()=>{const v=[-.45,.8,.42],l=Math.hypot(...v);return v.map(x=>x/l);})();
const SINC={};for(const n of [3,4,5,6,8,10,12]){SINC[n]=[];for(let i=0;i<=n;i++){const a=(i+.5)/n*2*PI;SINC[n].push([Math.sin(a),Math.cos(a)]);}}
class Mesh{
 constructor(n){this.v=new Float32Array((n||3000)*V);this.n=0;this.m=M_ID;this.a=1;this.lit=true;this.flash=0;this.buf=null;}
 reset(){this.n=0;this.m=M_ID;this.a=1;this.lit=true;this.flash=0;return this;}
 at(x,y,z,ry,s){let m=mT(M_ID,x,y,z);if(ry)m=mRY(m,ry);if(s&&s!==1)m=mS(m,s);this.m=m;return this;}
 P(x,y,z){const m=this.m;return [m[0]*x+m[3]*y+m[6]*z+m[9],m[1]*x+m[4]*y+m[7]*z+m[10],m[2]*x+m[5]*y+m[8]*z+m[11]];}
 vert(p,u,w,t,r,g,b){if((this.n+1)*V>this.v.length){const o=this.v;this.v=new Float32Array(o.length*2);this.v.set(o);}
  let i=this.n*V;const v=this.v;v[i]=p[0];v[i+1]=p[1];v[i+2]=p[2];v[i+3]=u;v[i+4]=w;v[i+5]=t;v[i+6]=r;v[i+7]=g;v[i+8]=b;v[i+9]=this.a;this.n++;}
 shade(a,b,c){if(!this.lit)return 1;const ux=b[0]-a[0],uy=b[1]-a[1],uz=b[2]-a[2],wx=c[0]-a[0],wy=c[1]-a[1],wz=c[2]-a[2];
  let x=uy*wz-uz*wy,y=uz*wx-ux*wz,z=ux*wy-uy*wx;const l=Math.hypot(x,y,z)||1;return .66+.5*Math.max(0,(x*LDIR[0]+y*LDIR[1]+z*LDIR[2])/l)-.06*Math.max(0,-y/l);}
 // quad in world space, corners anticlockwise from outside
 q4(a,b,c,d,col,t,u0,v0,u1,v1,k2){let s=this.shade(a,b,c),r=col[0]*s,g=col[1]*s,bb=col[2]*s;if(this.flash){r=lerp(r,1.6,this.flash);g=lerp(g,1.5,this.flash);bb=lerp(bb,1.4,this.flash);}
  if(t===undefined)t=-1;const e=k2||1;
  this.vert(a,u0,v1,t,r*e,g*e,bb*e);this.vert(b,u1,v1,t,r*e,g*e,bb*e);this.vert(c,u1,v0,t,r,g,bb);this.vert(a,u0,v1,t,r*e,g*e,bb*e);this.vert(c,u1,v0,t,r,g,bb);this.vert(d,u0,v0,t,r,g,bb);}
 quad(a,b,c,d,col,t,us,vs,k2){this.q4(this.P(...a),this.P(...b),this.P(...c),this.P(...d),col,t,0,0,us||1,vs||1,k2);}
 tri(a,b,c,col,t){a=this.P(...a);b=this.P(...b);c=this.P(...c);let s=this.shade(a,b,c);const r=lerp(col[0]*s,1.5,this.flash),g=lerp(col[1]*s,1.5,this.flash),bb=lerp(col[2]*s,1.5,this.flash);if(t===undefined)t=-1;
  this.vert(a,0,1,t,r,g,bb);this.vert(b,1,1,t,r,g,bb);this.vert(c,.5,0,t,r,g,bb);}
 // box centred on x,z with its foot at y. o: {t:tile, tt:top tile, us,vs, tx,tz: top taper, k: foot shade, nb:skip back}
 box(x,y,z,sx,sy,sz,col,o){o=o||{};const a=sx/2,c=sz/2,ta=a*(o.tx===undefined?1:o.tx),tc=c*(o.tz===undefined?1:o.tz),Y=y+sy,t=o.t,us=o.us||1,vs=o.vs||1,k=o.k||.82;
  this.quad([x-a,y,z+c],[x+a,y,z+c],[x+ta,Y,z+tc],[x-ta,Y,z+tc],o.f||col,o.ft===undefined?t:o.ft,us,vs,k);
  this.quad([x+a,y,z-c],[x-a,y,z-c],[x-ta,Y,z-tc],[x+ta,Y,z-tc],col,t,us,vs,k);
  this.quad([x+a,y,z+c],[x+a,y,z-c],[x+ta,Y,z-tc],[x+ta,Y,z+tc],col,t,o.uz||us,vs,k);
  this.quad([x-a,y,z-c],[x-a,y,z+c],[x-ta,Y,z+tc],[x-ta,Y,z-tc],col,t,o.uz||us,vs,k);
  this.quad([x-ta,Y,z+tc],[x+ta,Y,z+tc],[x+ta,Y,z-tc],[x-ta,Y,z-tc],o.top||col,o.tt===undefined?t:o.tt,o.us||1,o.uz||1);
  if(o.b)this.quad([x-a,y,z-c],[x+a,y,z-c],[x+a,y,z+c],[x-a,y,z+c],col,t);}
 // rings: [y,rx,rz,ox,oz,col?]; n sides; caps closed
 lathe(rings,n,col,o){o=o||{};const S=SINC[n],t=o.t===undefined?-1:o.t,P=rings.map(r=>S.map(s=>this.P((r[3]||0)+s[0]*r[1],r[0],(r[4]||0)+s[1]*(r[2]===undefined?r[1]:r[2]))));
  for(let i=0;i<rings.length-1;i++){const cc=rings[i+1][5]||col;for(let j=0;j<n;j++)this.q4(P[i][j],P[i][j+1],P[i+1][j+1],P[i+1][j],cc,t,(j/n)*(o.us||1),1-(i+1)/(rings.length-1),((j+1)/n)*(o.us||1),1-i/(rings.length-1));}
  const L=rings.length-1;for(let j=1;j<n-1;j++){if(!o.noTop&&rings[L][1]>.001)this.tri3(P[L][0],P[L][j],P[L][j+1],o.top||rings[L][5]||col,t);if(o.bot)this.tri3(P[0][0],P[0][j+1],P[0][j],col,t);}}
 tri3(a,b,c,col,t){let s=this.shade(a,b,c);const f=this.flash,r=lerp(col[0]*s,1.5,f),g=lerp(col[1]*s,1.5,f),bb=lerp(col[2]*s,1.5,f);this.vert(a,.2,.8,t,r,g,bb);this.vert(b,.8,.8,t,r,g,bb);this.vert(c,.5,.2,t,r,g,bb);}
 // flat billboard that always faces the camera
 bill(x,y,z,w,h,col,t,u0,v0,u1,v1){const r=Cam.right,l=this.lit;this.lit=false;const a=w/2;
  this.q4([x-r[0]*a,y,z-r[2]*a],[x+r[0]*a,y,z+r[2]*a],[x+r[0]*a,y+h,z+r[2]*a],[x-r[0]*a,y+h,z-r[2]*a],col,t,u0||0,v0||0,u1||1,v1||1);this.lit=l;}
 floor(x0,z0,x1,z1,y,col,t,us,vs){this.quad([x0,y,z1],[x1,y,z1],[x1,y,z0],[x0,y,z0],col,t,us,vs);}
 disc(x,y,z,r,col,n,rz){n=n||8;const S=SINC[n],c=this.P(x,y,z),l=this.lit;this.lit=false;rz=rz||r;for(let i=0;i<n;i++)this.tri3(c,this.P(x+S[i][0]*r,y,z+S[i][1]*rz),this.P(x+S[i+1][0]*r,y,z+S[i+1][1]*rz),col,-1);this.lit=l;}
 bake(){this.buf=this.buf||gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,this.buf);gl.bufferData(gl.ARRAY_BUFFER,this.v.subarray(0,this.n*V),gl.STATIC_DRAW);this.v=new Float32Array(V);return this;}
 free(){if(this.buf)gl.deleteBuffer(this.buf);this.buf=null;}
 draw(){if(!this.n)return;if(this.buf)gl.bindBuffer(gl.ARRAY_BUFFER,this.buf);else{Mesh.dyn=Mesh.dyn||gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,Mesh.dyn);gl.bufferData(gl.ARRAY_BUFFER,this.v.subarray(0,this.n*V),gl.STREAM_DRAW);}
  gl.vertexAttribPointer(0,3,gl.FLOAT,false,V*4,0);gl.vertexAttribPointer(1,3,gl.FLOAT,false,V*4,12);gl.vertexAttribPointer(2,4,gl.FLOAT,false,V*4,24);gl.drawArrays(gl.TRIANGLES,0,this.n);}
}
const solid=new Mesh(9000),glass=new Mesh(2000);
function camSet(eye,at,fov){Cam.eye=eye;Cam.at=at;if(fov)Cam.fov=fov;
 let f=[at[0]-eye[0],at[1]-eye[1],at[2]-eye[2]],l=Math.hypot(...f);f=f.map(v=>v/l);let r=[-f[2],0,f[0]];l=Math.hypot(...r)||1;r=r.map(v=>v/l);
 const u=[r[1]*f[2]-r[2]*f[1],r[2]*f[0]-r[0]*f[2],r[0]*f[1]-r[1]*f[0]],k=1/Math.tan(Cam.fov/2),asp=W/H,zn=.2,zf=900;
 Cam.right=r;Cam.fwd=f;const d=(a)=>a[0]*eye[0]+a[1]*eye[1]+a[2]*eye[2],A=(zf+zn)/(zf-zn),B=2*zf*zn/(zf-zn);
 Cam.vp=new Float32Array([r[0]*k/asp,u[0]*k,f[0]*A,f[0],r[1]*k/asp,u[1]*k,f[1]*A,f[1],r[2]*k/asp,u[2]*k,f[2]*A,f[2],-d(r)*k/asp,-d(u)*k,-d(f)*A-B,-d(f)]);}
function project(x,y,z){const m=Cam.vp,w=m[3]*x+m[7]*y+m[11]*z+m[15];if(w<.1)return [-99,-99,w];return [160+160*(m[0]*x+m[4]*y+m[8]*z+m[12])/w,120-120*(m[1]*x+m[5]*y+m[9]*z+m[13])/w,w];}
function sceneBegin(sky){gl.viewport(0,0,W,H);gl.clearColor(sky[0]*Cam.lum,sky[1]*Cam.lum,sky[2]*Cam.lum,1);gl.depthMask(true);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);solid.reset();glass.reset();}
function sceneEnd(statics,statGlass){gl.useProgram(prog);gl.uniformMatrix4fv(U.vp,false,Cam.vp);gl.uniform3fv(U.fog,Cam.fog);gl.uniform4f(U.fp,Cam.near,Cam.far,Cam.sat,Cam.lum);
 gl.disable(gl.BLEND);gl.depthMask(true);for(const s of statics||[])s.draw();solid.draw();
 gl.enable(gl.BLEND);gl.depthMask(false);for(const s of statGlass||[])s.draw();glass.draw();gl.depthMask(true);}
