// Independent counter ranges per experiment, condition, truth, arm and repetition.
// This engine only samples from the supplied categorical tables and accumulates scores.
// No external libraries beyond OpenMP. Compile with -mavx512f -mavx512dq for fast path.
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <stdexcept>
#include <string>
#include <vector>
#include <fstream>
#include <omp.h>
#ifdef __AVX512DQ__
#include <immintrin.h>
#endif
using namespace std;
using u64=uint64_t; using u32=uint32_t;
constexpr int K=7, W=10, M=6, R=5000, A=41, F=50;
constexpr u64 G=0x9e3779b97f4a7c15ull, B=0xbf58476d1ce4e5b9ull, C=0x94d049bb133111ebull;
constexpr u64 KEY=0x390be290450a657dull;
struct Model {
    u32 cut[W][2][A][K-1];
    int32_t score[A][M][K];
};
static_assert(sizeof(Model)==4*A*(W*2*(K-1)+M*K));
using Row = array<array<array<uint16_t,M>,2>,W>;
static_assert(sizeof(Row)==W*2*M*2);
inline u32 random32(u64 i){
    u64 z=KEY+G*(i+1);
    z=(z^(z>>30))*B; z=(z^(z>>27))*C;
    return (z^(z>>31))>>32;
}
#ifdef __AVX512DQ__
inline __m512i mixed(__m512i z){
    z=_mm512_mullo_epi64(_mm512_xor_si512(z,_mm512_srli_epi64(z,30)),_mm512_set1_epi64(B));
    z=_mm512_mullo_epi64(_mm512_xor_si512(z,_mm512_srli_epi64(z,27)),_mm512_set1_epi64(C));
    return _mm512_xor_si512(z,_mm512_srli_epi64(z,31));
}
inline __m512i vec32(u64 i){
    auto j=_mm512_setr_epi64(G,2*G,3*G,4*G,5*G,6*G,7*G,8*G);
    auto x=_mm512_add_epi64(_mm512_set1_epi64(KEY+G*i),j);
    return _mm512_permutex2var_epi32(mixed(x),_mm512_setr_epi32(1,3,5,7,9,11,13,15,17,19,21,23,25,27,29,31),
             mixed(_mm512_add_epi64(x,_mm512_set1_epi64(8*G))));
}
#endif

template<bool fast>
Row run(int phase,const Model &model){
    int p=phase%10000;
    int arm[5]={0,1+p/1000,11+p/100%10,21+p/10%10,31+p%10};
    Row out{};
    for(int w=0;w<W;w++)for(int y=0;y<2;y++){
        auto &hits=out[w][y];
        u64 base=((u64(phase)*W+w)*2+y)*5*R;
        int i=0;
#ifdef __AVX512DQ__
        if constexpr(fast){
            __m512i sums[M]{};
            for(;i+16<=R;i+=16){
                __m512i acc[M]{};
                for(int h=0;h<5;h++){
                    int id=arm[h];
                    auto u=vec32(base+h*R+i);
                    __m512i idx=_mm512_setzero_si512();
                    #pragma GCC unroll 6
                    for(int k=0;k<K-1;k++){
                        auto above=_mm512_cmp_epu32_mask(u,_mm512_set1_epi32(model.cut[w][y][id][k]),_MM_CMPINT_NLT);
                        idx=_mm512_mask_add_epi32(idx,above,idx,_mm512_set1_epi32(1));
                    }
                    #pragma GCC unroll 6
                    for(int m=0;m<M;m++){
                        auto values=_mm512_maskz_loadu_epi32(127,model.score[id][m]);
                        acc[m]=_mm512_add_epi32(acc[m],_mm512_permutexvar_epi32(idx,values));
                    }
                }
                #pragma GCC unroll 6
                for(int m=0;m<M;m++){
                    auto v=y?_mm512_sub_epi32(_mm512_setzero_si512(),acc[m]):acc[m];
                    auto good=_mm512_cmpgt_epi32_mask(v,_mm512_setzero_si512());
                    auto tied=_mm512_cmpeq_epi32_mask(v,_mm512_setzero_si512());
                    sums[m]=_mm512_mask_add_epi32(sums[m],good,sums[m],_mm512_set1_epi32(2));
                    sums[m]=_mm512_mask_add_epi32(sums[m],tied,sums[m],_mm512_set1_epi32(1));
                }
            }
            for(int m=0;m<M;m++)hits[m]=_mm512_reduce_add_epi32(sums[m]);
        }
#endif
        for(;i<R;i++){
            int score[M]{};
            for(int h=0;h<5;h++){
                int id=arm[h],k=0;
                u32 u=random32(base+h*R+i);
                while(k<K-1 && u>=model.cut[w][y][id][k])k++;
                for(int m=0;m<M;m++)score[m]+=model.score[id][m][k];
            }
            for(int m=0;m<M;m++)hits[m]+=score[m]==0?1:2*((score[m]>0)==(y==0));
        }
    }
    return out;
}

int main(int argc,char** argv){
    if(argc<5)throw runtime_error("engine model.bin out.bin first_index count [scalar]");
    int first=stoi(argv[3]),n=stoi(argv[4]);
    if(n<1||first<0||first+n>500000)throw runtime_error("index range");
    vector<Model> models(F);
    ifstream in(argv[1],ios::binary);
    if(!in.read((char*)models.data(),sizeof(Model)*F)||in.peek()!=EOF)throw runtime_error("model size");
    ofstream out(argv[2],ios::binary);
    double t=omp_get_wtime();
    for(int off=0;off<n;off+=10000){
        int size=min(10000,n-off);
        vector<Row> rows(size);
        #pragma omp parallel for schedule(static)
        for(int j=0;j<size;j++){
            int id=first+off+j;
            auto& m=models[id/10000];
            rows[j]=argc==6?run<false>(id,m):run<true>(id,m);
            if(j%500==0 && rows[j]!=run<false>(id,m))abort();
        }
        if(!out.write((char*)rows.data(),sizeof(Row)*size))throw runtime_error("write");
        out.flush();
        printf("%d experiments, %lld episode decisions per method, %.1f s\n",
               off+size,100000ll*(off+size),omp_get_wtime()-t); fflush(stdout);
    }
}
