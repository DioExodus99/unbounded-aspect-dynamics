// Eight Hodgkin-Huxley sites with ohmic coupling. All times in ms, voltages in mV.
#include <algorithm>
#include <array>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

constexpr int N = 8;
using Cell = std::array<double,4>;
using State = std::array<Cell,N>;
using Vector = std::array<double,N>;
using Graph = std::array<std::vector<int>,N>;
const std::array<std::string,4> graphs={"line","ring","star","cliques"};
const std::array<std::string,4> profiles={"source","receiver","even","uniform"};

double ratio(double x) {return std::abs(x)<1e-9 ? 1+x/2 : x/(-std::expm1(-x));}
std::array<double,6> rates(double v) {
    return {ratio((v+40)/10),4*std::exp(-(v+65)/18),.07*std::exp(-(v+65)/20),
            1/(1+std::exp(-(v+35)/10)),.1*ratio((v+55)/10),.125*std::exp(-(v+65)/80)};
}
Graph edges(int kind){
    Graph g;
    auto link=[&](int a,int b){g[a].push_back(b); g[b].push_back(a);};
    if(kind<=1){for(int j=1;j<N;j++)link(j-1,j);if(kind==1)link(0,7);}
    if(kind==2){for(int j=1;j<N;j++)link(0,j);}
    if(kind==3){for(int j=0;j<N;j++)for(int k=0;k<j;k++)if(k/4==j/4)link(k,j);link(3,4);}
    return g;
}
State deriv(const State &s,const Graph &g,const Vector &ek,double coupling,double current){
    State d{};
    for(int j=0;j<N;j++){
        auto [v,m,h,n]=s[j];
        auto [am,bm,ah,bh,an,bn]=rates(v);
        double connection=0;
        for(int k:g[j])connection+=s[k][0]-v;
        d[j]={current*(j==0)+coupling*connection-120*m*m*m*h*(v-50)-36*n*n*n*n*(v-ek[j])-.3*(v+54.387),
              am*(1-m)-bm*m,ah*(1-h)-bh*h,an*(1-n)-bn*n};
    }
    return d;
}
State advance(const State &s,const Graph &g,const Vector &ek,double coupling,double current,double dt){
    State mid=s, next=s;
    auto k=deriv(s,g,ek,coupling,current);
    for(int j=0;j<N;j++)for(int h=0;h<4;h++)mid[j][h]+=dt*k[j][h]/2;
    k=deriv(mid,g,ek,coupling,current);
    for(int j=0;j<N;j++)for(int h=0;h<4;h++)next[j][h]+=dt*k[j][h];
    return next;
}
std::string simulate(int id,double dt){
    int k=id;
    int gap=std::array<int,3>{2,8,18}[k%3]; k/=3;
    double coupling=std::array<double,4>{0,.25,1,3}[k%4];k/=4;
    double increment=std::array<double,4>{0,.2,.4,.8}[k%4];k/=4;
    int profile=k%4, kind=k/4;
    Graph g=edges(kind); Vector ek{};
    for(int j=0;j<N;j++){
        double weight=profile==0?8*(j==0):profile==1?8*(j==7):profile==2?2*(j%2==0):1;
        ek[j]=-77+1000*8.314462618*279.45/96485.33212*std::log1p(weight*increment/3.5);
    }
    auto [am,bm,ah,bh,an,bn]=rates(-65);
    State s; s.fill({-65,am/(am+bm),ah/(ah+bh),an/(an+bn)});
    for(int t=0;t<std::lround(40/dt);t++)s=advance(s,g,ek,coupling,0,dt);
    State control=s;
    Vector peak{}; std::array<int,N> spikes{}, sham{};
    double first=-1, sham_first=-1;
    for(int t=0;t<std::lround(46/dt);t++){
        double time=(t+.5)*dt;
        double cur=(time>=2 && time<3)||(time>=2+gap && time<3+gap) ? 18:0;
        State next=advance(s,g,ek,coupling,cur,dt), ref=advance(control,g,ek,coupling,0,dt);
        for(int j=0;j<N;j++){
            if(!std::isfinite(next[j][0])||!std::isfinite(ref[j][0]))throw std::runtime_error("divergent");
            if(s[j][0]<0 && next[j][0]>=0){
                spikes[j]++; if(j==7 && first<0)first=dt*(t-s[j][0]/(next[j][0]-s[j][0]));
            }
            if(control[j][0]<0 && ref[j][0]>=0){
                sham[j]++; if(j==7 && sham_first<0)sham_first=dt*(t-control[j][0]/(ref[j][0]-control[j][0]));
            }
            peak[j]=std::max(peak[j],std::abs(next[j][0]-ref[j][0]));
        }
        s=next; control=ref;
    }
    double norm=0; for(auto v:peak)norm+=v*v; norm=std::sqrt(norm);
    double angle=norm ? std::acos(std::clamp(peak[0]/norm,0.,1.))*180/std::acos(-1.):0;
    std::ostringstream row;
    row<<std::setprecision(11)<<4509+id<<'\t'<<dt<<'\t'<<graphs[kind]<<'\t'<<profiles[profile]<<'\t'<<increment<<'\t'<<coupling<<'\t'<<gap
       <<'\t'<<first<<'\t'<<sham_first<<'\t'<<norm<<'\t'<<angle;
    for(int v:spikes)row<<'\t'<<v;
    for(int v:sham)row<<'\t'<<v;
    for(double v:peak)row<<'\t'<<v;
    return row.str();
}
int main(){
    std::cout<<"phase\tdt\tgraph\tprofile\tmean_K_mM\tcoupling\tgap\tfirst7_ms\tsham_first7_ms\tpeak_vector_norm_mV\tangle_from_source_deg";
    for(auto name:{"spikes","sham","peak_mV"})for(int i=0;i<N;i++)std::cout<<'\t'<<name<<i;
    std::cout<<'\n';
    std::vector<std::string> rows(1536);
    #pragma omp parallel for schedule(static)
    for(int i=0;i<1536;i++)rows[i]=simulate(i/2,i%2?.01:.02);
    for(const auto &row:rows)std::cout<<row<<'\n';
}
