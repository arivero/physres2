// Static colour probes on a periodic four-dimensional Wilson lattice.
// Compile with a C++20 compiler. See README for the protocol and interpretation.
#include "wilson.hpp"
#include <iostream>
#include <iomanip>
#include <string>
#include <chrono>
#include <algorithm>
#include <filesystem>
#include <fstream>
#include <sstream>

Mat smooth(const Mat &u, const Mat &staple) {
    // Gauge-covariant spatial smearing, a Cayley step using the traceless
    // antihermitian part of staple * u^dagger. Remove the determinant phase.
    Mat m=staple*adj(u), a=C(0.025)*(m+C(-1)*adj(m));
    C avg=tr(a)/3.0;
    for(int i=0;i<3;i++) a[i][i]-=avg;
    Mat minus=unit()+C(-1)*a, plus=unit()+a;
    Mat d=adjugate(minus);
    C detm=minus[0][0]*d[0][0]+minus[0][1]*d[1][0]+minus[0][2]*d[2][0];
    Mat y=(std::polar(1.0,2.0*std::arg(detm)/3.0)/detm)*(plus*d*u);
    return y;
}
Links spatial(const Lattice &g,int depth){
    Links a,b;
    for(int i=0;i<3;i++){
        a[i]=g.u[i]; b[i].resize(g.n);
    }
    for(int step=0;step<depth;step++){
        for(int i=0;i<3;i++) for(int x=0;x<g.n;x++)
            b[i][x]=smooth(a[i][x],g.staple(a,x,i,3));
        std::swap(a,b);
    }
    return a;
}
Mat magnetic(const Lattice &g,const Links &a,int x,int i){
    // Four oriented plaquettes in the transverse plane, based at x.
    int j=(i+1)%3,k=(i+2)%3;
    int y=g.dn[x][j],z=g.dn[x][k],w=g.dn[y][k];
    Mat p=a[j][x]*a[k][g.up[x][j]]*adj(a[j][g.up[x][k]])*adj(a[k][x]);
    p+=a[k][x]*adj(a[j][g.up[y][k]])*adj(a[k][y])*a[j][y];
    p+=adj(a[j][y])*adj(a[k][w])*a[j][w]*a[k][z];
    p+=adj(a[k][z])*a[j][z]*a[k][g.up[z][j]]*adj(a[j][x]);
    Mat h=C(0,-0.125)*(p+C(-1)*adj(p));
    C t=tr(h)/3.0;
    for(int l=0;l<3;l++) h[l][l]-=t;
    return h;
}
struct Reading {
    double singlet=0,anti=0,six=0,product=0;
    void add(C w,C x,C y,C z){
        singlet+=real(w)/3;
        anti+=real(z);
        six+=real(2.0*(x-y)-z)/3;
        product+=real(x)/3;
    }
    void write(std::ostream &o,double norm) const {
        for(double x:{singlet,anti,six,product}) o<<','<<x/norm;
    }
};

struct Probe {
    static constexpr int rmax=4,tmax=5;
    Reading data[tmax+1][rmax+1]{};
    int sites;
    explicit Probe(const Lattice &g,int depth):sites(g.n){
        Links s=spatial(g,depth);
        // H along the separation axis. Average over the three unoriented
        // spatial axes and both signs. The time links are unsmeared.
        std::vector<Mat> h(g.n),time(g.n,unit()),k(g.n),kh(g.n),hk(g.n);
        std::vector<int> end(g.n);
        for(int i=0;i<3;i++){
            for(int x=0;x<g.n;x++){
                h[x]=magnetic(g,s,x,i);
                end[x]=x;
                time[x]=unit();
            }
            for(int t=0;t<=tmax;t++){
                for(int x=0;x<g.n;x++){
                    if(t>0){
                        time[x]=time[x]*g.u[3][end[x]];
                        end[x]=g.up[end[x]][3];
                    }
                    k[x]=time[x]*h[end[x]]*adj(time[x]);
                    kh[x]=k[x]*h[x];
                    hk[x]=adj(kh[x]);
                    C x0=tr(kh[x]);
                    data[t][0].add(3.0,3.0*x0,x0,x0);
                }
                if(t==0) continue;
                // W is closed at the lower x. For the reversed spatial
                // orientation the same loop is carried to the lower y.
                for(int x=0;x<g.n;x++){
                    Mat bottom=unit(),top=unit();
                    int y=x;
                    for(int r=1;r<=rmax;r++){
                        bottom=bottom*s[i][y];
                        top=top*s[i][end[y]];
                        y=g.up[y][i];
                        Mat edge=top*adj(time[y])*adj(bottom);
                        Mat w=time[x]*edge;
                        Mat rev=adj(bottom)*time[x]*top*adj(time[y]);
                        // w goes up in time first. The spectator runs
                        // forward with the triplet, hence use w^dagger.
                        w=adj(w);
                        data[t][r].add(tr(w),tr(w)*tr(kh[x]),trprod(hk[x],w),trprod(kh[x],w));
                        data[t][r].add(tr(rev),tr(rev)*tr(kh[y]),trprod(hk[y],rev),trprod(kh[y],rev));
                    }
                }
            }
        }
        for(int r=1;r<=rmax;r++) data[0][r]=data[0][0];
    }
    static void header(std::ostream &o) {
        o<<"sample,plaquette";
        for(int t=0;t<=tmax;t++) for(int r=0;r<=rmax;r++)
            for(char label:std::string("SA6P")) o<<','<<label<<'_'<<t<<'_'<<r;
        o<<'\n';
    }
    void write(std::ostream &o,int sample,double p) const {
        o<<std::setprecision(13)<<sample<<','<<p;
        for(int t=0;t<=tmax;t++) for(int r=0;r<=rmax;r++)
            data[t][r].write(o,3.0*sites*(r && t?2:1));
        o<<'\n';
    }
};

#ifndef PROBE_LIBRARY
int main(int argc,char **argv){
    if(argc!=9){
        std::cerr<<"usage: probe L beta seed hot warmup samples cycles_per_sample smear_depth\n";
        return 2;
    }
    int l=std::stoi(argv[1]);
    double beta=std::stod(argv[2]);
    std::mt19937_64 rng(std::stoull(argv[3]));
    int hot=std::stoi(argv[4]),warm=std::stoi(argv[5]),ns=std::stoi(argv[6]);
    int cycles=std::stoi(argv[7]),depth=std::stoi(argv[8]);
    if(l<10 || l>40 || beta<=0 || cycles<1 || depth<0 || depth>100 || ns<1 || warm<0)
        throw std::invalid_argument("out of range");
    Lattice g(l);
    if(hot) for(int j=0;j<4;j++) g.sweep(0,rng);
    auto step=[&](){g.sweep(beta,rng);g.sweep(beta,rng,true);g.sweep(beta,rng,true);};
    for(int j=1;j<=warm;j++){
        step();
        if(j%25==0) std::cerr<<"warmup "<<j<<' '<<g.plaq()<<'\n';
    }
    auto start=std::chrono::steady_clock::now();
    Probe::header(std::cout);
    for(int j=1;j<=ns;j++){
        for(int k=0;k<cycles;k++) step();
        Probe(g,depth).write(std::cout,j,g.plaq());
        if(j==1 || j%25==0){
            std::cout.flush();
            double elapsed=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
            std::cerr<<"samples "<<j<<" time "<<elapsed<<" s\n";
        }
    }
}
#endif
