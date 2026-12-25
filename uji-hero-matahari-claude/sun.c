#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#define W 1080
#define H 1920
#define CX 540.f
#define CY 1090.f
#define R 470.f
static inline float hf(int x,int y,int z){uint32_t h=(uint32_t)x*374761393u+(uint32_t)y*668265263u+(uint32_t)z*2147483647u;h=(h^(h>>13))*1274126177u;return ((h^(h>>16))&0xffffff)/16777215.f;}
static float vn(float x,float y,float z){int X=floorf(x),Y=floorf(y),Z=floorf(z);float a=x-X,b=y-Y,c=z-Z;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c);
#define L(p,q,t) ((p)+((q)-(p))*(t))
 return L(L(L(hf(X,Y,Z),hf(X+1,Y,Z),a),L(hf(X,Y+1,Z),hf(X+1,Y+1,Z),a),b),L(L(hf(X,Y,Z+1),hf(X+1,Y,Z+1),a),L(hf(X,Y+1,Z+1),hf(X+1,Y+1,Z+1),a),b),c);}
static float fbm(float x,float y,float z,int n){float s=0,a=.5f;for(int i=0;i<n;i++){s+=a*vn(x,y,z);x=x*2.03f+1.7f;y=y*2.03f+9.2f;z=z*2.03f+3.1f;a*=.5f;}return s/(1-a*2);}
static float cell(float x,float y,float z,float t){int X=floorf(x),Y=floorf(y),Z=floorf(z);float f1=9,f2=9;
 for(int i=-1;i<2;i++)for(int j=-1;j<2;j++)for(int k=-1;k<2;k++){int a=X+i,b=Y+j,c=Z+k;float ph=hf(a,b,c)*6.283f;
  float dx=a+.5f+.38f*sinf(t+ph)-x,dy=b+.5f+.38f*cosf(t*1.3f+ph*2)-y,dz=c+.5f+.38f*sinf(t*.7f+ph*3)-z;float d=dx*dx+dy*dy+dz*dz;
  if(d<f1){f2=f1;f1=d;}else if(d<f2)f2=d;}
 return sqrtf(f2)-sqrtf(f1);}
static inline float cl(float v){return v<0?0:v>1?1:v;}
static void ramp(float v,float*o){static const float s[6][4]={{0,20,2,0},{.25f,120,24,2},{.5f,214,74,6},{.72f,250,132,18},{.9f,255,190,66},{1.15f,255,238,170}};
 int i=1;while(i<5&&v>s[i][0])i++;float t=cl((v-s[i-1][0])/(s[i][0]-s[i-1][0]));for(int k=0;k<3;k++)o[k]=s[i-1][k+1]+(s[i][k+1]-s[i-1][k+1])*t;}
int main(int argc,char**argv){int a=atoi(argv[1]),b=atoi(argv[2]);static uint8_t f[W*H*3];
 static float star[W*H];for(int i=0;i<2600;i++){int x=hf(i,1,2)*(W-2),y=hf(i,3,4)*(H-2);float v=powf(hf(i,5,6),4)*200+25;star[y*W+x]=v;}
 for(int n=a;n<b;n++){float t=n/60.f;float ang=t*.025f,ca=cosf(ang),sa=sinf(ang);
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){float dx=x+.5f-CX,dy=y+.5f-CY,r=sqrtf(dx*dx+dy*dy);float c[3]={3,4,10};
   float s=star[y*W+x];c[0]+=s;c[1]+=s;c[2]+=s;
   float disc=cl(R-r+.5f);
   if(disc<1){float d=r-R;if(d<0)d=0;float ux=dx/(r+1e-3f),uy=dy/(r+1e-3f);
     float st=fbm(ux*7,uy*7,d/170.f-t*.16f,4);st=powf(cl((st-.3f)*2.1f),2.2f);
     float wisp=fbm(ux*22+fbm(ux*3,uy*3,d/60.f,3)*3,uy*22,d/90.f-t*.3f,3);
     float g=.95f*expf(-d/16.f)+st*.8f*expf(-d/150.f)+.22f*expf(-d/90.f)*wisp;
     float pr=fbm(ux*5+9,uy*5+9,t*.05f,3);pr=cl((pr-.56f)*7);
     float loop=fbm(x/19.f,y/19.f,t*.35f,4);loop=powf(cl(1-fabsf(loop-.5f)*7),2)*pr*expf(-d/28.f)*.6f;
     c[0]+=255*g+255*loop;c[1]+=128*g*(.55f+.45f*expf(-d/60.f))+100*loop;c[2]+=34*g*expf(-d/110.f)+20*loop;}
   if(disc>0){float px=dx/R,py=dy/R,q=px*px+py*py;float pz=q<1?sqrtf(1-q):0;float X=px*ca+pz*sa,Z=-px*sa+pz*ca;
     float wx=fbm(X*9,py*9,Z*9+t*.1f,3)-.5f;
     float g=cell(X*34+wx*1.6f,py*34+wx*1.6f,Z*34-wx,t*1.1f);g=cl(g*2.2f);
     float big=fbm(X*5.5f+t*.02f,py*5.5f,Z*5.5f,4)-.5f;float fine=fbm(X*70,py*70,Z*70+t*.6f,2)-.5f;
     float v=.66f+.24f*g+big*.55f+fine*.16f;
     float spot=fbm(X*3.3f+4,py*3.3f+2,Z*3.3f,4);float sp=cl((spot-.68f)*11);v*=1-.72f*sp;
     float mu=pz;v*=.56f+.44f*powf(mu,.55f);v+=.14f*powf(1-mu,6);
     float col[3];ramp(v,col);for(int k=0;k<3;k++)c[k]=c[k]*(1-disc)+col[k]*disc;}
   float nz=(hf(x,y,n)-.5f)*2.2f;
   for(int k=0;k<3;k++){float v=c[k]+nz;f[(y*W+x)*3+k]=v<0?0:v>255?255:v;}}
  fwrite(f,1,sizeof f,stdout);}
}
