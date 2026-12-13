// Stratified binary outcomes, eight independent byte draws per mixed counter.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <algorithm>
#include <omp.h>
#if defined(__AVX512BW__) && defined(__AVX512DQ__)
#define PACKED
#include <immintrin.h>
#endif
using namespace std;
using u64=uint64_t;using u16=uint16_t;
constexpr u64 A=0xc144ae02f7c8369bULL,G=0x9e3779b97f4a7c15ULL,B=0xbf58476d1ce4e5b9ULL,C=0x94d049bb133111ebULL;
constexpr int N=100000000;
static inline u64 mix(u64 x) {
    x=(x^(x>>30))*B;x=(x^(x>>27))*C;return x^(x>>31);
}
static inline int scalar(u64 base,int p,int n){
    int s=0;
    for(int j=0;j<n;j+=8){
        u64 x=mix(A+G*(base+j/8));
        for(int k=0;k<min(8,n-j);k++)s+=((x>>(8*k))&255)<(unsigned)p;
    }
    return s;
}
#ifdef PACKED
static inline __m512i random8(__m512i x){
    x=_mm512_mullo_epi64(_mm512_xor_si512(x,_mm512_srli_epi64(x,30)),_mm512_set1_epi64(B));
    x=_mm512_mullo_epi64(_mm512_xor_si512(x,_mm512_srli_epi64(x,27)),_mm512_set1_epi64(C));
    return _mm512_xor_si512(x,_mm512_srli_epi64(x,31));
}
static inline __m512i start8(u64 base){
    return _mm512_add_epi64(_mm512_set1_epi64(A+G*base),_mm512_setr_epi64(0,G,2*G,3*G,4*G,5*G,6*G,7*G));
}
static inline int count8(__m512i z,int p){
    const auto t=_mm512_set1_epi8((char)p);
    int s=0;
    #pragma GCC unroll 5
    for(int k=0;k<20;k++){
        auto mask=_mm512_cmplt_epu8_mask(random8(z),t);
        s+=__builtin_popcountll(mask & (k==19 ? (1ULL<<34)-1 : ~0ULL));
        z=_mm512_add_epi64(z,_mm512_set1_epi64(8*G));
    }
    return s;
}
#endif
inline int flip(int p,int m){return p+(128-p)*m/8;}
void probabilities(int id,int *v){
    const int normal[8]={0,1,2,3,1,3,6,10};
    const int rare[8]={0,0,0,1,0,1,2,3};
    int a=id/10000,b=id%10000;
    for(int j=3;j>=0;j--){
        v[8+j]=144+8*(a%10);
        v[12+j]=v[8+j]-16*(b%10);
        a/=10;b/=10;
    }
    for(int j=0;j<8;j++){
        int p=v[8+j],other=v[8+(j^4)];
        v[j]=flip(p,normal[j]);
        v[16+j]=flip(p,rare[j]);
        v[24+j]=(3*p+other)/4;
        v[32+j]=(p+other)/2;
        v[40+j]=other;
        v[48+j]=flip(p,normal[j^3]);
        v[56+j]=p+24;
        v[64+j]=256-v[j];
        v[72+j]=128;
    }
}
void run(int id,u16 *row,bool check,bool bench){
    int v[80];probabilities(id,v);
    const u64 offset=(u64(id)+(bench?N:0))*16384;
    for(int j=0;j<80;j++){
        const int p=v[j];
        if((unsigned)p>255)abort();
        const u64 base=offset+168*j;
#ifdef PACKED
        row[j]=count8(start8(base),p);
        if(j<32)row[80+j]=__builtin_popcountll(_mm512_cmplt_epu8_mask(random8(start8(base+160)),_mm512_set1_epi8((char)p)));
#else
        row[j]=scalar(base,p,1250);
        if(j<32)row[80+j]=scalar(base+160,p,64);
#endif
        if(check){
            if(row[j]!=scalar(base,p,1250)) abort();
            if(j<32&&row[80+j]!=scalar(base+160,p,64))abort();
        }
    }
}
#ifndef QUALITY_HEADER
int main(int argc,char**argv){
    if(argc<4)return 2;
    int first=atoi(argv[1]),n=atoi(argv[2]);
    if(first<0||n<1||first+n>N)return 3;
    FILE *file=fopen(argv[3],"wb");
    if(!file)return 4;
    const int batch=10000;
    auto rows=new u16[112*batch];
    double t=omp_get_wtime();
    for(int i=0;i<n;i+=batch){
        int count=min(batch,n-i);
        #pragma omp parallel for schedule(static)
        for(int j=0;j<count;j++){
            int id=first+i+j;
            run(id,rows+112*j,id%1000==0||id%1000==999,argc>4);
        }
        if(fwrite(rows,224,count,file)!=(size_t)count)return 5;
    }
    delete[] rows;
    if(fclose(file))return 6;
    printf("%d %.4f\n",n,omp_get_wtime()-t);
}
#endif
