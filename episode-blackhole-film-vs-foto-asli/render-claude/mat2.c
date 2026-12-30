#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#define W 1080
#define H 1920
static float cxg=540.f,cyg=800.f;
void pusat(float a,float b){cxg=a;cyg=b;}
#define CX cxg
#define CY cyg
#define R 470.f
static inline float hf(int x,int y,int z){uint32_t h=(uint32_t)x*374761393u+(uint32_t)y*668265263u+(uint32_t)z*2147483647u;h=(h^(h>>13))*1274126177u;return ((h^(h>>16))&0xffffff)/16777215.f;}
static float vn(float x,float y,float z){int X=floorf(x),Y=floorf(y),Z=floorf(z);float a=x-X,b=y-Y,c=z-Z;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c);
#define L(p,q,t) ((p)+((q)-(p))*(t))
 return L(L(L(hf(X,Y,Z),hf(X+1,Y,Z),a),L(hf(X,Y+1,Z),hf(X+1,Y+1,Z),a),b),L(L(hf(X,Y,Z+1),hf(X+1,Y,Z+1),a),L(hf(X,Y+1,Z+1),hf(X+1,Y+1,Z+1),a),b),c);}
static float fbm(float x,float y,float z,int n){float s=0,a=.5f;for(int i=0;i<n;i++){s+=a*vn(x,y,z);x=x*2.03f+1.7f;y=y*2.03f+9.2f;z=z*2.03f+3.1f;a*=.5f;}return s/(1-a*2);}
static float cell(float x,float y,float z,float t,float*o1,float*id){int X=floorf(x),Y=floorf(y),Z=floorf(z);float f1=9,f2=9;*id=0;
 for(int i=-1;i<2;i++)for(int j=-1;j<2;j++)for(int k=-1;k<2;k++){int a=X+i,b=Y+j,c=Z+k;float ph=hf(a,b,c)*6.283f;
  float dx=a+.5f+.38f*sinf(t+ph)-x,dy=b+.5f+.38f*cosf(t*1.3f+ph*2)-y,dz=c+.5f+.38f*sinf(t*.7f+ph*3)-z;float d=dx*dx+dy*dy+dz*dz;
  if(d<f1){f2=f1;f1=d;*id=ph/6.283f;}else if(d<f2)f2=d;}
 *o1=sqrtf(f1);return sqrtf(f2)-sqrtf(f1);}
static inline float cl(float v){return v<0?0:v>1?1:v;}
static void ramp(float v,float*o){static const float s[6][4]={{0,20,2,0},{.25f,120,24,2},{.5f,214,74,6},{.72f,250,132,18},{.9f,255,190,66},{1.15f,255,238,170}};
 int i=1;while(i<5&&v>s[i][0])i++;float t=cl((v-s[i-1][0])/(s[i][0]-s[i-1][0]));for(int k=0;k<3;k++)o[k]=s[i-1][k+1]+(s[i][k+1]-s[i-1][k+1])*t;}
static float es(float x){x=cl(x);return x*x*(3-2*x);}

/* P: 0 t,1 zoom,2 F1,3 F2,4 F3,5 korona,6 radius titik,7 kemunculan titik,8 hangat(F),9 tepi gelap,10 terang tengah,11 alfa bola */
static float star[W*H];static int init=0;
void gambar(const float*P,uint8_t*f){
 if(!init){for(int i=0;i<2600;i++){int x=hf(i,1,2)*(W-2),y=hf(i,3,4)*(H-2);star[y*W+x]=powf(hf(i,5,6),4)*200+25;}init=1;}
 float t=P[0],zm=P[1],F1=P[2],F2=P[3],F3=P[4],cor=P[5],rad=P[6],app=P[7],Fw=P[8],lim=P[9],bri=P[10],da=P[11];float R0=R*zm;
 float ang=t*.025f,ca=cosf(ang),sa=sinf(ang);int gone=F3>1.54f;
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float dx=x+.5f-CX,dy=y+.5f-CY,r=sqrtf(dx*dx+dy*dy);float s=star[y*W+x];float c[3]={3+s,4+s,10+s};
  float disc=cl(R0-r+.5f)*da;if(gone)disc=0;
  if(cor>0&&r>R0-1){float d=(r-R0)/zm;if(d<0)d=0;float ux=dx/(r+1e-3f),uy=dy/(r+1e-3f);
    float st=fbm(ux*7,uy*7,d/170.f-t*.16f,4);st=powf(cl((st-.3f)*2.1f),2.2f);
    float wisp=fbm(ux*22+fbm(ux*3,uy*3,d/60.f,3)*3,uy*22,d/90.f-t*.3f,3);
    float g=.95f*expf(-d/16.f)+st*.8f*expf(-d/150.f)+.22f*expf(-d/90.f)*wisp;g*=cor;
    c[0]+=255*g;c[1]+=128*g*(.55f+.45f*expf(-d/60.f));c[2]+=34*g*expf(-d/110.f);}
  if(disc>0){float px=dx/R0,py=dy/R0,q=px*px+py*py;float pz=q<1?sqrtf(1-q):0;float X=px*ca+pz*sa,Z=-px*sa+pz*ca,mu=pz;
    float m0=60+75*powf(mu,.55f);float col[3]={m0*1.25f,m0*.72f,m0*.35f};
    if(app>0){
     float wx=fbm(X*9,py*9,Z*9+t*.1f,3)-.5f,f1,id;float g=cell(X*34+wx*1.6f,py*34+wx*1.6f,Z*34-wx,t*1.1f,&f1,&id);g=cl(g*2.2f);
     float u=py*zm+.22f*px*zm+(fbm(px*4,py*4,3,2)-.5f)*.12f;
     float W1=es((Fw-u)/.07f+.5f),A1=es((F1-u)/.07f+.5f),A2=es((F2-u)/.07f+.5f),A3=es((F3-u)/.07f+.5f);
     float m1=255*cl(.12f+.8f*g);float p0[3]={col[0],col[1],col[2]},p1[3]={m1*.95f,m1*.95f,m1};
     float gr=rad>1.25f?1:cl((rad-f1)/.05f+.5f)*(id<app);
     float full[3]={0,0,0};
     if(W1>0&&A1<1){float big=fbm(X*5.5f+t*.02f,py*5.5f,Z*5.5f,4)-.5f;float fine=fbm(X*70,py*70,Z*70+t*.6f,2)-.5f;
      float v=.66f+.24f*g+big*.55f+fine*.16f;
      static const float S[7][3]={{.30f,-.34f,.050f},{.40f,-.31f,.030f},{.46f,-.33f,.016f},{-.42f,.30f,.038f},{-.33f,.33f,.022f},{.10f,.42f,.018f},{-.15f,-.27f,.014f}};
      float sp=0;for(int i=0;i<7;i++){float a0=S[i][0]*1.4f,b0=S[i][1],w=S[i][2],sx=sinf(a0)*cosf(b0),sy=sinf(b0),sz=cosf(a0)*cosf(b0);
       float e=sqrtf((X-sx)*(X-sx)+(py-sy)*(py-sy)+(Z-sz)*(Z-sz));if(e>w*3)continue;e+=(fbm(X*45,py*45,Z*45,3)-.5f)*w*1.1f;
       float p2=.42f*cl((w*1.9f-e)/(w*.35f))+.45f*cl((w-e)/(w*.3f));if(p2>sp)sp=p2;}
      v*=1-sp*lim;float L=.56f+.44f*powf(mu,.55f);v*=bri*(1+(L-1)*lim);v+=.14f*powf(1-mu,6)*lim;ramp(v,full);}
     static const float gl[3]={255,190,90};float ff[4]={F1,F2,F3,Fw},e=0;for(int k=0;k<4;k++)if(ff[k]>-1.54f&&ff[k]<1.54f*zm){float z=(u-ff[k])/.035f;e+=expf(-z*z);}
     for(int k=0;k<3;k++){float v=p0[k]+(p1[k]-p0[k])*gr;v+=(full[k]-v)*W1;v+=(p1[k]-v)*A1;v+=(p0[k]-v)*A2;v+=(c[k]-v)*A3;col[k]=v+gl[k]*e*.8f;}}
    for(int k=0;k<3;k++)c[k]=c[k]*(1-disc)+col[k]*disc;}
  float nz=(hf(x,y,7)-.5f)*2.2f;
  for(int k=0;k<3;k++){float v=c[k]+nz;f[(y*W+x)*3+k]=v<0?0:v>255?255:v;}}
}

void peta(const float*P,float*f1o,float*f2o,float*ido){float t=P[0],R0=R*P[1],ang=t*.025f,ca=cosf(ang),sa=sinf(ang);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float px=(x+.5f-CX)/R0,py=(y+.5f-CY)/R0,q=px*px+py*py,pz=q<1?sqrtf(1-q):0;float X=px*ca+pz*sa,Z=-px*sa+pz*ca;
  float wx=fbm(X*9,py*9,Z*9+t*.1f,3)-.5f,f1,id;float g=cell(X*34+wx*1.6f,py*34+wx*1.6f,Z*34-wx,t*1.1f,&f1,&id);int i=y*W+x;f1o[i]=f1;f2o[i]=f1+g;ido[i]=id;}}
