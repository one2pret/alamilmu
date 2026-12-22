/* Mesin partikel: titik cahaya aditif + bloom + tone map. Dipanggil dari mesin.py */
#include <math.h>
#include <string.h>
#define W 1080
#define H 1920
static float A[H*W*3],Q[(H/4)*(W/4)*3],T[(H/4)*(W/4)*3];
static inline float ss(float a,float b,float x){x=(x-a)/(b-a);x=x<0?0:x>1?1:x;return x*x*(3-2*x);}
/* satu titik Gauss. Cincin luar memudar halus supaya terang tidak melompat saat ukuran berubah */
static inline void sp(float x,float y,float s,float r,float g,float b){
 int R=s>2.2f?4:s>1.2f?3:s>.852f?2:1,X=(int)floorf(x),Y=(int)floorf(y);
 if(X<R||Y<R||X>=W-R||Y>=H-R)return;
 float k=-.5f/(s*s),wx[9],e=1;for(int i=-R;i<=R;i++){float d=X+i+.5f-x;wx[i+R]=expf(k*d*d);}
 if(R==2&&s<1.f){e=(s-.852f)/.148f;wx[0]*=e;wx[4]*=e;}
 for(int j=-R;j<=R;j++){float d=Y+j+.5f-y,w=expf(k*d*d);if(R==2&&(j==2||j==-2))w*=e;float*p=A+((Y+j)*W+X-R)*3;
  for(int i=0;i<=2*R;i++,p+=3){float q=w*wx[i];p[0]+=q*r;p[1]+=q*g;p[2]+=q*b;}}
}
/* jumlah berjalan pakai double; sisa pembulatannya bisa negatif sangat kecil, lihat jepitan w>0 di bawah */
static void blur(float*a,float*t,int w,int h,int r){
 float n=1.f/(2*r+1);static double col[W*3];int m=w*3;
 for(int y=0;y<h;y++)for(int c=0;c<3;c++){double s=0;float*p=a+y*m+c,*q=t+y*m+c;for(int x=0;x<=r;x++)s+=p[x*3];
  for(int x=0;x<w;x++){q[x*3]=s*n;s+=(x+r+1<w?p[(x+r+1)*3]:0)-(x-r>=0?p[(x-r)*3]:0);}}
 memset(col,0,sizeof col);for(int y=0;y<=r;y++)for(int i=0;i<m;i++)col[i]+=t[y*m+i];
 for(int y=0;y<h;y++){for(int i=0;i<m;i++)a[y*m+i]=col[i]*n;if(y+r+1<h)for(int i=0;i<m;i++)col[i]+=t[(y+r+1)*m+i];if(y-r>=0)for(int i=0;i<m;i++)col[i]-=t[(y-r)*m+i];}
}
/* pts: n x 8 = x,y,z,r,g,b,terang,ukuran. cam: d3 r3 u3 target3 S cx cy t gelapteks */
void gambar(int n,const float*v,const float*P,unsigned char*out){
 float S=P[12],cx=P[13],cy=P[14],D=2600.f/S;memset(A,0,sizeof A);
 for(int i=0;i<n;i++,v+=8){float x=v[0]-P[9],y=v[1]-P[10],z=v[2]-P[11],q=D-(x*P[0]+y*P[1]+z*P[2]);if(q<D*.08f||v[6]<.002f)continue;
  float k=S*D/q;sp(cx+k*(x*P[3]+y*P[4]+z*P[5]),cy-k*(x*P[6]+y*P[7]+z*P[8]),v[7],v[6]*v[3],v[6]*v[4],v[6]*v[5]);}
 int w4=W/4,h4=H/4;
 for(int y=0;y<h4;y++)for(int x=0;x<w4;x++)for(int c=0;c<3;c++){float s=0;for(int j=0;j<4;j++)for(int i=0;i<4;i++)s+=A[((y*4+j)*W+x*4+i)*3+c];Q[(y*w4+x)*3+c]=s/16;}
 blur(Q,T,w4,h4,2);blur(Q,T,w4,h4,4);blur(Q,T,w4,h4,7);
 unsigned rs=2463534242u+(unsigned)(P[15]*6007);
 for(int y=0;y<H;y++){float v2=(y+.5f)/4-.5f;int y0=(int)floorf(v2);float fy=v2-y0;int y1=y0+1;y0=y0<0?0:y0;y1=y1>=h4?h4-1:y1;
  float dk=(1-P[16]*ss(180,350,y)*(1-ss(430,640,y)))*(1-P[16]*ss(1040,1190,y)*(1-ss(1250,1480,y)));
  for(int x=0;x<W;x++){float u=(x+.5f)/4-.5f;int x0=(int)floorf(u);float fx=u-x0;int x1=x0+1;x0=x0<0?0:x0;x1=x1>=w4?w4-1:x1;
   float*a=Q+(y0*w4+x0)*3,*b=Q+(y0*w4+x1)*3,*e=Q+(y1*w4+x0)*3,*f=Q+(y1*w4+x1)*3,*p=A+(y*W+x)*3;unsigned char*o=out+(y*W+x)*4;
   rs^=rs<<13;rs^=rs>>17;rs^=rs<<5;float nz=((rs&65535)/65536.f-.5f)*1.6f; /* derau halus: mencegah garis-garis di bidang gelap */
   for(int c=0;c<3;c++){float g=(a[c]*(1-fx)+b[c]*fx)*(1-fy)+(e[c]*(1-fx)+f[c]*fx)*fy,w=(p[c]+1.05f*g)*dk;w=w>0?w:0; /* tanpa ini sqrt(negatif)=NaN: garis tegak hitam di bidang gelap */ w=w/(1+w*.55f);w=sqrtf(w)*.35f+w*.65f;w=(w+(c==2?.016f:c==1?.009f:.007f))*255+nz;o[2-c]=w<0?0:w>255?255:(unsigned char)w;}
   o[3]=255;}}
}
