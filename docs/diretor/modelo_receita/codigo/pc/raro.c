// Combinacao rara dentro do comum (Uzzi 2013), nos textos do TikTok. Para cada video: pares de palavras -> quanto cada par e comum (PMI); guarda a mediana e o par mais raro (percentil 10).
// gcc -O3 -march=native -o raro raro.c -lm ; ./raro T.bin N K V minpar saida.bin
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static int cf(const void*a,const void*b){float x=*(float*)a,y=*(float*)b;return (x>y)-(x<y);} static int ci(const void*a,const void*b){int x=*(int*)a,y=*(int*)b;return (x>y)-(x<y);}
int main(int c,char**v){ long N=atol(v[2]);int K=atoi(v[3]);long Vn=atol(v[4]);int mn=atoi(v[5]); int32_t*T=malloc(N*K*4); FILE*f=fopen(v[1],"rb"); if(fread(T,4,N*K,f)!=(size_t)(N*K))return 1; fclose(f);
 int32_t*n1=calloc(Vn,4); for(long i=0;i<N;i++)for(int k=0;k<K;k++)if(T[i*K+k]>=0)n1[T[i*K+k]]++;
 const uint64_t M=1ull<<28; uint8_t*H=calloc(M,1);                      // contagem aproximada de pares (satura em 255), 256 MB
 #define HH(a,b) ((((uint64_t)(a)*0x9E3779B97F4A7C15ull)^((uint64_t)(b)*0xC2B2AE3D27D4EB4Full))*0xD6E8FEB86659FD93ull>>36)
 for(long i=0;i<N;i++){int32_t*t=T+i*K;for(int a=0;a<K&&t[a]>=0;a++)for(int b=a+1;b<K&&t[b]>=0;b++){uint64_t h=HH(t[a],t[b]);if(H[h]<255)H[h]++;}}
 float*O=malloc(N*4*4); double LN=log((double)N);
 for(long i=0;i<N;i++){int32_t*t=T+i*K;float p[8192];int m=0,novo=0;for(int a=0;a<K&&t[a]>=0;a++)for(int b=a+1;b<K&&t[b]>=0;b++){int h=H[HH(t[a],t[b])]-1;              // tira o proprio video
   double e=log((double)n1[t[a]])+log((double)n1[t[b]])-LN; p[m++]=(float)(log(h+.5)-e); novo+=h==0;}
  O[i*4]=O[i*4+1]=O[i*4+2]=NAN;O[i*4+3]=m; if(m>=mn){qsort(p,m,4,cf);O[i*4]=p[m/2];O[i*4+1]=p[m/10];O[i*4+2]=(float)novo/m;}}
 f=fopen(v[6],"wb");fwrite(O,4,N*4,f);fclose(f);printf("ok %ld\n",N);return 0;}
