// Black hole Schwarzschild (rs=1), piringan tipis, pelacakan sinar. dop=1: efek Doppler menyala
#include <math.h>
#include <stdlib.h>
static float H(int x,int y){unsigned n=x*374761393u+y*668265263u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffff)/65535.f;}
static float N(float x,float y,int px){int i=floorf(x),j=floorf(y);float u=x-i,v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);int a=((i%px)+px)%px,b=(a+1)%px;return (H(a,j)*(1-u)+H(b,j)*u)*(1-v)+(H(a,j+1)*(1-u)+H(b,j+1)*u)*v;}
#define K 4
void bake(float*o,float*bg,int W,int Hh,float cx,float cy,float px,float inc,float roll,int y0,int y1){
 float D=40,ci=cosf(inc),si=sinf(inc),cr=cosf(roll),sr=sinf(roll);
 for(int y=y0;y<y1;y++)for(int x=0;x<W;x++){
  float X=(x+.5f-cx)/px,Y=-(y+.5f-cy)/px,a=X*cr-Y*sr,b=X*sr+Y*cr; // satuan rs di bidang gambar
  // kamera di z=D (arah pandang -z), lalu dimiringkan terhadap piringan (bidang y=0)
  float p[3]={a,b*ci+D*si,-b*si+D*ci},v[3]={0,-si,-ci};
  float h2;{float c0=p[1]*v[2]-p[2]*v[1],c1=p[2]*v[0]-p[0]*v[2],c2=p[0]*v[1]-p[1]*v[0];h2=c0*c0+c1*c1+c2*c2;}
  float C[3]={0,0,0},T=1;int mati=0,nh=0;
  for(int i=0;i<900;i++){
   float r2=p[0]*p[0]+p[1]*p[1]+p[2]*p[2],r=sqrtf(r2);if(r<1.01f){mati=1;break;}if(r>46&&i>10)break;
   float dt=.035f*r;if(r<4)dt=.05f*(r-.75f)+.01f;float k=-1.5f*h2/(r2*r2*r);
   float q[3]={p[0],p[1],p[2]};for(int c=0;c<3;c++)v[c]+=k*p[c]*dt;for(int c=0;c<3;c++)p[c]+=v[c]*dt;
   if(q[1]*p[1]<0){float u=q[1]/(q[1]-p[1]),xx=q[0]+u*(p[0]-q[0]),zz=q[2]+u*(p[2]-q[2]),R=sqrtf(xx*xx+zz*zz);
    if(R>2.6f&&R<9.5f){float ph=atan2f(zz,xx);float vl=sqrtf(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]),be=sqrtf(.5f/(R-1)),n_=-(v[0]*(-zz/R)+v[2]*(xx/R))/vl*-1;
     float g=sqrtf(1-1/R)*sqrtf(1-be*be)/(1-be*n_);if(nh<K){float*w=o+3*(K*(y*W+x)+nh);w[0]=R;w[1]=ph;w[2]=g;nh++;}else break;}}
  }
  if(!mati){float l=sqrtf(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]);float th=acosf(v[1]/l)*95,ph=atan2f(v[2],v[0])*95;int i=floorf(th),j=floorf(ph);if(H(i+900,j+900)>.965f){float dx=th-i-.5f,dy=ph-j-.5f,s=expf(-(dx*dx+dy*dy)*38)*(.3f+H(i,j+77));for(int c=0;c<3;c++)C[c]+=T*s;}}
  bg[y*W+x]=C[0];
 }}
void shade(const float*o,const float*bg,float*out,int W,int y0,int y1,float t,float dop){
 for(int y=y0;y<y1;y++)for(int x=0;x<W;x++){const float*h=o+3*K*(y*W+x);float C[3]={0,0,0},T=1;
  for(int k=0;k<K&&h[0]>0;k++,h+=3){float R=h[0],ph=h[1],g=h[2],om=1.6f/powf(R,1.5f),f=(ph+om*t)/6.2831853f;
   float n=.5f*N(f*24,R*2.2f,24)+.3f*N(f*60+R*3,R*6,60)+.2f*N(f*24,R*17,24),n2=N(3.f,R*9,24);
   float e=powf(3.f/R,1.7f)*fminf(1,(R-2.6f)/.35f)*fminf(1,(9.5f-R)/3.5f)*(.35f+1.0f*n)*(.75f+.5f*n2);
   float bo=1+dop*(powf(g/.80f,3.4f)-1);if(bo<0)bo=0;float w=fminf(1,e),A=fminf(.93f,e*1.6f+.12f*(e>0)),I=e*bo*2.1f;
   C[0]+=T*I*(.50f+.55f*w);C[1]+=T*I*(.52f+.50f*w);C[2]+=T*I*1.18f;T*=1-A;if(T<.02f)break;}
  float s=T*bg[y*W+x];float*w=out+3*(y*W+x);for(int c=0;c<3;c++)w[c]=1-expf(-(C[c]+s)*1.25f);}}
