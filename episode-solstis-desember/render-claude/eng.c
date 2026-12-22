#include <math.h>
#include <stdlib.h>
#include <string.h>
#define W 1080
#define H 1920
static float A[H*W*3],Q[(H/4)*(W/4)*3],T[(H/4)*(W/4)*3];
static inline float ss(float a,float b,float x){x=(x-a)/(b-a);x=x<0?0:x>1?1:x;return x*x*(3-2*x);}
static inline float hs(unsigned i){i=(i^61)^(i>>16);i*=9;i^=i>>4;i*=0x27d4eb2d;i^=i>>15;return (i&0xffffff)/16777216.f;}
static inline void sp(float x,float y,float s,float r,float g,float b){
 int R=s>1.2?2:1,X=(int)floorf(x),Y=(int)floorf(y);
 if(X<R||Y<R||X>=W-R||Y>=H-R)return; float k=-0.5f/(s*s);
 float wx[5];for(int i=-R;i<=R;i++){float d=X+i+.5f-x;wx[i+R]=expf(k*d*d);}
 for(int j=-R;j<=R;j++){float d=Y+j+.5f-y,w=expf(k*d*d);float*p=A+((Y+j)*W+X-R)*3;for(int i=0;i<=2*R;i++,p+=3){float q=w*wx[i];p[0]+=q*r;p[1]+=q*g;p[2]+=q*b;}}
}
static void blur(float*a,float*t,int w,int h,int r){
 float n=1.f/(2*r+1);
 for(int y=0;y<h;y++)for(int c=0;c<3;c++){float s=0;float*p=a+y*w*3+c,*q=t+y*w*3+c;for(int x=-r;x<=r;x++)s+=(x>=0&&x<w)?p[x*3]:0;
  for(int x=0;x<w;x++){q[x*3]=s*n;s+=(x+r+1<w?p[(x+r+1)*3]:0)-(x-r>=0?p[(x-r)*3]:0);}}
 static float col[W*3];memset(col,0,sizeof col);int m=w*3;
 for(int y=-r;y<=r;y++)if(y>=0&&y<h)for(int i=0;i<m;i++)col[i]+=t[y*m+i];
 for(int y=0;y<h;y++){for(int i=0;i<m;i++)a[y*m+i]=col[i]*n;
  if(y+r+1<h)for(int i=0;i<m;i++)col[i]+=t[(y+r+1)*m+i]; if(y-r>=0)for(int i=0;i<m;i++)col[i]-=t[(y-r)*m+i];}
}
/* P: 0-2 C, 3-5 right, 6-8 up, 9 R,10 cx,11 cy,12 D,13 lon0(rad),14 region,15 tint,16 scatter,17 rays,18 t,19 dim */
void render(int n,const float*la,const float*lo,const int*kd,const int*rg,const float*P,unsigned char*out){
 memset(A,0,sizeof A);memset(Q,0,sizeof Q);
 const float*C=P,*X=P+3,*U=P+6;float R=P[9],cx=P[10],cy=P[11],D=P[12],l0=P[13],reg=P[14],tint=P[15],sc=P[16],t=P[18];
 const float s=0.39779f,c=0.91748f;
 #define PRJ(x,y,z) float d=x*C[0]+y*C[1]+z*C[2],k=(D-1.f/D)/(D-d)*sqrtf(1)*R; k=R*sqrtf(D*D-1)/(D-d);float px=cx+k*(x*X[0]+y*X[1]+z*X[2]),py=cy-k*(x*U[0]+y*U[1]+z*U[2]);
 for(int i=0;i<1100;i++){float z=2*hs(i*7+1)-1,a=6.28318f*hs(i*7+2),q=sqrtf(1-z*z),x=q*cosf(a),y=q*sinf(a);
  float d=-(x*C[0]+y*C[1]+z*C[2]);if(d<.25f)continue;float px=540+1500*(x*X[0]+y*X[1]+z*X[2])/d,py=900-1500*(x*U[0]+y*U[1]+z*U[2])/d;
  float dx=px-cx,dy=py-cy;if(dx*dx+dy*dy<R*R)continue;float b=.22f+1.1f*powf(hs(i*7+3),4);b*=.75f+.25f*sinf(t*1.3f+i);sp(px,py,.8f,b*.8f,b*.9f,b);}
 float sg=R<450?.85f:.85f+.55f*ss(450,1000,R), base=.24f+.42f*ss(330,900,R);
 for(int i=0;i<n;i++){ float w=rg[i]?reg:1.f;if(w<.01f)continue;
  float cl=cosf(la[i]),sl=sinf(la[i]),h=lo[i]-l0,u=cl*cosf(h),y=cl*sinf(h);
  float x=-s*sl+c*u,z=c*sl+s*u; float lit=x;
  float rr=1; if(sc>0){float v=hs(i+99);rr=1+sc*(.15f+v)*1.1f;}
  if(!rg[i]&&kd[i]==0&&(i&1)&&R<600)w*=1;
  float xx=x*rr,yy=y*rr,zz=z*rr;float dd=x*C[0]+y*C[1]+z*C[2];if(dd<1.f/D)continue;
  PRJ(xx,yy,zz) if(px<2||py<2||px>W-3||py>H-3)continue;
  float day=ss(-.09f,.16f,lit),edge=ss(1.f/D,1.f/D+.12f,dd);
  float I=w*base*(.65f+.6f*hs(i))*(.92f+.08f*sinf(t*2.1f+i*.7f));
  float r,g,b,L;
  if(kd[i]==0){r=.030f;g=.105f;b=.20f;L=day*(.75f+.45f*lit)+.13f;}
  else if(kd[i]==1){r=.30f;g=.32f;b=.33f;L=day*(.6f+.5f*lit)+.07f;}
  else{r=.62f;g=.59f;b=.53f;L=(day*(.8f+.4f*lit)+.09f)*(1+.9f*(1-reg))*(1-.80f*reg);
   if(tint>0){float q=ss(-.006f,.006f,sl);float R2=.60f*(1-q)+.13f*q,G2=.37f*(1-q)+.38f*q,B2=.07f*(1-q)+.66f*q;r+=(R2-r)*tint;g+=(G2-g)*tint;b+=(B2-b)*tint;L*=1+.1f*tint;}}
  I*=L*edge*(1-.6f*(sc>1?1:sc)); sp(px,py,sg,I*r,I*g,I*b);}
 if(P[17]>.01f)for(int i=0;i<950;i++){float q=1.75f*sqrtf(hs(i*5+11)),a=6.28318f*hs(i*5+12),y=q*cosf(a),z=q*sinf(a);
  float end=q<1?sqrtf(1-q*q):-2.6f,len=3.4f-end,f=fmodf(hs(i*5+13)*len+t*(.42f+.12f*hs(i*5+14)),len),x=3.4f-f;
  float al=P[17]*(.25f+.75f*hs(i*5+15))*ss(0,.5f,f)*(q<1?1:ss(0,.7f,len-f)*.35f);
  for(int m=0;m<9;m++){float xm=x+m*.012f;PRJ(xm,y,z) float ax=(px-cx)/R,ay=(py-cy)/R;if(d<0&&ax*ax+ay*ay<1)continue;float v=al*.8f*(1-m/9.f);sp(px,py,1.f,v,v*.76f,v*.32f);}}
 int w4=W/4,h4=H/4;
 for(int y=0;y<h4;y++)for(int x=0;x<w4;x++)for(int k=0;k<3;k++){float v=0;for(int j=0;j<4;j++)for(int i=0;i<4;i++)v+=A[((y*4+j)*W+x*4+i)*3+k];Q[(y*w4+x)*3+k]=v/16;}
 blur(Q,T,w4,h4,3);blur(Q,T,w4,h4,5);blur(Q,T,w4,h4,7);
 float gl=1-(sc>1?1:sc);
 for(int y=0;y<h4;y++)for(int x=0;x<w4;x++){float dx=(x*4+2-cx)/R,dy=-(y*4+2-cy)/R,r=sqrtf(dx*dx+dy*dy);if(r>1.35f||r<.75f)continue;
  float e=r>1?expf(-(r-1)*13):expf(-(1-r)*16);float lx=(dx*X[0]+dy*U[0])/r+C[0]*.12f;e*=(.03f+.33f*ss(-.12f,.5f,lx))*gl;float*q=Q+(y*w4+x)*3;q[0]+=e*.22f;q[1]+=e*.55f;q[2]+=e;}
 unsigned rs=2463534242u+(unsigned)(t*6007);
 for(int y=0;y<H;y++){float v=(y+.5f)/4-.5f;int y0=(int)floorf(v);float fy=v-y0;int y1=y0+1;y0=y0<0?0:y0;y1=y1>=h4?h4-1:y1;
  float dk=1-P[19]*ss(1090,1240,y);dk*=1-P[19]*.5f*(1-ss(330,640,y));
  for(int x=0;x<W;x++){float u=(x+.5f)/4-.5f;int x0=(int)floorf(u);float fx=u-x0;int x1=x0+1;x0=x0<0?0:x0;x1=x1>=w4?w4-1:x1;
   float*a=Q+(y0*w4+x0)*3,*b=Q+(y0*w4+x1)*3,*e=Q+(y1*w4+x0)*3,*f=Q+(y1*w4+x1)*3,*p=A+(y*W+x)*3;unsigned char*o=out+(y*W+x)*4;
   rs^=rs<<13;rs^=rs>>17;rs^=rs<<5;float nz=((rs&65535)/65536.f-.5f)*1.6f;
   for(int k=0;k<3;k++){float g=(a[k]*(1-fx)+b[k]*fx)*(1-fy)+(e[k]*(1-fx)+f[k]*fx)*fy;float v=(p[k]+.8f*g)*dk;v=v/(1+v*.55f);v=sqrtf(v)*(.35f)+v*.65f;v=(v+ (k==2?.018f:k==1?.010f:.007f))*255+nz;o[2-k]=v<0?0:v>255?255:(unsigned char)v;}
   o[3]=255;}}
}
