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
static const float*P;static float cx,cy,S,D,t;
static inline int prj(float x,float y,float z,float*px,float*py,float*k){
 x-=P[9];y-=P[10];z-=P[11];float d=x*P[0]+y*P[1]+z*P[2],q=D-d;if(q<D*.08f)return 0;*k=D/q;float s=S**k;
 *px=cx+s*(x*P[3]+y*P[4]+z*P[5]);*py=cy-s*(x*P[6]+y*P[7]+z*P[8]);return *px>5&&*py>5&&*px<W-6&&*py<H-6;}
static inline float gs(unsigned i){return hs(i)+hs(i+17)+hs(i+31)-1.5f;}
/* P:0 d,3 r,6 u,9 target,12 S,13 cx,14 cy,15 T(jt th),16 gal,17 gelap bawah,18 lokal,19 sudut Matahari,20 t */
#define WS (6.2831853f/230.f)
#define PIT 4.45f /* 1/tan(12.7 der) */
void render(const float*pp,unsigned char*out){
 P=pp;S=P[12];cx=P[13];cy=P[14];D=2600.f/S;t=P[20];float TT=P[15];memset(A,0,sizeof A);float px,py,k;
 for(int i=0;i<900;i++){float b=.12f+.8f*powf(hs(i*7+3),6);sp(6+hs(i*7+1)*(W-13),6+hs(i*7+2)*(H-13),.8f,b*.85f,b*.9f,b);}
 float pat=-.85f*WS*TT; /* pola lengan, searah putaran */
 float g0=.78f*P[16]*(S<30?1.f:powf(30.f/S,.35f));float sg=.82f+.23f*ss(18,110,S);
 for(int i=0;i<620000;i++){
  float u=hs(i*4+1),r=-10.5f*logf(1-u*.992f)+2.f*hs(i*4+9);if(r>52)continue;
  float a=6.2831853f*hs(i*4+2)-WS*26.f/sqrtf(r*r+12.f)*TT,z=.55f*gs(i*4+3)*(1+3.f*expf(-r*.35f));
  float x=r*cosf(a),y=r*sinf(a);if(!prj(x,y,z,&px,&py,&k))continue;
  float ps=a-pat-PIT*logf((r+.5f)/26.f)-.55f+.28f*sinf(r*.55f+a*2),c4=.5f+.5f*cosf(4*ps),c2=.5f+.5f*cosf(2*ps);
  float arm=powf(c4,3.2f)*(.55f+.75f*c2)*ss(8,15,r);
  float dust=.5f+.5f*cosf(4*ps+1.15f);dust=1-.55f*powf(dust,6)*ss(9,15,r);
  float fall=1-ss(36,52,r),warm=1-ss(5,24,r);
  float cl=.55f+.9f*powf(.5f+.5f*sinf(a*9-ps*13+r*1.7f),2);
  float I=g0*(.085f+.95f*arm*cl)*dust*fall*(.3f+1.4f*powf(hs(i+3),3));I*=1-.55f*(1-ss(3,13,r));I+=g0*.05f*expf(-r*.16f);
  int hii=(hs(i*4+77)>.988f)&&arm>.45f;
  float R=.62f+.38f*warm,G=.76f+.02f*warm,B=1.f-.48f*warm;if(hii){R=1.f;G=.42f;B=.55f;I*=2.6f;}
  sp(px,py,sg+(k>1.6f?(k>3?1.f:(k-1.6f)/1.4f)*.5f:0.f),I*R,I*G,I*B);}
 /* batang dan tonjolan pusat */
 float ba=P[21]+pat,cb=cosf(ba),sb=sinf(ba);
 if(P[16]>.01f)for(int i=0;i<120000;i++){float x,y,z;
  if(i%5<3){x=10.5f*gs(i*3+1);y=2.0f*gs(i*3+2);z=1.5f*gs(i*3+3);if(fabsf(x)>13)continue;}
  else{x=3.8f*gs(i*3+1);y=3.8f*gs(i*3+2);z=3.4f*gs(i*3+3);}
  if(!prj(x*cb-y*sb,x*sb+y*cb,z,&px,&py,&k))continue;float I=g0*.036f*(.4f+hs(i+5));sp(px,py,sg,I,I*.80f,I*.50f);}
 /* bintang tetangga: bergerak bersama Matahari */
 if(P[18]>.01f){float sa=P[19],X=26*cosf(sa),Y=26*sinf(sa);for(int i=0;i<70000;i++){
  float x=6*hs(i*5+1)-3,y=6*hs(i*5+2)-3,zz=.9f*(hs(i*5+3)-.5f),l=sqrtf(x*x+y*y);if(l>3||!prj(X+x,Y+y,zz,&px,&py,&k))continue;
  float b=powf(hs(i*5+4),7),I=P[18]*(.13f+1.7f*b)*(.85f+.15f*sinf(t*1.7f+i))*(1-ss(1.6f,3.f,l)),w=hs(i*5+7);
  sp(px,py,.8f+1.0f*b,I*(.72f+.28f*w),I*(.80f+.02f*w),I*(1.f-.35f*w));}}
 int w4=W/4,h4=H/4;
 for(int y=0;y<h4;y++)for(int x=0;x<w4;x++)for(int c=0;c<3;c++){float v=0;for(int j=0;j<4;j++)for(int i=0;i<4;i++)v+=A[((y*4+j)*W+x*4+i)*3+c];Q[(y*w4+x)*3+c]=v/16;}
 blur(Q,T,w4,h4,2);blur(Q,T,w4,h4,4);blur(Q,T,w4,h4,7);
 unsigned rs=2463534242u+(unsigned)(t*6007);
 for(int y=0;y<H;y++){float v=(y+.5f)/4-.5f;int y0=(int)floorf(v);float fy=v-y0;int y1=y0+1;y0=y0<0?0:y0;y1=y1>=h4?h4-1:y1;
  float dk=1-P[17]*.55f*ss(1130,1200,y)*(1-ss(1250,1400,y));dk*=1-.55f*ss(290,345,y)*(1-ss(465,530,y));
  for(int x=0;x<W;x++){float u=(x+.5f)/4-.5f;int x0=(int)floorf(u);float fx=u-x0;int x1=x0+1;x0=x0<0?0:x0;x1=x1>=w4?w4-1:x1;
   float*a=Q+(y0*w4+x0)*3,*b=Q+(y0*w4+x1)*3,*e=Q+(y1*w4+x0)*3,*f=Q+(y1*w4+x1)*3,*p=A+(y*W+x)*3;unsigned char*o=out+(y*W+x)*4;
   rs^=rs<<13;rs^=rs>>17;rs^=rs<<5;float nz=((rs&65535)/65536.f-.5f)*1.6f;
   for(int c=0;c<3;c++){float g=(a[c]*(1-fx)+b[c]*fx)*(1-fy)+(e[c]*(1-fx)+f[c]*fx)*fy;float v=(p[c]+1.05f*g)*dk;v=v/(1+v*.55f);v=sqrtf(v)*.35f+v*.65f;v=(v+(c==2?.016f:c==1?.009f:.007f))*255+nz;o[2-c]=v<0?0:v>255?255:(unsigned char)v;}
   o[3]=255;}}
}
