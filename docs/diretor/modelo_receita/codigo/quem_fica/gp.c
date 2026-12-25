// evolucao de formulas (regressao simbolica). fitness = correlacao de ordem media nas dobras - instabilidade - tamanho
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include <time.h>
#define ML 17
#define POP 3000
typedef struct{uint8_t op;int16_t f;float k;}No; typedef struct{int n;No a[ML];float fit;}Ind;
enum{T,K,ADD,SUB,MUL,DIV,TAN,ATAN,SIN,COS,GAU,TANH,IFE,MIN_,MAX_,STEP,ABS,PRI,FRA,SQR,QUA,LOG_,NOPS};
static const int AR[NOPS]={0,0,2,2,2,2,1,1,1,1,1,1,3,2,2,1,1,1,1,1,1,1};
static int n,p,nf; static float*X; static int*fd; static float*yc; static uint8_t pr[4000]; static uint64_t s_; static int ops[NOPS],no_;
static inline uint64_t rn(){s_^=s_<<13;s_^=s_>>7;s_^=s_<<17;return s_;} static inline float ru(){return (rn()>>40)/16777216.f;} static inline int ri(int m){return rn()%m;}
static float ST[24][4096] __attribute__((aligned(64)));
static float*ev(const Ind*d){int sp=0; for(int i=d->n-1;i>=0;i--){No q=d->a[i]; 
 if(q.op==T){memcpy(ST[sp++],X+(size_t)q.f*n,n*4);continue;} if(q.op==K){float*o=ST[sp++];for(int j=0;j<n;j++)o[j]=q.k;continue;}
 float*a=ST[sp-1],*b=sp>1?ST[sp-2]:0,*c=sp>2?ST[sp-3]:0;
 #define U(e) for(int j=0;j<n;j++){float x=a[j];a[j]=(e);} break;
 #define B(e) for(int j=0;j<n;j++){float x=a[j],y=b[j];b[j]=(e);} sp--; break;
 switch(q.op){case ADD:B(x+y) case SUB:B(x-y) case MUL:B(x*y) case DIV:B(x/sqrtf(1+y*y)) case TAN:U(tanf(fmaxf(-1.5f,fminf(1.5f,x)))) case ATAN:U(atanf(x)) case SIN:U(sinf(2*x)) case COS:U(cosf(2*x)) case GAU:U(expf(-x*x)) case TANH:U(tanhf(x))
  case IFE:for(int j=0;j<n;j++)c[j]=a[j]>0?b[j]:c[j]; sp-=2; break; case MIN_:B(x<y?x:y) case MAX_:B(x>y?x:y) case STEP:U(x>0?1.f:0.f) case ABS:U(fabsf(x))
  case PRI:for(int j=0;j<n;j++){int v=(int)(10*fabsf(a[j])+.5f);a[j]=v<4000?pr[v]:0;} break; case FRA:U(x-floorf(x)) case SQR:U(sqrtf(fabsf(x))) case QUA:U(x*x) case LOG_:U(logf(1+fabsf(x)))}
 } return ST[0];}
static uint32_t K1[4096],K2[4096]; static uint16_t I1[4096],I2[4096];
static float fit(const Ind*d,float*mm){float*o=ev(d); for(int i=0;i<n;i++){float v=o[i]; if(!(v==v))v=0; uint32_t u; memcpy(&u,&v,4); u^=(-(int32_t)(u>>31))|0x80000000u; K1[i]=u;I1[i]=i;}
 uint32_t*ka=K1,*kb=K2;uint16_t*ia=I1,*ib=I2; for(int s=0;s<32;s+=8){int h[257]={0}; for(int i=0;i<n;i++)h[((ka[i]>>s)&255)+1]++; int sk=0; for(int q=1;q<257;q++)if(h[q]==n)sk=1; if(sk)continue; for(int q=0;q<256;q++)h[q+1]+=h[q]; for(int i=0;i<n;i++){int z=h[(ka[i]>>s)&255]++;kb[z]=ka[i];ib[z]=ia[i];} uint32_t*t=ka;ka=kb;kb=t;uint16_t*u=ia;ia=ib;ib=u;}
 float r[8]={0};int ct[8]={0}; for(int i=0;i<n;i++){int j=ia[i],f=fd[j]; r[f]+=ct[f]++*yc[j];} float m=0,v=0; for(int f=0;f<nf;f++)m+=r[f]/nf; for(int f=0;f<nf;f++)v+=(r[f]-m)*(r[f]-m)/nf; if(mm)*mm=m; return fabsf(m)-.5f*sqrtf(v)-.0015f*d->n;}
static int fim(const Ind*d,int i){int q=1;while(q){q+=AR[d->a[i].op]-1;i++;}return i;}
static int cresce(No*a,int max,int prof){ // arvore aleatoria; devolve tamanho
 if(max<3||prof==0||ru()<.25f){ if(ru()<.12f)a[0]=(No){K,0,(ru()*4-2)}; else a[0]=(No){T,(int16_t)ri(p),0}; return 1;}
 int o=ops[ri(no_)]; if(AR[o]+1>max)o=ops[0]; a[0]=(No){(uint8_t)o,0,0}; int t=1; for(int q=0;q<AR[o];q++)t+=cresce(a+t,(max-t-(AR[o]-1-q)),prof-1); return t;}
static void sub(Ind*d,int i,const No*b,int m){int e=fim(d,i),t=d->n-(e-i)+m; if(t>ML)return; No z[ML]; memcpy(z,b,m*sizeof(No)); memmove(d->a+i+m,d->a+e,(d->n-e)*sizeof(No)); memcpy(d->a+i,z,m*sizeof(No)); d->n=t;}
static Ind P[POP],Q[POP],H[ML+1];
static const Ind*tor(){int b=ri(POP);for(int q=0;q<5;q++){int c=ri(POP);if(P[c].fit>P[b].fit)b=c;}return P+b;}
int main(int c,char**v){ // dados saida segundos semente familia
 FILE*f=fopen(v[1],"rb"); int h[3]; if(fread(h,4,3,f)!=3)return 1; n=h[0];p=h[1];nf=h[2]; X=aligned_alloc(64,((size_t)n*p*4+63)/64*64);fd=malloc(n*4);yc=malloc(n*4); if(fread(X,4,(size_t)n*p,f)!=(size_t)n*p||fread(fd,4,n,f)!=(size_t)n||fread(yc,4,n,f)!=(size_t)n)return 2; fclose(f);
 double seg=atof(v[3]); s_=88172645463325252ull^(atoi(v[4])*2654435761ull); for(int i=0;i<20;i++)rn(); static const char*F[]={"\2\3","\2\3\4\5\x14\x13","\2\3\4\6\7\x8\x9\xa\xb","\2\3\xc\xd\xe\xf\x10","\2\3\4\x11\x12\x10\x15","\2\3\4\5\6\7\x8\x9\xa\xb\xc\xd\xe\xf\x10\x11\x12\x13\x14\x15"}; const char*g=F[atoi(v[5])]; for(no_=0;g[no_];no_++)ops[no_]=g[no_];
 for(int i=2;i<4000;i++){pr[i]=1;for(int q=2;q*q<=i;q++)if(i%q==0){pr[i]=0;break;}} for(int i=0;i<=ML;i++)H[i].fit=-1;
 struct timespec a,b; clock_gettime(CLOCK_MONOTONIC,&a); long nev=0; int ilhas=6; for(int il=0;il<ilhas;il++){ double lim=seg*(il+1)/ilhas; for(int i=0;i<POP;i++){ if(il==ilhas-1&&i<ML*40&&H[i%ML+1].fit>0){P[i]=H[i%ML+1];} else P[i].n=cresce(P[i].a,3+ri(ML-3),4); P[i].fit=fit(P+i,0);nev++;}
  for(;;){ clock_gettime(CLOCK_MONOTONIC,&b); if((b.tv_sec-a.tv_sec)+1e-9*(b.tv_nsec-a.tv_nsec)>lim)break; int be[20]; for(int q=0;q<20;q++)be[q]=0; for(int q=0;q<20;q++){int z=ri(POP);for(int w=0;w<150;w++){int e=ri(POP);if(P[e].fit>P[z].fit)z=e;}be[q]=z;}
   for(int i=0;i<POP;i++){ if(i<20){Q[i]=P[be[i]];continue;} Ind d=*tor(); float r=ru(); if(r<.55f){const Ind*o=tor();int s=ri(o->n);sub(&d,ri(d.n),o->a+s,fim(o,s)-s);} else if(r<.7f){int k=ri(d.n);No*q=d.a+k;if(q->op==T)q->f=ri(p);else if(q->op==K)q->k+=(ru()-.5f);else{int o;int t=0;do{o=ops[ri(no_)];}while(AR[o]!=AR[q->op]&&++t<40);if(AR[o]==AR[q->op])q->op=o;}} else if(r<.85f){No z[ML];int m=cresce(z,1+ri(6),3);sub(&d,ri(d.n),z,m);} else if(r<.93f){for(int k=0;k<d.n;k++)if(d.a[k].op==K)d.a[k].k*=(1+(ru()-.5f)*.6f); int k=ri(d.n);if(d.a[k].op==T)d.a[k].f=ri(p);} else {int k=ri(d.n);No z=(No){T,(int16_t)ri(p),0};sub(&d,k,&z,1);}
    d.fit=fit(&d,0);nev++; if(d.fit>H[d.n].fit)H[d.n]=d; Q[i]=d;} memcpy(P,Q,sizeof P);} }
 f=fopen(v[2],"w"); for(int i=1;i<=ML;i++)if(H[i].fit>0){float m;fit(H+i,&m);fprintf(f,"%d %.4f %.4f",i,H[i].fit,m);for(int k=0;k<i;k++)fprintf(f," %d:%d:%.4f",H[i].a[k].op,H[i].a[k].f,H[i].a[k].k);fprintf(f,"\n");} fclose(f); printf("%ld formulas testadas\n",nev); return 0;}
