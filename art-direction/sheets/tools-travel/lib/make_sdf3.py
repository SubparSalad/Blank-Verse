"""makes sdf3.c from the shared renderer: any number of parts, quicker shadows, and boat hulls"""
import sys
s=open(sys.argv[1]).read()
hull='''
// boat hull lofted from evenly spaced stations. table per station: half breadth, keel y, sheer y, z power, y power, spare
static float hull(const float*a,V l,const float*poly){
  int st=(int)a[9],n=(int)a[10];float x0=a[11],x1=a[12],th=a[13];int mode=(int)a[14];float par=a[15];const float*T=poly+2*st;
  float x=mn(x1,mx(x0,l.x)),ex=fabsf(l.x-x),u=(x-x0)/(x1-x0)*(n-1);int i=(int)u;if(i>n-2)i=n-2;if(i<0)i=0;float f=u-i,dx=(x1-x0)/(n-1);const float*A=T+6*i,*B=A+6;
  float hb=A[0]+(B[0]-A[0])*f,ky=A[1]+(B[1]-A[1])*f,sy=A[2]+(B[2]-A[2])*f,m=A[3]+(B[3]-A[3])*f,q=A[4]+(B[4]-A[4])*f;
  float dhb=(B[0]-A[0])/dx,dky=(B[1]-A[1])/dx,dsy=(B[2]-A[2])/dx;hb=mx(hb,.3f);float H=mx(sy-ky,.5f),z=fabsf(l.z);
  float r=z/hb,s=1-(l.y-ky)/H,d,gz,gy,gx;
  if(s>0){float a1=powf(r,m-1),b1=powf(s,q-1);float G=a1*r+b1*s-1;gz=m*a1/hb;gy=-q*b1/H;gx=-m*a1*r/hb*dhb+q*b1*((dky*(1-s)+dsy*s))/H;d=G/mx(sqrtf(gz*gz+gy*gy+gx*gx),1e-4f);
    float in=-mn(mx(hb-z,0),mx(l.y-ky,0));if(d<0)d=mx(d,in);}
  else{d=(z-hb)/sqrtf(1+dhb*dhb);}
  float cs=1/sqrtf(1+dsy*dsy);
  if(mode==4){float k=l.y-(sy+par);k*=cs;float q0=sqrtf(d*d+k*k)-th;return ex>0?sqrtf(mx(q0,0)*mx(q0,0)+ex*ex):q0;}
  float o=ex>0?sqrtf(mx(d,0)*mx(d,0)+ex*ex):mx(d,mx(x0-l.x,l.x-x1));
  if(mode==1)return mx(o,(l.y-(sy+par))*cs);
  if(mode==2)return mx(o+th,fabsf(l.y-(sy+par))*cs-.8f);
  if(mode==3)return mx(o+th,fabsf(l.y-par)-.8f);
  float in=mx(d+th,mx(x0+th-l.x,l.x-(x1-th)));return mx(mx(o,-in),(l.y-(sy+par))*cs);}
static float prim('''
s=s.replace('static float prim(',hull,1)
s=s.replace('  return 1e9;}\nstatic float map','  if(t==6)return hull(a,l,poly);\n  return 1e9;}\nstatic float map',1)
s=s.replace('int act[512],na=0;','int act[NM],na=0;').replace('na<512','na<NM').replace('#define NF 24','#define NF 24\n#define NM 3000')
s=s.replace('k<110&&','k<260&&')
s=s.replace('int all[512];int m=n<512?n:512;for(int k=0;k<m;k++)all[k]=k;','''int all[NM],m=0,nr[NM],mr=0;for(int k=0;k<n;k++){const float*q=P+k*NF;V c=sub(v(q[19],q[20],q[21]),p);float r=q[22]+q[2]+2,al=dot(c,l),d2=dot(c,c)-al*al;if(d2<r*r&&al>-r&&al<36+r)all[m++]=k;if(dot(c,c)<(r+8)*(r+8))nr[mr++]=k;}''')
s=s.replace('0,act,na)-map','0,nr,mr)-map').replace('),0,act,na);nn','),0,nr,mr);nn')
s=s.replace('add(p,mul(nn,h)),0,all,m)','add(p,mul(nn,h)),0,nr,mr)')
open(sys.argv[2],'w').write(s)
