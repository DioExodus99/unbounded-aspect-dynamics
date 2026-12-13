// Paired controls. Use the probability and counter primitives from grid.cpp with a distinct key-space offset.
// Renaming the entry point shares the integer definitions only. The AVX sampler here uses 832 cases.
#define main recovery_cli
#include "../recovery/grid.cpp"
#undef main
constexpr u64 ORIGIN=1785194879;
constexpr int QD=2097152, SD=26624;
inline void controls(u64 key,int a,int b,Counts *t,bool check){
    t[0]=t[1]=Counts{};
#if defined(__AVX512BW__) && defined(__AVX512DQ__)
    auto z=beginvec(key),as=_mm512_set1_epi8((char)a),bs=_mm512_set1_epi8((char)b);
    #pragma GCC unroll 3
    for(int u=0;u<13;u++){
        auto first=randmix(z);
        auto second=randmix(_mm512_add_epi64(z,_mm512_set1_epi64(G*104)));
        auto shared=randmix(_mm512_add_epi64(z,_mm512_set1_epi64(G*208)));
        auto x=_mm512_cmplt_epu8_mask(first,as),y=_mm512_cmplt_epu8_mask(second,bs);
        t[0].sx+=__builtin_popcountll(x);t[0].ly+=__builtin_popcountll(y);t[0].both+=__builtin_popcountll(x&y);
        t[1].sx+=__builtin_popcountll(_mm512_cmplt_epu8_mask(shared,as));
        t[1].ly+=__builtin_popcountll(_mm512_cmplt_epu8_mask(shared,bs));
        z=_mm512_add_epi64(z,_mm512_set1_epi64(G*8));
    }
    t[1].both=min(t[1].sx,t[1].ly);
#else
    check=true;
#endif
    if(check){
        for(int u=0;u<2;u++){
            Counts c{};
            for(int j=0;j<104;j++){
                u64 p=mix(KEY+G*(key+j+u*208)),q=u?p:mix(KEY+G*(key+j+104));
                for(int k=0;k<8;k++){
                    int f=((p>>(8*k))&255)<unsigned(a),g=((q>>(8*k))&255)<unsigned(b);
                    c.sx+=f;c.ly+=g;c.both+=f&g;
                }
            }
#if defined(__AVX512BW__) && defined(__AVX512DQ__)
            if(t[u].sx!=c.sx||t[u].ly!=c.ly||t[u].both!=c.both)abort();
#else
            t[u]=c;
#endif
        }
    }
}
struct Access{
    int exact[8][4]{},sample[8][4]{},sub[2][4]{};
    int flags=0;double error=0;u64 digest=0;
    void evaluate(u64 index,bool trace,bool full){
        int d[8];u64 val=index;
        int bases[8]={20,20,20,20,4,4,10,10};
        for(int i=7;i>=0;i--){d[i]=val%bases[i];val/=bases[i];}
        int strength[2]={12+8*d[6],12+8*d[7]};
        bool mismatch[4][2]{};
        for(int h=0;h<4;h++){
            int opt[2][2]{};
            for(int knows=0;knows<2;knows++){
                int m[4],total=0;
                for(int j=0;j<4;j++){
                    int k=(j+h)%4;
                    m[j]=knows&&k==d[4]?0:1+d[k];total+=m[j];
                    if(m[j]>m[opt[knows][1]])opt[knows][1]=j;
                }
                int gap[3]={abs(2*(m[0]+m[2])-total),abs(2*(m[0]+m[1])-total),abs(2*m[0]-total)};
                for(int j=1;j<3;j++)if(gap[j]<gap[opt[knows][0]])opt[knows][0]=j;
            }
            for(int k=0;k<2;k++)mismatch[h][k]=opt[0][k]!=opt[1][k];
        }
        int signs[4][4],late=0,match=0;
        bool diagnostic=true;
        bool pass=true,sampled=true,better=true,ind=true,corr=true;
        int worst=QD;
        for(int e=0;e<8;e++){
            int *a=exact[e],*v=sample[e];
            for(int i=0;i<4;i++){
                int heading=(d[5]+(i%2)+(e==1?2:0))%4;
                Obs prob[2];
                int T[2][2];
                for(int k=0;k<2;k++){
                    bool gap=(i<2&&e!=7&&mismatch[heading][k]);
                    int a=strength[k];
                    if(e==2)a/=2;
                    if(e==3)a-=32;
                    if(e==4)a=0;
                    if(e==6)a=-a;
                    T[0][k]=gap?128+a:192;
                    T[1][k]=gap?128+(e==5?a:-a):192;
                }
                for(int l=0;l<2;l++)prob[l].set(T[l][0],T[l][1]);
                if(!e&&i<2)diagnostic&=mismatch[heading][0]||mismatch[heading][1];
                late=i<2&&mismatch[(d[5]+i)%4][0];
                match=i<2&&mismatch[(d[5]+i)%4][1];
                if(!e)for(int r=0;r<4;r++){
                    double u=prob[0].at(r)/131072.,q=prob[1].at(r)/131072.,den=1+u*u+q*q;
                    double X=2*u/den,Y=2*q/den,Z=(den-2)/den;
                    error=max(error,max(abs(X/(1-Z)-u),abs(Y/(1-Z)-q)));
                    signs[i][r]=sign(prob[0].at(r)-prob[1].at(r));
                    if(error>1.e-12||signs[i][r]!=((X>Y)-(X<Y)))abort();
                }
                for(int l=0;l<2;l++){
                    int tag=l?-1:1;auto& g=prob[l];Counts zz[2];
                    // Distinct from the recovery counter range and timing benchmark.
                    controls((4000000000ULL+index)*32768+512*(8*e+2*i+l),g.a,g.b,zz,full);
                    if(trace)printf("draw %d %d %d %d %d %d %d %d %d %d %d\n",e,i,l,g.a,g.b,zz[0].sx,zz[0].ly,zz[0].both,zz[1].sx,zz[1].ly,zz[1].both);
                    for(int r=0;r<2;r++){
                        auto t=zz[r];
                        digest=digest*0x9e3779b9ULL+u64(t.sx)+(u64(t.ly)<<11)+(u64(t.both)<<22);
                        int y[4]={832-t.sx-t.ly+t.both,t.ly-t.both,t.sx-t.both,t.both};
                        for(int w=0;w<4;w++){
                            int rule=signs[i][w],step=1+rule*tag,k=g.v[r][w];
                            a[0]+=k*step;v[0]+=y[w]*step;
                            a[3]+=k*2*abs(rule);v[3]+=y[w]*2*abs(rule);
                            if(e<4)sub[r][e]+=k*step;
                        }
                        a[1]+=65536+(2*g.a-256)*256*late*tag;a[2]+=65536+(2*g.b-256)*256*match*tag;
                        v[1]+=832+(2*t.sx-832)*late*tag;v[2]+=832+(2*t.ly-832)*match*tag;
                    }
                }
            }
            if(trace)printf("score %d %d %d %d %d %d %d %d %d\n",e,a[0],a[1],a[2],a[3],v[0],v[1],v[2],v[3]);
            if(e<3){
                pass&=(20*a[0]>=11*QD&&2*a[3]>=QD);
                sampled&=(20*v[0]>=11*SD&&2*v[3]>=SD);
                better&=(100*(a[0]-max(a[1],a[2]))>=QD);
                ind&=40*sub[0][e]>=11*QD;corr&=40*sub[1][e]>=11*QD;
                worst=min(worst,a[0]);
            }
        }
        if(exact[0][0]<max(exact[0][1],exact[0][2])||exact[0][0]+exact[6][0]!=QD)abort();
        for(int z:{4,5,7})if(2*exact[z][0]!=QD)abort();
        pass&=2*exact[3][0]>=QD;sampled&=2*sample[3][0]>=SD;
        flags=pass+2*(pass&&better)+4*sampled+8*diagnostic+16*(exact[3][0]*2<QD)+32*(2*worst<QD)+64*ind+128*corr;
        if(trace)printf("result %llu %d\n",index+ORIGIN,flags);
    }
};
int main(int argc,char**argv){
    if(argc<4)return 2;
    int start=atoi(argv[1]),len=atoi(argv[2]);
    bool verbose=argc>4;
    if(len<1||len>4000000||start<0||start+len>256000000)return 3;
    vector<u8> vec(len);i64 x[32]{},y[32]{},hist[256]{},bad[8]{},dep[8]{};
    int maxerr=0;double inv=0;u64 digest=0;
    #pragma omp parallel for schedule(static) reduction(+:x[:32],y[:32],hist[:256],bad[:8],dep[:8]) reduction(^:digest) reduction(max:maxerr,inv)
    for(int i=0;i<len;i++){
        Access a{};a.evaluate(start+i,verbose,verbose||i==0||i==len-1||i%100000==0);
        digest^=mix(a.digest+G*(start+i));inv=max(inv,a.error);
        vec[i]=a.flags;hist[a.flags]++;
        for(int m=0;m<8;m++){
            for(int r=0;r<4;r++){x[4*m+r]+=a.exact[m][r];y[4*m+r]+=a.sample[m][r];}
            int diff=abs(1024*a.sample[m][0]-13*a.exact[m][0]);maxerr=max(maxerr,diff);
            bad[m]+=100LL*diff>3LL*QD*13;
            dep[m]+=a.sub[m/4][m%4];
        }
    }
    FILE *fp=fopen(argv[3],"wb");if(!fp||fwrite(vec.data(),1,len,fp)!=(size_t)len||fclose(fp))return 4;
    printf("block %d %d %llu %d %.16g\n",start,len,digest,maxerr,inv);
    printf("freq");for(auto u:hist)printf(" %lld",u);puts("");
    printf("exact");for(auto u:x)printf(" %lld",u);puts("");
    printf("sampled");for(auto u:y)printf(" %lld",u);puts("");
    printf("extreme");for(auto u:bad)printf(" %lld",u);puts("");
    printf("dependence");for(auto u:dep)printf(" %lld",u);puts("");
}
