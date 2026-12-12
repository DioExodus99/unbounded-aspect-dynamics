// Each counter gives two 31-bit uniforms. The low and high halves are
// assigned to labels A and B, respectively. Both have the same error law.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <algorithm>
#include <cmath>
#include <omp.h>
#ifdef __AVX512DQ__
#include <immintrin.h>
#endif
using namespace std;
using u64=uint64_t;using u32=uint32_t;using u16=uint16_t;
constexpr int N=30000000;
constexpr u64 KEY=0x9469f633385b7c0dULL,G=0x9e3779b97f4a7c15ULL,B=0xbf58476d1ce4e5b9ULL,C=0x94d049bb133111ebULL;
static inline u64 mix(u64 z){
    z=(z^(z>>30))*B;z=(z^(z>>27))*C;return z^(z>>31);
}
static inline void scalar(u64 start,const u32 *cut,u16 *hist){
    fill(hist,hist+16,0);
    for(int j=0;j<5000;j++){
        u64 u=mix(KEY+G*(start+j+1));
        for(int s=0;s<2;s++){
            u32 v=(u>>(s*32))&0x7fffffff;
            int k=0;
            while(k<15 && v>=cut[k])k++;
            hist[k]++;
        }
    }
}
#ifdef __AVX512DQ__
static inline void fast(u64 start,const u32 *cut,u16 *hist){
    __m512i z=_mm512_add_epi64(_mm512_set1_epi64(KEY+G*start),_mm512_setr_epi64(G,2*G,3*G,4*G,5*G,6*G,7*G,8*G));
    __m512i one=_mm512_set1_epi32(1),a[15]{};
    for(int j=0;j<625;j++){
        auto x=z;
        z=_mm512_add_epi64(z,_mm512_set1_epi64(8*G));
        x=_mm512_mullo_epi64(_mm512_xor_si512(x,_mm512_srli_epi64(x,30)),_mm512_set1_epi64(B));
        x=_mm512_mullo_epi64(_mm512_xor_si512(x,_mm512_srli_epi64(x,27)),_mm512_set1_epi64(C));
        x=_mm512_and_si512(_mm512_xor_si512(x,_mm512_srli_epi64(x,31)),_mm512_set1_epi32(0x7fffffff));
        #pragma GCC unroll 15
        for(int k=0;k<15;k++){
            auto yes=_mm512_cmplt_epu32_mask(x,_mm512_set1_epi32(cut[k]));
            a[k]=_mm512_mask_add_epi32(a[k],yes,a[k],one);
        }
    }
    int last=0;
    for(int k=0;k<15;k++){int v=_mm512_reduce_add_epi32(a[k]);hist[k]=v-last;last=v;}
    hist[15]=10000-last;
}
#endif

// Only the reversal-invariant observations are used: local agreement pattern
// (two bits), alarm (one bit), separate vote relative to truth (one bit).
// A truth-relative indicator is used to score decisions, never as a feature.
void build(int id,double *out){
    const int f=id/600000,quality=(id/100000)%6;
    const int pair=f/5;
    const double d=(1+f%5)/16.;
    constexpr double sensitivities[6]={.5,.75,.9375,.75,.75,.75};
    constexpr double falseRates[6]={0,0,0,1./64,1./16,3./16};
    const double s=sensitivities[quality],r=falseRates[quality];
    int x=id%100000;
    double p[5];
    for(int j=4;j>=0;j--){p[j]=(34+3*(x%10))/64.;x/=10;}
    double ref=p[0]*p[4]+(1-p[0])*(1-p[4]);
    // Pattern 0 all equal, j=1..3 means that local j is the odd one out.
    double g[4]={};
    for(int b=0;b<8;b++){
        double v=1;
        for(int j=0;j<3;j++)v*=((b>>j)&1)?p[j+1]:1-p[j+1];
        g[min(b,7-b)]+=v;
    }
    double base[8],event[8],other[8]={};
    for(int k=0;k<8;k++)base[k]=g[k%4]*((k&4)?ref:1-ref);
    constexpr int a[5]={4,1,2,3,4};
    int z=0;
    for(int j=0;j<5;j++)for(int l=j+1;l<5;l++){
        int mask=a[j]^a[l];
        for(int k=0;k<8;k++){
            if(z==pair)event[k]=base[k^mask];
            else other[k]+=base[k^mask];
        }
        z++;
    }
    auto scene=[&](int w,double prob,double sensitivity,double fp,double* triggered){
        for(int k=0;k<8;k++){
            double first=base[k]*(1-prob);
            double second=triggered[k]*prob;
            out[w*16+k]=first*(1-fp)+second*(1-sensitivity);
            out[w*16+8+k]=first*fp+second*sensitivity;
        }
    };
    // Mismatch: the event occurs at one of the nine other pairs, uniformly.
    for(double &v:other)v/=9.;
    scene(0,d,s,r,event);
    scene(1,0,s,r,event);
    scene(2,d/8,s,r,event);
    scene(3,0,s,r+1./16,event);
    scene(4,d,s/2,r,event);
    const double marginal=d*s+(1-d)*r;
    scene(5,d,marginal,marginal,event);
    scene(6,d,s,r,other);
    scene(7,d,s,r+1./16,event);
    for(int k=0;k<16;k++){
        out[128+k]=out[k^4];
        out[144+k]=.5*(out[k]+out[k^4]);
    }
}
void run(int id,u16 *row,bool test,bool bench){
    double probs[160];build(id,probs);
    for(int w=0;w<10;w++){
        u32 cut[15];
        double s=0;
        for(int k=0;k<15;k++){s+=probs[16*w+k];cut[k]=u32(s*2147483648.);}
        if(abs(s+probs[16*w+15]-1.)>1e-13)abort();
        u64 start=((u64)id*10+w)*5000+(bench?4000000000000ULL:0);
#ifdef __AVX512DQ__
        fast(start,cut,row);
#else
        scalar(start,cut,row);
#endif
        if(test){
            u16 check[16]; scalar(start,cut,check);
            if(memcmp(check,row,sizeof check))abort();
        }
        row+=16;
    }
}
int main(int argc,char**argv){
    if(argc<4)return 2;
    int first=atoi(argv[1]),n=atoi(argv[2]);
    if(first<0||n<1||first+n>N)return 3;
    FILE *file=fopen(argv[3],"wb");
    if(!file)return 4;
    bool bench=argc>4;
    double t=omp_get_wtime();
    constexpr int block=10000;
    u16* data=new u16[block*160];
    for(int z=0;z<n;z+=block){
        int count=min(block,n-z);
        #pragma omp parallel for schedule(static)
        for(int j=0;j<count;j++){
            int id=first+z+j;
            run(id,data+160*j,id%1000==0||id%1000==999,bench);
        }
        if(fwrite(data,320,count,file)!=(size_t)count || fflush(file))return 5;
        if(z%100000==0||z+count==n)printf("%d protocols %.3f seconds\n",z+count,omp_get_wtime()-t);
        fflush(stdout);
    }
    delete[] data;return fclose(file);
}
