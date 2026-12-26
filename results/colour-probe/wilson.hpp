// Finite-volume SU(3) Wilson sampler. One sweep visits all links.
#pragma once
#include <array>
#include <cmath>
#include <complex>
#include <random>
#include <stdexcept>
#include <vector>
#include <numbers>
using C = std::complex<double>;
using std::conj;
using std::real;
using std::imag;
using std::sqrt;

struct Mat {
    C e[3][3]{};
    auto &operator[](int i) { return e[i]; }
    const auto &operator[](int i) const { return e[i]; }
    Mat &operator+=(const Mat &b) {
        for (int i=0;i<3;i++) for (int j=0;j<3;j++) e[i][j]+=b[i][j];
        return *this;
    }
};
inline Mat unit(){
    Mat m;
    for(int i=0;i<3;i++) m[i][i]=1;
    return m;
}
inline Mat operator*(C c,Mat a) {
    for(auto &row:a.e) for(auto &z:row) z*=c;
    return a;
}
inline Mat operator+(Mat a,const Mat &b){return a+=b;}
inline Mat adj(const Mat &a) {
    Mat b;
    for(int i=0;i<3;i++) for(int j=0;j<3;j++) b[i][j]=conj(a[j][i]);
    return b;
}
inline Mat operator*(const Mat &a,const Mat &b){
    Mat m;
    for(int i=0;i<3;i++) for(int j=0;j<3;j++)
        m[i][j]=a[i][0]*b[0][j]+a[i][1]*b[1][j]+a[i][2]*b[2][j];
    return m;
}
inline C tr(const Mat &a){return a[0][0]+a[1][1]+a[2][2];}
inline C trprod(const Mat &a,const Mat &b){
    C z=0;
    for(int i=0;i<3;i++) for(int j=0;j<3;j++) z+=a[i][j]*b[j][i];
    return z;
}
inline Mat adjugate(const Mat &a) {
    Mat b;
    for(int i=0;i<3;i++) for(int j=0;j<3;j++){
        int r=(i+1)%3,s=(i+2)%3,u=(j+1)%3,v=(j+2)%3;
        b[j][i]=a[r][u]*a[s][v]-a[r][v]*a[s][u];
    }
    return b;
}
inline C det(const Mat &a){
    const Mat d=adjugate(a);
    return a[0][0]*d[0][0]+a[0][1]*d[1][0]+a[0][2]*d[2][0];
}
inline void normalize(Mat &u){
    // Round-off correction for a product of special unitary matrices.
    for(int i=0;i<2;i++){
        if(i==1){
            C p=0;
            for(int j=0;j<3;j++) p+=u[1][j]*conj(u[0][j]);
            for(int j=0;j<3;j++) u[1][j]-=p*u[0][j];
        }
        double n=0;
        for(C v:u[i]) n+=std::norm(v);
        double s=1/sqrt(n);
        for(C &v:u[i]) v*=s;
    }
    for(int j=0;j<3;j++){
        int r=(j+1)%3,s=(j+2)%3;
        u[2][j]=conj(u[0][r]*u[1][s]-u[0][s]*u[1][r]);
    }
}
struct Quat { double a,b,c,d; };
inline Quat draw(std::mt19937_64 &engine,double k) {
    // Surface measure on S^3 tilted by exp(k a), 1-a from a truncated
    // gamma proposal at large k and uniform a at small k.
    auto rnd=[&](){return ((engine()>>12)+0.5)*0x1.0p-52;};
    constexpr double tau=2*std::numbers::pi;
    double a;
    if(k<1){
        do a=2*rnd()-1;
        while(rnd()>sqrt(1-a*a)*std::exp(k*(a-1)));
    }else{
        double x;
        do {
            double c=std::cos(tau*rnd());
            double l1=-std::log(rnd()),l2=-std::log(rnd());
            x=(l1+l2*c*c)/k;
        }while(x>=2 || rnd()>sqrt(1-x/2));
        a=1-x;
    }
    double mu=2*rnd()-1, phi=tau*rnd(), r=sqrt(1-a*a);
    double p=r*sqrt(1-mu*mu);
    return {a,mu*r,p*std::cos(phi),p*std::sin(phi)};
}
inline void rotate(Mat &m,int i,int j,Quat r){
    C x(r.a,r.b), y(r.c,r.d);
    for(int l=0;l<3;l++){
        C u=m[i][l],v=m[j][l];
        m[i][l]=x*u+y*v;
        m[j][l]=conj(x)*v-conj(y)*u;
    }
}
inline void update(Mat &u,const Mat &staple,double beta,std::mt19937_64 &rng,bool reflect){
    Mat m=u*adj(staple);
    for(auto [i,j]:std::array<std::pair<int,int>,3>{{{0,1},{1,2},{0,2}}}){
        double a=real(m[i][i]+m[j][j]), b=imag(m[j][j]-m[i][i]);
        double c=real(m[j][i]-m[i][j]), d=-imag(m[j][i]+m[i][j]);
        double h=sqrt(a*a+b*b+c*c+d*d);
        if(h<1e-14){a=1;b=c=d=0;}
        else{a/=h;b/=h;c/=h;d/=h;}
        Quat q;
        if(reflect) q={2*a*a-1,2*a*b,2*a*c,2*a*d};
        else {
            auto [w,x,y,z]=draw(rng,beta*h/3);
            q={a*w-b*x-c*y-d*z,b*w+a*x+d*y-c*z,
               c*w-d*x+a*y+b*z,d*w+c*x-b*y+a*z};
        }
        rotate(u,i,j,q);
        rotate(m,i,j,q);
    }
    normalize(u);
}

using Links=std::array<std::vector<Mat>,4>;
struct Lattice {
    int l,n;
    Links u;
    std::vector<std::array<int,4>> up,dn;
    explicit Lattice(int size):l(size),n(l*l*l*l),up(n),dn(n){
        int stride=1;
        for(int mu=0;mu<4;mu++){
            u[mu].assign(n,unit());
            for(int x=0;x<n;x++){
                int k=x/stride%l;
                up[x][mu]=x+stride*(k==l-1?1-l:1);
                dn[x][mu]=x+stride*(k==0?l-1:-1);
            }
            stride*=l;
        }
    }
    Mat staple(const Links &s,int x,int mu,int omit=-1) const {
        Mat v;
        for(int nu=0;nu<4;nu++) if(nu!=mu && nu!=omit) {
            int y=dn[x][nu];
            v+=s[nu][x]*s[mu][up[x][nu]]*adj(s[nu][up[x][mu]]);
            v+=adj(s[nu][y])*s[mu][y]*s[nu][up[y][mu]];
        }
        return v;
    }
    void sweep(double beta,std::mt19937_64 &rng,bool reflect=false){
        for(int mu=0;mu<4;mu++) for(int x=0;x<n;x++)
            update(u[mu][x],staple(u,x,mu),beta,rng,reflect);
    }
    double plaq() const {
        double p=0;
        for(int mu=0;mu<4;mu++) for(int nu=0;nu<mu;nu++)
            for(int x=0;x<n;x++)
                p+=real(trprod(u[mu][x]*u[nu][up[x][mu]],
                    adj(u[nu][x]*u[mu][up[x][nu]])));
        return p/(18*n);
    }
};
