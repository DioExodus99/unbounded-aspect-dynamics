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
constexpr int N=5000000;
constexpr u64 KEY=0x873ce8f732c94159ULL,G=0x9e3779b97f4a7c15ULL,B=0xbf58476d1ce4e5b9ULL,C=0x94d049bb133111ebULL;
constexpr int masks[5]={15,1,2,4,8};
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

// Probability of four target-reference votes relative to truth. A set bit means correct.
void build(int id,double *out){
    int pair=id/500000,level=id/100000%5,x=id%100000;
    int delta=0,b=0;
    for(int i=0;i<5;i++)for(int j=i+1;j<5;j++)if(b++==pair)delta=masks[i]^masks[j];
    double d=(1+level)/16.;
    double p[5];
    for(int j=4;j>=0;j--){p[j]=(34+3*(x%10))/64.;x/=10;}
    int best=1;
    for(int j=2;j<4;j++)if(p[j]>p[best])best=j;
    double base[16]{},copy[16]{},coin[16]{};
    for(int z=0;z<32;z++){
        double w=1;
        for(int j=0;j<5;j++)w*=((z>>j)&1)?p[j]:1-p[j];
        int k=(z>>1)^((z&1)?0:15);
        base[k]+=w;
        copy[(k&8)|((k&1)?7:0)]+=w;
    }
    int bit=1<<(best-1);
    for(int k=0;k<16;k++)coin[k]=.5*(base[k]+base[k^bit]);
    auto apply=[&](double *src,int k,double h){return (1-h)*src[k]+h*src[k^delta];};
    for(int k=0;k<16;k++){
        out[k]=apply(base,k,d);
        out[16+k]=base[k];
        out[32+k]=apply(base,k,d+.125);
        out[48+k]=apply(coin,k,d);
        out[64+k]=apply(copy,k,d);
    }
    for(int k=0;k<16;k++){
        out[80+k]=.75*out[k]+.25*out[k^7];
        out[96+k]=out[k^7];
        out[112+k]=.625*out[k^7]+.375*out[k^15];
        out[128+k]=out[k^15];
        out[144+k]=.5*(out[k]+out[k^15]);
    }
}
void run(int id,u16 *row,bool test,bool bench){
    double probs[160];build(id,probs);
    for(int w=0;w<10;w++){
        u32 cut[15];
        double s=0;
        for(int k=0;k<15;k++){s+=probs[16*w+k];cut[k]=u32(s*2147483648.);}
        if(s+probs[16*w+15]!=1.)abort();
        u64 start=((u64)id*10+w)*5000+(bench?1000000000000ULL:0);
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
