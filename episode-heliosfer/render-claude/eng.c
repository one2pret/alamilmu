#include <math.h>
#include <string.h>
#define W 1080
#define H 1920
static float A[H*W*3],Q[(H/4)*(W/4)*3],T[(H/4)*(W/4)*3];
static inline float ss(float a,float b,float x){x=(x-a)/(b-a);x=x<0?0:x>1?1:x;return x*x*(3-2*x);}
static inline float hs(unsigned i){i+=0x9e3779b9;i^=i>>16;i*=0x85ebca6b;i^=i>>13;i*=0xc2b2ae35;i^=i>>16;i*=0x27d4eb2f;i^=i>>15;return (i>>8)/16777216.f;}
static inline void sp(float x,float y,float s,float r,float g,float b){
 int R=s>2.2?4:s>1.2?3:s>.852f?2:1,X=(int)floorf(x),Y=(int)floorf(y);
 if(X<R||Y<R||X>=W-R||Y>=H-R)return;float k=-0.5f/(s*s),wx[9];for(int i=-R;i<=R;i++){float d=X+i+.5f-x;wx[i+R]=expf(k*d*d);}
 float e=1;if(R==2&&s<1.f){e=(s-.852f)/.148f;wx[0]*=e;wx[4]*=e;}
 for(int j=-R;j<=R;j++){float d=Y+j+.5f-y,w=expf(k*d*d);if(R==2&&(j==2||j==-2))w*=e;float*p=A+((Y+j)*W+X-R)*3;for(int i=0;i<=2*R;i++,p+=3){float q=w*wx[i];p[0]+=q*r;p[1]+=q*g;p[2]+=q*b;}}
}
static void blur(float*a,float*t,int w,int h,int r){
 float n=1.f/(2*r+1);static float col[W*3];int m=w*3;
 for(int y=0;y<h;y++)for(int c=0;c<3;c++){float s=0;float*p=a+y*m+c,*q=t+y*m+c;for(int x=0;x<=r;x++)s+=p[x*3];
  for(int x=0;x<w;x++){q[x*3]=s*n;s+=(x+r+1<w?p[(x+r+1)*3]:0)-(x-r>=0?p[(x-r)*3]:0);}}
 memset(col,0,sizeof col);for(int y=0;y<=r;y++)for(int i=0;i<m;i++)col[i]+=t[y*m+i];
 for(int y=0;y<h;y++){for(int i=0;i<m;i++)a[y*m+i]=col[i]*n;if(y+r+1<h)for(int i=0;i<m;i++)col[i]+=t[(y+r+1)*m+i];if(y-r>=0)for(int i=0;i<m;i++)col[i]-=t[(y-r)*m+i];}
}
#define AL .46f
static inline float rad(float c){return 115.f*powf(2.f/(1.0004f+c),AL);}
static float t;
static inline float wav(float th,float ph){return 1+.016f*sinf(ph*5+th*7-t*1.1f)+.012f*sinf(ph*9-th*12+t*.8f)+.010f*sinf(ph*3+th*17-t*1.6f);}
float hel_r(float x,float y,float z,float tt){t=tt;float r=sqrtf(x*x+y*y+z*z);return rad(x/r)*wav(acosf(x/r),atan2f(z,y));}
static const float*P;static float cx,cy,S,D;
static inline int prj(float x,float y,float z,float*px,float*py,float*k){
 x-=P[9];y-=P[10];z-=P[11];float d=x*P[0]+y*P[1]+z*P[2],q=D-d;if(q<D*.06f)return 0;*k=D/q;float s=S**k;
 *px=cx+s*(x*P[3]+y*P[4]+z*P[5]);*py=cy-s*(x*P[6]+y*P[7]+z*P[8]);return *px>3&&*py>3&&*px<W-4&&*py<H-4;}
/* P:0 d,3 r,6 u,9 target,12 S,13 cx,14 cy,15 shell,16 wind,17 sheath,18 ism,19 cr,20 t,21 form */
void render(const float*pp,unsigned char*out){
 P=pp;S=P[12];cx=P[13];cy=P[14];D=2600.f/S;t=P[20];memset(A,0,sizeof A);float px,py,k;
 for(int i=0;i<1500;i++){float z=2*hs(i*7+1)-1,a=6.28318f*hs(i*7+2),q=sqrtf(1-z*z),x=q*cosf(a),y=q*sinf(a);
  float d=-(x*P[0]+y*P[1]+z*P[2]);if(d<.3f)continue;px=540+1700*(x*P[3]+y*P[4]+z*P[5])/d;py=960-1700*(x*P[6]+y*P[7]+z*P[8])/d;
  float b=.2f+1.2f*powf(hs(i*7+3),5);b*=.75f+.25f*sinf(t*1.3f+i);sp(px,py,.8f,b*.85f,b*.9f,b);}
 /* selubung heliopause */
 if(P[15]>.01f)for(int i=0;i<330000;i++){
  float u=hs(i*3+5),e=fmodf(hs(i*3+6)+t*.006f*(1+hs(i+77)),1.f),ph=6.28318f*u;
  float th=2.78f*powf(e,.72f),c=cosf(th),s=sinf(th),r=rad(c)*wav(th,ph);
  if(P[21]<1){float j=hs(i+31);r*=P[21]+(1-P[21])*(.25f+.5f*j);}
  float X=r*c,y=r*s*cosf(ph),z=r*s*sinf(ph);
  if(!prj(X,y,z,&px,&py,&k))continue;
  float dr=AL*s/(1.0004f+c),nx=c+dr*s,ns=s-dr*c,nl=1/sqrtf(nx*nx+ns*ns);nx*=nl;ns*=nl;
  float nv=fabsf(nx*P[0]+ns*cosf(ph)*P[1]+ns*sinf(ph)*P[2]),f=1-nv;f=f*f;
  float wisp=.5f+.5f*sinf(ph*7+2.2f*sinf(th*5-t*.35f)+th*3);wisp=.35f+.9f*wisp*wisp*wisp;
  float fade=1-ss(150,420,-X),g=ss(-160,110,X);
  float I=P[15]*(.055f+.50f*f)*wisp*fade*(.5f+hs(i+9))*(S>4?sqrtf(4/S):1)*(k>3?3:k);
  sp(px,py,k>2?1.5f:.85f,I*(.16f+.18f*g),I*(.42f+.38f*g),I*(.98f));}
 /* selubung dalam (heliosheath) */
 if(P[17]>.01f)for(int i=0;i<90000;i++){float e=fmodf(hs(i*3+500005)+t*.02f*(.6f+hs(i+5)),1.f),ph=6.28318f*hs(i*3+500006),th=2.7f*powf(e,.8f),c=cosf(th),s=sinf(th);
  float r=rad(c)*(.74f+.25f*hs(i*3+500007));float X=r*c;if(!prj(X,r*s*cosf(ph),r*s*sinf(ph),&px,&py,&k))continue;
  float I=P[17]*.13f*(1-ss(120,380,-X))*(.4f+hs(i+3));sp(px,py,.8f,I*.42f,I*.5f,I*.95f);}
 /* angin surya */
 if(P[16]>.01f)for(int i=0;i<150000;i++){float z=2*hs(i*4+900001)-1,a=6.28318f*hs(i*4+900002),q=sqrtf(1-z*z);
  float r=fmodf(hs(i*4+900003)*86+t*8.5f,86.f);float zb=ss(3.2f,13,S);
  if(!prj(r*q*cosf(a),r*q*sinf(a),r*z,&px,&py,&k))continue;
  float pul=.5f+.5f*sinf(r*.42f-t*3.57f+.9f*sinf(a*2+z*3)+.6f*sinf(z*7));pul=.16f+1.15f*pul*pul*pul;
  float ker=r<18?.10f+.9f*r/18:1.f;
  float I=P[16]*pul*(.3f+.9f*hs(i+1))*ss(.6f,4,r)*ker*(.17f+.72f*zb)*(1-ss(50-18*zb,86-34*zb,r)),g=ss(5,60,r),r2=r-(.9f-.6f*zb),qx,qy;
  float R_=I*(1.f-.62f*g),G_=I*(.66f-.08f*g),B_=I*(.22f+.64f*g);sp(px,py,.8f+.2f*zb,R_,G_,B_);
  if(r2>0&&prj(r2*q*cosf(a),r2*q*sinf(a),r2*z,&qx,&qy,&k)){sp(qx,qy,.8f,R_*.45f,G_*.45f,B_*.45f);sp((px+qx)*.5f,(py+qy)*.5f,.8f,R_*.7f,G_*.7f,B_*.7f);}}
 /* gas antarbintang */
 if(P[18]>.01f)for(int i=0;i<16000;i++){float y=(hs(i*5+3)-.5f)*760,z=(hs(i*5+4)-.5f)*760,x=330-fmodf(hs(i*5+1)*900+t*22,900.f);
  float r=sqrtf(x*x+y*y+z*z)+.01f,c=x/r,R=rad(c<-.985f?-.985f:c);float s=r/R;if(s<1.5f){float e=(1.5f-s);y*=1+e*.5f;z*=1+e*.5f;r=sqrtf(x*x+y*y+z*z);R=rad(x/r<-.985f?-.985f:x/r);if(r<R*1.03f)continue;}
  if(!prj(x,y,z,&px,&py,&k))continue;float I=P[18]*.26f*(.3f+hs(i+8))*(k>2?2:k)*(1-ss(200,330,x));for(int m=0;m<2;m++)sp(px,py-m*1.6f,.8f,I*.5f*(1-m*.22f),I*.52f*(1-m*.22f),I*.62f*(1-m*.22f));}
 /* sinar kosmik: 70% tertahan, 30% lolos */
 if(P[19]>.01f)for(int i=0;i<330;i++){float T0=2.1f+1.3f*hs(i*11+1),ph=t/T0+hs(i*11+2);int cy_=(int)ph;float f=ph-cy_;unsigned h=i*131+cy_*7919;
  float z=2*hs(h+1)-1,a=6.28318f*hs(h+2),q=sqrtf(1-z*z),dx=q*cosf(a),dy=q*sinf(a),dz=z;if(dx<-.55f)dx=-dx;
  float tx=(hs(h+3)-.5f)*130-10,ty=(hs(h+4)-.5f)*130,tz=(hs(h+5)-.5f)*130,L=330;
  int pass=hs(h+6)<.30f;float hit=-1;
  for(int m=0;m<=66;m++){float u=m*5.f;float x=tx+dx*(L-u),y=ty+dy*(L-u),zz=tz+dz*(L-u),r=sqrtf(x*x+y*y+zz*zz);if(r<rad(x/r)){hit=u;break;}}
  float hx=tx+dx*(L-hit),hy=ty+dy*(L-hit),hz=tz+dz*(L-hit),hr=sqrtf(hx*hx+hy*hy+hz*hz);
  float nx=hx/hr+.25f,ny=hy/hr,nz=hz/hr,nn=1/sqrtf(nx*nx+ny*ny+nz*nz);nx*=nn;ny*=nn;nz*=nn;
  float vn=-(dx*nx+dy*ny+dz*nz),rx=-dx-1.75f*vn*nx,ry=-dy-1.75f*vn*ny,rz=-dz-1.75f*vn*nz;
  float u=f*560;
  for(int m=0;m<34;m++){float v=u-m*1.25f;if(v<0||hit<0)break;float x,y,zz,I=P[19]*.85f*(1-m/34.f)*ss(0,60,v);
   if(v<hit||pass){x=tx+dx*(L-v);y=ty+dy*(L-v);zz=tz+dz*(L-v);if(pass&&v>hit)I*=.8f*(1-ss(150,230,v-hit));}
   else{float w=v-hit;x=hx+rx*w;y=hy+ry*w;zz=hz+rz*w;I*=(1-ss(10,75,w));}
   if(I<.01f||!prj(x,y,zz,&px,&py,&k))continue;sp(px,py,m==0?1.6f:1.0f,I,I*.42f,I*.34f);}
  if(!pass&&hit>=0&&u>hit&&u<hit+70&&prj(hx,hy,hz,&px,&py,&k)){float g=1-(u-hit)/70;float I=P[19]*g*g*1.6f;sp(px,py,2.6f,I,I*.55f,I*.5f);}}
 int w4=W/4,h4=H/4;
 for(int y=0;y<h4;y++)for(int x=0;x<w4;x++)for(int c=0;c<3;c++){float v=0;for(int j=0;j<4;j++)for(int i=0;i<4;i++)v+=A[((y*4+j)*W+x*4+i)*3+c];Q[(y*w4+x)*3+c]=v/16;}
 if(prj(0,0,0,&px,&py,&k)){float s=5+S*.55f;for(int y=0;y<h4;y++)for(int x=0;x<w4;x++){float dx=x*4+2-px,dy=y*4+2-py,r=(dx*dx+dy*dy)/(s*s);if(r>400)continue;float v=1.5f/(1+r*.9f)-1.5f/361;if(v<0)continue;float*q=Q+(y*w4+x)*3;q[0]+=v;q[1]+=v*.72f;q[2]+=v*.3f;}}
 blur(Q,T,w4,h4,2);blur(Q,T,w4,h4,4);blur(Q,T,w4,h4,7);
 unsigned rs=2463534242u+(unsigned)(t*6007);
 for(int y=0;y<H;y++){float v=(y+.5f)/4-.5f;int y0=(int)floorf(v);float fy=v-y0;int y1=y0+1;y0=y0<0?0:y0;y1=y1>=h4?h4-1:y1;
  float dk=1-(.45f+.3f*ss(5,12,S))*ss(1130,1200,y)*(1-ss(1250,1400,y));dk*=1-.45f*ss(290,345,y)*(1-ss(410,470,y));
  for(int x=0;x<W;x++){float u=(x+.5f)/4-.5f;int x0=(int)floorf(u);float fx=u-x0;int x1=x0+1;x0=x0<0?0:x0;x1=x1>=w4?w4-1:x1;
   float*a=Q+(y0*w4+x0)*3,*b=Q+(y0*w4+x1)*3,*e=Q+(y1*w4+x0)*3,*f=Q+(y1*w4+x1)*3,*p=A+(y*W+x)*3;unsigned char*o=out+(y*W+x)*4;
   rs^=rs<<13;rs^=rs>>17;rs^=rs<<5;float nz=((rs&65535)/65536.f-.5f)*1.6f;
   for(int c=0;c<3;c++){float g=(a[c]*(1-fx)+b[c]*fx)*(1-fy)+(e[c]*(1-fx)+f[c]*fx)*fy;float v=(p[c]+1.05f*g)*dk;v=v/(1+v*.55f);v=sqrtf(v)*.35f+v*.65f;v=(v+(c==2?.016f:c==1?.009f:.007f))*255+nz;o[2-c]=v<0?0:v>255?255:(unsigned char)v;}
   o[3]=255;}}
}
