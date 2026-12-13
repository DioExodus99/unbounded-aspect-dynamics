// Check exact decisions independently of the sampler and joint likelihood code.
// Input is the ordered stream of stored decision bytes with the sampled bit ignored.
#include <algorithm>
#include <array>
#include <cmath>
#include <iostream>
#include <vector>
#include <cstdio>
#include <cstdint>
#include <tuple>
using namespace std;
constexpr int Q=1<<24;
struct signal {
    int evidence[10]{},boundary=0,toggles=0,movement=0,head=0;
};
struct Reader{
    static constexpr int size=1<<17;
    unsigned char buf[size];
    int j=0,n=0;
    long long bytes=0;
    inline int get(){
        if(j==n){j=0;n=fread(buf,1,size,stdin);if(!n)throw runtime_error("short byte stream");}
        ++bytes;return buf[j++];
    }
};
int main(int argc,char **argv){
    if(argc!=2)return 2;
    const bool extended=string(argv[1])=="duration";
    Reader data{};
    for(int n=(extended?15:6);n<=(extended?21:12);n+=3){
        int m=n/3,weight[10][21]{};
        for(int e=0;e<(extended?5:4);e++){
            long double t=extended&&e<4?12.L/n:1;
            long double r=e==0?0:powl(e<=2?.5L:.75L,t);
            long double shift=e<2?0:1/t;
            int k=floor(shift);long double f=shift-k;
            for(int j=0;j<n;j++){
                auto area=[&](int lim){
                    auto prefix=[&](int count){return count<=0?0.L:1.L-powl(r,count);};
                    return (1-f)*prefix(lim-j-k)+f*prefix(lim-j-k-1);
                };
                weight[2*e][j]=lroundl(Q*area(m));
                weight[2*e+1][j]=lroundl(Q*(area(2*m)-area(n)));
            }
        }
        for(int a=1;a<=(extended?m-1:n/2);a++){
            int first=extended?1:0,stop=extended?2*m:n;
            vector<int> x(n,0);
            fill(x.begin()+first,x.begin()+first+a,-1);
            fill(x.begin()+stop-a,x.begin()+stop,1);
            vector<signal> vals;
            do{
                signal p{};
                p.head=x[0];
                for(int i=0;i<n;i++){
                    for(int k=0;k<10;k++)p.evidence[k]+=weight[k][i]*x[i];
                    if(i>=2*m)p.boundary=p.boundary*3+x[i]+1;
                    if(i){p.toggles+=x[i]!=x[i-1];p.movement+=abs(x[i]-x[i-1]);}
                }
                vals.push_back(p);
            }while(next_permutation(x.begin()+first,x.begin()+stop));
            if(extended)stable_sort(vals.begin(),vals.end(),[](const signal& a,const signal& b){
                return tie(a.toggles,a.movement)<tie(b.toggles,b.movement);
            });
            const long long den=Q*m;
            auto rounded=[&](int y){return int((24LL*abs(y)+den/2)/den)*(y<0?-1:1);};
            for(size_t i=0;i<vals.size();i++){
                const auto &p=vals[i];
                for(size_t j=i+1;j<vals.size();j++){
                    const auto &q=vals[j];
                    const bool same=p.toggles==q.toggles&&p.movement==q.movement;
                    if(extended&&!same)break;
                    auto b=[&](int l){return rounded(p.evidence[l]-q.evidence[l]);};
                    int x=b(0),y=b(1),d=int(x>y)-int(x<y),g=abs(x-y);
                    g=min(g,d*(b(2)-b(3)));g=min(g,d*(b(4)-b(5)));
                    int slow=d*(b(6)-b(7));g=min(g,slow);
                    int control=extended?d*(b(8)-b(9)):0;
                    int flag=192*(g>=13)+(g>=13&&control>=0)+32*(g<0);
                    if(extended)flag+=8*(control>=13)+16*(slow>=13);
                    else flag+=8*(same&&p.boundary==q.boundary&&p.head==q.head&&x)+16*(x==0&&y==0);
                    int byte=data.get();
                    if((byte&251)!=flag){cerr<<"discrepancy "<<data.bytes<<" "<<flag<<" "<<byte<<"\n";return 4;}
                }
            }
            cerr<<n<<" "<<a<<" "<<data.bytes<<"\n";
        }
    }
    if(data.j!=data.n||getchar()!=EOF)return 5;
    cout<<data.bytes<<"\n";
}
