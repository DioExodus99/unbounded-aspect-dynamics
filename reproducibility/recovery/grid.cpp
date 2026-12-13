// Recovery grid. Compile with g++ -O3 -std=c++17 -march=native -fopenmp grid.cpp -o grid
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <cstdio>
#include <vector>
#include <omp.h>
#ifdef __AVX512BW__
#include <immintrin.h>
#endif
using namespace std;
using u64=uint64_t;
using u8=uint8_t;
using i64=int64_t;
constexpr u64 START=136005205ULL, KEY=0x673a9f48797ef2d5ULL;
constexpr u64 G=0x9e3779b97f4a7c15ULL,B=0xbf58476d1ce4e5b9ULL,C=0x94d049bb133111ebULL;
constexpr int D=1048576, S=25600; // doubled exact and sampled cases per environment
static inline u64 mix(u64 x){x=(x^(x>>30))*B;x=(x^(x>>27))*C;return x^(x>>31);}
struct Counts{int sx,ly,both;};
inline Counts scalar(u64 counter,int a,int b,bool shared){
    Counts c{};
    for(int j=0;j<200;j++){
        u64 p=mix(KEY+G*(counter+j)),q=shared?p:mix(KEY+G*(counter+j+200));
        for(int k=0;k<8;k++){
            int f=((p>>(8*k))&255)<unsigned(a),g=((q>>(8*k))&255)<unsigned(b);
            c.sx+=f;c.ly+=g;c.both+=f&g;
        }
    }
    return c;
}
#if defined(__AVX512BW__) && defined(__AVX512DQ__)
static inline __m512i randmix(__m512i x){
    x=_mm512_mullo_epi64(_mm512_xor_si512(x,_mm512_srli_epi64(x,30)),_mm512_set1_epi64(B));
    x=_mm512_mullo_epi64(_mm512_xor_si512(x,_mm512_srli_epi64(x,27)),_mm512_set1_epi64(C));
    return _mm512_xor_si512(x,_mm512_srli_epi64(x,31));
}
static inline __m512i beginvec(u64 offset){
    return _mm512_add_epi64(_mm512_set1_epi64(KEY+G*offset),_mm512_setr_epi64(0,G,G*2,G*3,G*4,G*5,G*6,G*7));
}
static inline void draw(u64 counter,int a,int b, Counts* c){
    auto z=beginvec(counter),as=_mm512_set1_epi8((char)a),bs=_mm512_set1_epi8((char)b);
    int x=0,y=0,w=0,v=0,t=0;
    #pragma GCC unroll 5
    for(int j=0;j<25;j++){
        const auto p=randmix(z);
        const auto q=randmix(_mm512_add_epi64(z,_mm512_set1_epi64(G*200)));
        const auto r=randmix(_mm512_add_epi64(z,_mm512_set1_epi64(G*400)));
        const auto f=_mm512_cmplt_epu8_mask(p,as),g=_mm512_cmplt_epu8_mask(q,bs);
        x+=__builtin_popcountll(f);y+=__builtin_popcountll(g);w+=__builtin_popcountll(f&g);
        v+=__builtin_popcountll(_mm512_cmplt_epu8_mask(r,as));
        t+=__builtin_popcountll(_mm512_cmplt_epu8_mask(r,bs));
        z=_mm512_add_epi64(z,_mm512_set1_epi64(G*8));
    }
    c[0]={x,y,w}; c[1]={v,t,min(v,t)};
}
#else
static inline void draw(u64 counter,int a,int b,Counts* c){
    c[0]=scalar(counter,a,b,false);c[1]=scalar(counter+400,a,b,true);
}
#endif
struct Profile{
    array<int,12> x{};
    int z[4][2]{},turns=0,tv=0;
    u64 tail=0;
    Profile(array<int,12> in,int n):x(in){
        int m=n/3;
        for(int i=1;i<n;i++){tv+=abs(x[i]-x[i-1]);turns+=x[i]!=x[i-1];}
        for(int i=2*m;i<n;i++)tail=3*tail+(x[i]+1);
        for(int e=0;e<4;e++){
            // Unit scale 4^n makes all calculations integral. Each z fits int.
            int value=0;
            for(int i=0;i<n;i++){
                int prev=value;
                if(e==0)value=x[i]*(1<<24);
                else if(e==3)value=3*(prev/4)+x[i]*(1<<22);
                else value=prev/2+x[i]*(1<<23);
                int v=(e>1?prev:value);
                if(i<m)z[e][0]+=v;
                if(i>=2*m)z[e][1]-=v;
            }
        }
    }
};
inline int rnd(i64 v,int m){i64 h=(1LL<<24)*m;return (v<0?-1:1)*int((24*abs(v)+h/2)/h);}
inline int sign(int q){return (q>0)-(q<0);}
struct Obs{
    int a,b,v[2][4];
    void set(int x,int y){
        a=x;b=y;
        if(min(a,b)<=0||max(a,b)>=256)abort();
        v[0][3]=a*b;v[1][3]=min(a,b)*256;
        for(int t=0;t<2;t++){
            auto &z=v[t];z[1]=b*256-z[3];z[2]=a*256-z[3];z[0]=65536-z[1]-z[2]-z[3];
        }
    }
    int at(int j)const{return v[0][j]+v[1][j];}
};
struct Lab{
    int n,k,i,j;
    u64 index;
    array<int,8> b{};
    int action[2][4]{};
    int nx[8][5]{},sm[8][5]{}; // joint, short, long, coverage, full response differences (E vs W)
    int sub[2][4]{}; // independent/shared correct numerator for 0..3
    int flags=0,worst=D,worsts=S,TV=0;u64 digest=0,law=0;
    double inversion=0;
    bool matches=false,balanced=false;
    void run(const Profile &p,const Profile &q,bool full,bool verbose){
        int m=n/3;
        for(int t=0;t<8;t++){
            b[t]=rnd(p.z[t/2][t%2]-q.z[t/2][t%2],m);
            law=law*97+(b[t]+48);
        }
        matches=p.tail==q.tail&&p.x[0]==q.x[0]&&p.turns==q.turns&&p.tv==q.tv&&b[0]!=0;
        balanced=(b[0]==0&&b[1]==0);
        TV=p.tv+q.tv;
        bool pass=true,test=true,extra=true,rob[2]={true,true};
        u64 hash=0;
        const int dir=sign(b[0]-b[1]);
        for(int e=0;e<8;e++){
            int *d=nx[e],*s=sm[e];
            for(int o=0;o<2;o++){
                Obs obs[2]; const int off=o?-8:8;
                for(int h=0;h<2;h++){
                    const int z=e==7?0:b[2*(e<4?e:0)+(h^(e==6))];
                    obs[h].set(128+off+z,128+(e==4?z+3*off:2*z+off));
                }
                if(!e)for(int j=0;j<4;j++){
                    int u=obs[0].at(j),v=obs[1].at(j);
                    double x=u/131072.,y=v/131072.,r=x*x+y*y,f=1+r;
                    double X=2*x/f,Y=2*y/f,Z=(r-1)/f;
                    inversion=max(inversion,max(abs(X/(1-Z)-x),abs(Y/(1-Z)-y)));
                    if(sign(u-v)!=((X>Y)-(X<Y))||inversion>1.e-12)abort();
                    action[o][j]=sign(u-v);
                }
                for(int h=0;h<2;h++){
                    const auto &pr=obs[h];int tag=h?-1:1;
                    Counts c[2];
                    u64 base=index*32768+1024*(e*4+o*2+h);
                    draw(base,pr.a,pr.b,c);
                    if(full)for(int r=0;r<2;r++){
                        auto u=scalar(base+400*r,pr.a,pr.b,r);
                        if(u.sx!=c[r].sx||u.ly!=c[r].ly||u.both!=c[r].both)abort();
                    }
                    if(verbose)printf("draw %d %d %d %d %d %d %d %d %d %d %d\n",e,o,h,pr.a,pr.b,c[0].sx,c[0].ly,c[0].both,c[1].sx,c[1].ly,c[1].both);
                    for(int r=0;r<2;r++){
                        auto t=c[r];
                        hash=hash*0x9e3779b9ULL+u64(t.sx)+(u64(t.ly)<<11)+(u64(t.both)<<22);
                        int samples[4]={1600-t.sx-t.ly+t.both,t.ly-t.both,t.sx-t.both,t.both};
                        for(int a=0;a<4;a++){
                            int jn=action[o][a],v=pr.v[r][a],w=samples[a];
                            int z=1+tag*jn;
                            d[0]+=v*z; s[0]+=w*z;
                            d[3]+=v*2*abs(jn);s[3]+=w*2*abs(jn);
                            if(e<4)sub[r][e]+=v*z;
                        }
                        int ds=tag*dir;
                        d[1]+=65536+(2*pr.a-256)*256*ds;d[2]+=65536+(2*pr.b-256)*256*ds;
                        s[1]+=1600+(2*t.sx-1600)*ds;s[2]+=1600+(2*t.ly-1600)*ds;
                        d[4]+=tag*(pr.b-pr.a)*256;s[4]+=tag*(t.ly-t.sx);
                    }
                }
            }
            if(verbose)printf("score %d %d %d %d %d %d %d %d %d %d %d\n",e,d[0],d[1],d[2],d[3],d[4],s[0],s[1],s[2],s[3],s[4]);
            if(e<4){
                worst=min(worst,d[0]);worsts=min(worsts,s[0]);
                pass&=20*d[0]>=11*D&&d[3]>=D/2;
                test&=20*s[0]>=11*S&&s[3]>=S/2;
                extra&=100*(d[0]-d[2])>=D;
                for(int r=0;r<2;r++)rob[r]&=40*sub[r][e]>=11*D;
            }
        }
        if(nx[5][0]!=nx[0][0]||nx[6][0]+nx[0][0]!=D||nx[7][0]!=D/2||nx[0][0]<nx[0][2])abort();
        pass&=nx[4][0]*2>=D;test&=sm[4][0]*2>=S;
        flags=pass+2*(pass&&extra)+4*test+8*matches+16*balanced+32*(worst<D/2)+64*rob[0]+128*rob[1];
        digest=mix(hash+index*G);
    }
};
u64 rank0(u64 i,u64 n){return i*(2*n-1-i)/2;}
int main(int argc,char**argv){
    if(argc<6){fprintf(stderr,"grid slots k offset count output [verbose or benchmark]\n");return 2;}
    int n=atoi(argv[1]),k=atoi(argv[2]);
    u64 start=strtoull(argv[3],0,10),len=strtoull(argv[4],0,10);
    bool verbose=argc>6&&argv[6][0]=='v',bench=argc>6&&argv[6][0]=='b';
    if(!len||len>10000000||k<1||2*k>n||(n!=6&&n!=9&&n!=12))return 3;
    u64 off=0;
    for(int t:{6,9,12})for(int kk=1;kk<=t/2;kk++){
        if(t>n||(t==n&&kk>=k))continue;
        u64 z=1;for(int r=1;r<=kk;r++)z=z*(t-r+1)/r;
        for(int r=1;r<=kk;r++)z=z*(t-kk-r+1)/r;
        off+=rank0(z,z);
    }
    array<int,12> x{};
    for(int i=0;i<k;i++)x[i]=-1,x[n-1-i]=1;
    vector<Profile> v;do{v.emplace_back(x,n);}while(next_permutation(x.begin(),x.begin()+n));
    u64 L=v.size();
    if(start+len>rank0(L,L))return 4;
    vector<u8> ledger(len);
    constexpr int M=8*5;
    i64 exact[M]{},sampled[M]{},freq[256]{},bad[8]{};
    int covermax=0;
    u64 fingerprint=0,lawxor=0;
    double err=0;
    struct Candidate{int worst=-1,variation=0;u64 id=0;};
    Candidate chosen[3];
    #pragma omp parallel reduction(+:exact[:M],sampled[:M],freq[:256],bad[:8]) reduction(^:fingerprint,lawxor) reduction(max:err,covermax)
    {
        Candidate local[3];
        #pragma omp for schedule(static)
        for(u64 z=0;z<len;z++){
            const u64 id=start+z;
            int low=0,high=int(L)-1;
            while(high-low>1){int mid=(low+high)/2;if(rank0(mid,L)<=id)low=mid;else high=mid;}
            u64 i=low,j=i+1+id-rank0(i,L);
            Lab a{};a.index=off+id+(bench?1000000000ULL:0);a.n=n;
            a.run(v[i],v[j],verbose||z==0||z==len-1||a.index%100000==0,verbose);
            ledger[z]=a.flags;freq[a.flags]++;
            fingerprint^=a.digest;lawxor^=mix(a.law);
            err=max(err,a.inversion);
            for(int e=0;e<8;e++){
                for(int r=0;r<5;r++){exact[e*5+r]+=a.nx[e][r];sampled[e*5+r]+=a.sm[e][r];}
                int err=abs(a.sm[e][0]*1024-a.nx[e][0]*25);
                covermax=max(covermax,err);bad[e]+=err*1LL*100>3LL*D*25;
            }
            if(verbose){printf("result %llu %d %llu %llu %d %d %d %llu %llu",START+a.index,a.flags,i,j,a.worst,a.worsts,a.TV,a.digest,a.law);for(int d:a.b)printf(" %d",d);puts("");}
            for(int f=0;f<3;f++){
                if(f==0&&!(a.flags&1))continue;
                if(f==1&&(!a.matches||!(a.flags&1)))continue;
                if(f==2&&!a.balanced)continue;
                auto& u=local[f];
                if(a.worst>u.worst||(a.worst==u.worst&&(a.TV<u.variation||(a.TV==u.variation&&a.index+START<u.id))))
                    u={a.worst,a.TV,a.index+START};
            }
        }
        #pragma omp critical
        for(int j=0;j<3;j++){
            auto&t=local[j];auto&u=chosen[j];
            if(t.worst>u.worst||(t.worst==u.worst&&(t.variation<u.variation||(t.variation==u.variation&&t.id<u.id))))u=t;
        }
    }
    FILE*fp=fopen(argv[5],"wb");if(!fp||fwrite(ledger.data(),1,len,fp)!=len||fclose(fp))return 7;
    printf("block %d %d %llu %llu %llu %llu %llu %llu %d %.16g\n",n,k,start,len,START+off+start,L,fingerprint,lawxor,covermax,err);
    printf("freq");for(auto y:freq)printf(" %lld",y);puts("");
    printf("exact");for(auto y:exact)printf(" %lld",y);puts("");
    printf("sampled");for(auto y:sampled)printf(" %lld",y);puts("");
    printf("flags");for(auto y:bad)printf(" %lld",y);puts("");
    for(int f=0;f<3;f++)printf("best %d %d %d %llu\n",f,chosen[f].worst,chosen[f].variation,chosen[f].id);
}
