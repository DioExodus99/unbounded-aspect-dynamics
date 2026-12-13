// Exploratory only. Find best fixed rule for all seven transfer constraints.
// Use separate quiet and flagged subset sums. Do not use training or test labels.
#define QUALITY_HEADER
#include "sample.cpp"
#include <cassert>
#include <array>
#include <fstream>
#include <vector>
#include <cmath>
using ll=long long;
struct Totals{
    ll base=0,full=0,gain=0,cost=0,swap=0,trade=0,actual=0,table[256]{},cutoff[101]{};
    int example=N,maxgain=0,bestid=N,mincell=0;
    double err=0;
};
inline bool better(int x,int code,int y,int prior){
    return x>y||(x==y&&(__builtin_popcount(code)<__builtin_popcount(prior)||
        (__builtin_popcount(code)==__builtin_popcount(prior)&&code<prior)));
}
void test(int id,Totals& a,unsigned char &packed){
    int p[80];probabilities(id,p);
    // All gains in 1/2048. For fixed weights, gain is linear in the fraction swapped.
    int s[2][16][8]={};
    int pat=0;
    for(int j=0;j<4;j++)pat+=max(0,512-2*p[j]-2*p[j+4]);
    for(int g=0;g<2;g++)
        for(int i=1;i<16;i++){
            int j=4*g+__builtin_ctz(i);
            for(int k=0;k<8;k++)s[g][i][k]=s[g][i&(i-1)][k]+256-2*p[8*k+j];
        }
    int best=0,b=0,full=0,f=0;
    for(int high=0;high<16;high++)for(int low=0;low<16;low++){
        const int *x=s[1][high],*y=s[0][low];
        int gain=x[0]+y[0],mask=16*high+low;
        if(gain<full||x[1]+y[1]<0||x[2]+y[2]<0||x[3]+y[3]<0)continue;
        if(better(gain,mask,best,b)){best=gain;b=mask;}
        if(x[4]+y[4]<0||x[5]+y[5]<0||x[6]+y[6]<0||x[7]+y[7]<0)continue;
        if(better(gain,mask,full,f)){full=gain;f=mask;}
    }
    int *q=s[0][b&15],*h=s[1][b>>4];
    int u=q[1]+h[1],v=q[5]+h[5],slope=u-v;
    assert(u>=0&&4*(q[3]+h[3])==3*u+v&&2*(q[4]+h[4])==u+v);
    double A=u/2048.,B=slope/2048.,r=1+A*A+B*B,X=2*A/r,Y=2*B/r,Z=1-2/r;
    a.err=max({a.err,abs(A-X/(1-Z)),abs(B-Y/(1-Z)),abs(X*X+Y*Y+Z*Z-1)});
    // Verify boundary slopes with integer ratios, not rounded continuous cutoffs.
    for(int t:{0,1,2,4}) {
        int k=t==0?1:t==1?3:t==2?4:5;
        assert(4*(q[k]+h[k])==4*u-t*slope);
        assert((4*X>=t*Y)==(q[k]+h[k]>=0));
    }
    bool original=(best-pat)*100>=2048,robust=(full-pat)*100>=2048;
    bool stable=original&&v>=0&&q[4]+h[4]>=0&&q[6]+h[6]>=0&&q[7]+h[7]>=0;
    bool hurt=false;
    for(int j=0;j<8;j++)if((b>>j)&1)for(int w=1;w<4;w++)hurt|=p[8*w+j]>128;
    packed=original+2*stable+4*hurt+8*robust;
    a.base+=original; a.actual+=stable; a.swap+=original&&v>=0;
    if(original)a.cutoff[v>=0?100:(100*u)/slope]++;
    assert(!robust||original);
    if(!robust)return;
    a.full++;a.table[f]++;a.gain+=full;a.cost+=best-full;
    a.example=min(a.example,id);
    if(full-pat>a.maxgain||(full-pat==a.maxgain&&id<a.bestid)){a.bestid=id;a.maxgain=full-pat;}
    bool trade=false;
    for(int j=0;j<8;j++)if((f>>j)&1)for(int w=1;w<=7;w++){
        int delta=256-2*p[8*w+j];
        a.mincell=min(a.mincell,delta);trade|=delta<0;
    }
    a.trade+=trade;
}
int main(int argc,char**argv){
    if(argc!=2)return 1;
    vector<Totals> all(omp_get_max_threads());
    vector<unsigned char> flags(1000000);
    ofstream out(string(argv[1])+"/stress.txt");
    for(int i=0;i<100;i++){
        #pragma omp parallel for schedule(static)
        for(int j=0;j<1000000;j++)test(i*1000000+j,all[omp_get_thread_num()],flags[j]);
        ofstream raw(string(argv[1])+"/"+to_string(i)+".mask",ios::binary);
        raw.write((char*)flags.data(),flags.size());raw.close();assert(raw);
    }
    out.precision(17);
    for(auto &a:all){
        out<<a.base<<" "<<a.full<<" "<<a.gain<<" "<<a.cost<<" "<<a.swap<<" "<<a.trade<<" "<<a.actual<<" "<<a.example<<" "<<a.maxgain<<" "<<a.bestid<<" "<<a.mincell<<" "<<a.err;
        for(auto z:a.table)out<<" "<<z;
        for(auto z:a.cutoff)out<<" "<<z;
        out<<"\n";
    }
    return !out;
}
