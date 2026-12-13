// Deterministic score reduction for a million rows. Compile without -DNDEBUG.
#define QUALITY_HEADER
#include "sample.cpp"
#include <cassert>
#include <cmath>
#include <array>
#include <string>
#include <vector>
#include <fstream>
#include <iomanip>
using i64=long long;
enum Method {KEEP,PATTERN,WARNING,JOINT,LOCAL,POOL,FIT,STRICT,OPT,AGREE,COUNT};
constexpr int K=COUNT;
struct Action {int flip=0,defer=0;};
// Total gain units before division by 8 times the denominator. Subset gains
// from changing a quiet or flagged subgroup, including negative contributions.
inline int pooled(const int*p,int denom){
    struct V{int a,b,c,d;};
    V sums[256]{};
    V step[8];
    for(int j=0;j<8;j++) step[j]={denom-2*p[j],denom-2*p[8+j],denom-2*p[16+j],denom-2*p[24+j]};
    int win=0,best=0;
    for(int k=1;k<256;k++){
        V x=sums[k&(k-1)],y=step[__builtin_ctz(k)];
        V z={x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d};
        sums[k]=z;
        if(z.a<best||min(z.b,min(z.c,z.d))<0)continue;
        if(z.a>best||__builtin_popcount(k)<__builtin_popcount(win)){
            best=z.a;win=k;
        }
    }
    return win;
}
inline void choose(const int*p,const u16*train,Action *a){
    int q[32];
    for(int j=0;j<32;j++){q[j]=train[j];assert(q[j]<=64);}
    for(int j=0;j<8;j++){
        if(p[j]+p[j^4]<256)a[PATTERN].flip|=1<<j;
        bool inv=sqrt(double(p[j]))<sqrt(double(256-p[j]));
        assert(inv==(p[j]<128));
        if(inv){
            a[JOINT].flip|=1<<j;
            if(max({p[j+8],p[j+16],p[j+24]})<=128)a[LOCAL].flip|=1<<j;
        }
        if(q[j]<32){
            a[FIT].flip|=1<<j;
            if(max({q[j+8],q[j+16],q[j+24]})<=32)a[STRICT].flip|=1<<j;
        }
    }
    for(int j=0;j<8;j+=4)
        if(p[j]+p[j+1]+p[j+2]+p[j+3]<512)a[WARNING].flip|=15<<j;
    a[POOL].flip=pooled(p,256);
    a[OPT].flip=pooled(q,64);
    a[AGREE]={a[STRICT].flip,a[STRICT].flip^a[FIT].flip};
}
struct Stat {
    i64 e[10]{},y[10]{},win[10]{},tie[10]{},loss[10]{},cov=0,low=0,avgmin=0;
    i64 pass=0,each[4]{},transfer=0,harm=0,harmPass=0,worstWin=0,worstTie=0;
    i64 beatsPat=0,tiesPat=0,flags=0,masks[6561]{};
};
struct Agg {
    Stat m[K];i64 both=0,notlearned=0,onlylearned=0,more=0,exclusive=0;
    int maxerr=0,maxnull=0;double zerr=0;
    vector<array<int,3>> events;
};
static inline void chart(int u,int v,double d,double &err){
    double a=u/d,b=v/d,t=a*a+b*b,x=2*a/(1+t),y=2*b/(1+t),z=(t-1)/(t+1);
    assert((x>y)==(u>v)&&(x<y)==(u<v));
    err=max({err,abs(x*x+y*y+z*z-1),abs(x/(1-z)-a),abs(y/(1-z)-b)});
}
void one(int id,const u16 *r,int16_t *ledger,Agg &z){
    int p[80];probabilities(id,p);
    Action a[K]{};
    choose(p,r+80,a);
    // Units are 1/4096 expected and 1/20000 sampled per world.
    int e[K][10]{},y[K][10]{},worst[K];bool harm[K]{},ok[K]{},stable[K]{};
    for(int m=0;m<K;m++){
        int f=a[m].flip,d=a[m].defer;
        assert(!(f&d));
        worst[m]=512;
        for(int w=0;w<10;w++){
            int ex=0,obs=0;
            for(int j=0;j<8;j++){
                int a0=1-2*((f>>j)&1)-((d>>j)&1);
                int k=w*8+j;
                int cell=256+a0*(2*p[k]-256);
                ex+=cell;
                obs+=1250+a0*(2*int(r[k])-1250);
                if(w<4){
                    worst[m]=min(worst[m],cell);
                    harm[m]|=(w>0&&cell<2*p[k]);
                }
                if(!m)assert(r[k]<=1250);
            }
            e[m][w]=ex;y[m][w]=obs;
            assert(ex>=0&&ex<=4096&&obs>=0&&obs<=20000);
            if(w==9)assert(ex==2048);
            if(w==8)assert(ex+e[m][0]==4096);
            if(w==0)assert(m<=JOINT||ex<=e[JOINT][0]);
            if(m==POOL&&w>=1&&w<=3)assert(ex>=e[KEEP][w]);
            z.maxerr=max(z.maxerr,abs(ex*20000-obs*4096));
        }
    }
    assert(e[JOINT][0]>=max({e[KEEP][0],e[PATTERN][0],e[WARNING][0]}));
    assert(!harm[LOCAL]&&e[POOL][0]>=e[LOCAL][0]);
    for(int w=0;w<10;w++){
        chart(e[JOINT][w],e[PATTERN][w],4096,z.zerr);
        chart(y[JOINT][w],y[PATTERN][w],20000,z.zerr);
    }
    for(int m=0;m<K;m++){
        Stat &s=z.m[m];int n=a[m].defer;
        int hit=8-__builtin_popcount(n);
        s.cov+=hit;s.low+=hit<8;
        int code=0; for(int j=7;j>=0;--j)code=3*code+((a[m].flip>>j)&1)+2*((n>>j)&1); s.masks[code]++;
        int wmin=4096;
        for(int w=0;w<10;w++){
            int gain=e[m][w]-e[KEEP][w];
            s.e[w]+=e[m][w];s.y[w]+=y[m][w];
            s.win[w]+=gain>0;s.loss[w]+=gain<0;s.tie[w]+=gain==0;
            if(w<8)wmin=min(wmin,e[m][w]);
            if(w<4&&m==LOCAL)assert(gain>=0);
        }
        s.avgmin+=wmin;
        s.harm+=harm[m];s.worstWin+=worst[m]>worst[0];s.worstTie+=worst[m]==worst[0];
        s.beatsPat+=e[m][0]>e[PATTERN][0];s.tiesPat+=e[m][0]==e[PATTERN][0];
        int gap=e[m][0]-max(e[KEEP][0],e[PATTERN][0]);
        ok[m]=gap*100>=4096&&hit*10>=8*9;
        for(int w=1;w<=3;w++)ok[m]&=e[m][w]>=e[KEEP][w];
        s.pass+=ok[m];s.harmPass+=ok[m]&&harm[m];
        stable[m]=ok[m];
        for(int w=4;w<=7;w++){
            bool holds=e[m][w]>=e[KEEP][w];
            s.each[w-4]+=ok[m]&&holds;
            stable[m]&=holds;
        }
        s.transfer+=stable[m];
        int dev=abs(y[m][9]-10000);
        z.maxnull=max(z.maxnull,dev);
        if(dev>600){s.flags++;z.events.push_back({id+36005205,m,y[m][9]});}
    }
    z.both+=ok[POOL]&&ok[OPT];z.notlearned+=ok[POOL]&&!ok[OPT];z.onlylearned+=!ok[POOL]&&ok[OPT];
    z.more+=e[POOL][0]>e[LOCAL][0];z.exclusive+=ok[POOL]&&!ok[LOCAL];
    assert(!ok[LOCAL]||ok[POOL]);
    assert(!ok[OPT]||ok[POOL]);
    assert(abs((y[POOL][0]-y[0][0])%2)==0&&abs((y[OPT][0]-y[POOL][0])%2)==0);
    ledger[0]=(y[POOL][0]-y[0][0])/2;
    ledger[1]=(y[OPT][0]-y[POOL][0])/2;
    ledger[2]=int(ok[POOL])+2*ok[LOCAL]+4*ok[OPT]+8*stable[POOL]+16*stable[OPT]+32*harm[POOL]+64*harm[OPT]+128*ok[JOINT];
}
int main(int argc,char**argv){
    if(argc!=4)return 1;
    int b=atoi(argv[1]);
    if(b<0||b>99)return 2;
    FILE *in=fopen(argv[2],"rb");
    if(!in)return 3;
    string path=string(argv[3])+"/";
    char name[24];sprintf(name,"%02d",b);
    string root=path+name;
    int nt=omp_get_max_threads();
    vector<Agg> agg(nt);
    vector<u16> data(112*10000);
    vector<int16_t> ledger(3*500000);
    for(int part=0;part<2;part++){
        for(int z=0;z<500000;z+=10000){
            if(fread(data.data(),224,10000,in)!=10000)return 4;
            #pragma omp parallel for schedule(static)
            for(int j=0;j<10000;j++)
                one(1000000*b+part*500000+z+j,data.data()+j*112,ledger.data()+(z+j)*3,agg[omp_get_thread_num()]);
        }
        sprintf(name,"%03d.dat",2*b+part);
        ofstream out(path+name,ios::binary);
        out.write((char*)ledger.data(),3000000);out.close();if(!out)return 5;
    }
    assert(getc(in)==EOF);fclose(in);
    ofstream stats(root+".stats"), cells(root+".cells"), ev(root+".flags"),freq(root+".freq"),audit(root+".audit");
    i64 both=0,only=0,extra=0,more=0,exclusive=0; int err=0,null=0;double delta=0;
    for(auto &q:agg){
        both+=q.both;only+=q.notlearned;extra+=q.onlylearned;more+=q.more;exclusive+=q.exclusive;
        err=max(err,q.maxerr);null=max(null,q.maxnull);delta=max(delta,q.zerr);
        for(auto &r:q.events)ev<<r[0]<<" "<<r[1]<<" "<<r[2]<<"\n";
    }
    audit<<both<<" "<<only<<" "<<extra<<" "<<more<<" "<<exclusive<<" "<<err<<" "<<null<<" "<<setprecision(17)<<delta<<"\n";
    assert(delta<2e-14);
    for(int m=0;m<K;m++){
        for(auto &q:agg){
            auto &s=q.m[m];
            stats<<m<<" "<<s.cov<<" "<<s.low<<" "<<s.avgmin<<" "<<s.pass<<" "<<s.transfer<<" "<<s.harm<<" "<<s.harmPass<<" "<<s.worstWin<<" "<<s.worstTie<<" "<<s.beatsPat<<" "<<s.tiesPat<<" "<<s.flags;
            for(i64 x:s.each)stats<<" "<<x;
            stats<<"\n";
            for(int w=0;w<10;w++)cells<<m<<" "<<w<<" "<<s.e[w]<<" "<<s.y[w]<<" "<<s.win[w]<<" "<<s.tie[w]<<" "<<s.loss[w]<<"\n";
        }
        for(int j=0;j<6561;j++){
            i64 total=0;
            for(auto &q:agg)total+=q.m[m].masks[j];
            if(total)freq<<m<<" "<<j<<" "<<total<<"\n";
        }
    }
    return !(stats&&cells&&ev&&freq&&audit);
}
