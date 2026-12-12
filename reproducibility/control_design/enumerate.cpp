// Exact finite support, prior 1/2. Independent of the random sampler.
// Calculate each allowed sequence once, including the unobserved reporting-direction mixture.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <stdexcept>
#include <omp.h>
using namespace std;
struct Cell {double normal[2],flip[2]; int32_t diff[6];};
static_assert(sizeof(Cell)==56);
using Row=array<double,16>;
struct Prefix {double a,b,c,d; int s[6];};
inline Prefix extend(const Prefix &u,const Cell &v){
    Prefix z{u.a*v.normal[0],u.b*v.normal[1],u.c*v.flip[0],u.d*v.flip[1],{}};
    for(int m=0;m<6;m++)z.s[m]=u.s[m]+v.diff[m];
    return z;
}
int main(int argc,char** argv){
    if(argc!=3)throw runtime_error("enumerate cells.bin expectations.bin");
    ifstream in(argv[1],ios::binary);
    ofstream out(argv[2],ios::binary);
    const int bins[]={3,3,6,5,7};
    for(int f=0;f<50;f++){
        const int k=bins[f%5];
        Cell p[41][7];
        if(!in.read((char*)p,sizeof p))throw runtime_error("missing cells");
        array<Row,10000> rows{};
        #pragma omp parallel for schedule(static)
        for(int i=0;i<10000;i++){
            Row &r=rows[i];
            auto step=[&](auto&& self,int h,Prefix u)->void{
                const int id[]={0,1+i/1000,11+i/100%10,21+i/10%10,31+i%10};
                for(int j=0;j<k;j++){
                    auto z=extend(u,p[id[h]][j]);
                    if(h<4){self(self,h+1,z); continue;}
                    for(int m=0;m<6;m++){
                        double select=(z.s[m]>0)-(z.s[m]<0);
                        r[m]+=select*(z.a-z.b);
                        r[6+m]+=select*(z.c-z.d);
                    }
                    r[12]+=max(z.a,z.b);
                    r[13]+=max(z.c,z.d);
                    r[14]+=max(z.a+z.c,z.b+z.d);
                    r[15]+=z.a+z.b+z.c+z.d;
                }
            };
            step(step,0,{1,1,1,1,{}});
            for(int m=0;m<12;m++)r[m]=.5+.25*r[m];
            r[12]*=.5; r[13]*=.5; r[14]*=.25; r[15]*=.25;
        }
        if(!out.write((char*)rows.data(),sizeof rows))throw runtime_error("write");
    }
}
