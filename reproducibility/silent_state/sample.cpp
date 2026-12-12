// Each draw is one five-reading record sampled from a 72-cell joint distribution.
// A counter indexes the entire experiment, condition, cause and case.
#include <cstdint>
#include <array>
#include <cmath>
#include <omp.h>
using namespace std;
using u64=uint64_t;
static inline uint32_t draw(u64 k){
    u64 z=0x513344ac8052dd2dULL+0x9e3779b97f4a7c15ULL*(k+1);
    z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
    z=(z^(z>>27))*0x94d049bb133111ebULL;
    return (z^(z>>31))>>32;
}
extern "C" void simulate(int start,int n,const double* probs,const int8_t* actions,uint16_t* out){
    #pragma omp parallel for schedule(static)
    for(int z=0;z<n*20;z++){
        auto pr=probs+z*72;
        auto act=actions+z/20*72*8;
        auto data=out+z*16;
        uint64_t edges[128]={};
        uint16_t hist[72]={};
        double acc=0;
        for(int j=1;j<72;j++){
            acc+=pr[j-1];
            edges[j]=(uint64_t)floor(acc*4294967296.);
        }
        for(int j=72;j<128;j++)edges[j]=4294967296ULL;
        u64 offset=(u64(start)*20+z)*5000;
        for(int r=0;r<5000;r++){
            u64 u=draw(offset+r);
            int k=0;
            #pragma GCC unroll 7
            for(int step=64;step;step>>=1)k+=(edges[k+step]<=u)*step;
            hist[k]++;
        }
        for(int m=0;m<8;m++){
            int diff=0,used=0;
            for(int j=0;j<72;j++){
                int a=act[j*8+m];
                diff+=hist[j]*a;
                used+=hist[j]*(a!=0);
            }
            data[2*m]=5000+((z&1)?-diff:diff);
            data[2*m+1]=used;
        }
    }
}
