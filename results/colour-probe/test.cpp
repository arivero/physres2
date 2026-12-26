#define PROBE_LIBRARY
#include "probe.cpp"
void near(double d,double eps=2e-10){
    if(!(std::abs(d)<eps)) throw std::runtime_error(" failed, residual "+std::to_string(d));
}
int eps(int i,int j,int k){return (j-i)*(k-i)*(k-j)/2;}
C direct(const Mat &h,const Mat &k,const Mat &u,const Mat &v,int sign){
    C result=0;
    for(int i=0;i<3;i++) for(int j=0;j<3;j++) for(int l=0;l<3;l++)
    for(int a=0;a<3;a++) for(int b=0;b<3;b++) for(int c=0;c<3;c++){
        C left=0,right=0;
        for(int p=0;p<3;p++){
            left+=h[i][p]*double(eps(p,j,l))+h[j][p]*double(sign*eps(p,i,l));
            right+=k[a][p]*double(eps(p,b,c))+k[b][p]*double(sign*eps(p,a,c));
        }
        result+=conj(left)*u[i][a]*u[j][b]*v[l][c]*right;
    }
    return result/(sign>0 ? 6.0 : 2.0);
}
// Independent paths with forward and backward spatial orientations.
// Use the epsilon tensors directly, including both source orderings.
void check_average(const Lattice &g,const Links &s,const Probe &measurement,int t,int r){
    double six=0,anti=0;
    for(int x=0;x<g.n;x++) for(int i=0;i<3;i++) for(int sign:{1,-1}){
        int y=x;
        Mat u=unit(),v=unit();
        Mat h=magnetic(g,s,x,i);
        for(int j=0;j<r;j++){
            if(sign==1){v=v*s[i][y]; y=g.up[y][i];}
            else {y=g.dn[y][i]; v=v*adj(s[i][y]);}
        }
        int end=x;
        for(int k=0;k<t;k++){
            u=u*g.u[3][end]; end=g.up[end][3];
            v=v*g.u[3][y]; y=g.up[y][3];
        }
        for(int j=0;j<r;j++){
            if(sign==1){y=g.dn[y][i]; v=v*adj(s[i][y]);}
            else {v=v*s[i][y]; y=g.up[y][i];}
        }
        if(y!=end) throw std::logic_error("open path");
        Mat h1=magnetic(g,s,end,i);
        six+=real(direct(h,h1,u,v,1));
        anti+=real(direct(h,h1,u,v,-1));
    }
    near((six-measurement.data[t][r].six)/g.n);
    near((anti-measurement.data[t][r].anti)/g.n);
}
// A reflection transverse to the measurement axis reverses its magnetic
// clover while leaving all links of a straight axial rectangle invariant
// when the rectangle is in the fixed plane.
void check_spatial_reflection(const Lattice &g,const Links &s){
    Lattice reflected(g.l);
    auto mirror=[&](int x){
        int j=x/g.l%g.l;
        return x+((g.l-j)%g.l-j)*g.l;
    };
    for(int x=0;x<g.n;x++) for(int i=0;i<4;i++){
        int y=mirror(x);
        reflected.u[i][x]=(i==1?adj(g.u[i][g.dn[y][i]]):g.u[i][y]);
    }
    auto b=spatial(reflected,3);
    near(reflected.plaq()-g.plaq());
    for(int x=0;x<g.n;x++) if(mirror(x)==x){
        Mat h=magnetic(g,s,x,0)+magnetic(reflected,b,x,0);
        Mat u=s[0][x]+C(-1)*b[0][x];
        for(auto &row:h.e) for(C z:row) near(std::abs(z));
        for(auto &row:u.e) for(C z:row) near(std::abs(z));
    }
}
int main(){
    std::mt19937_64 rng(141414);
    Lattice g(6);
    auto randu=[&](){
        Mat m=unit();
        update(m,unit(),0,rng,false);
        return m;
    };
    for(int i=0;i<7;i++) g.sweep(5.5,rng);
    double p=g.plaq();
    g.sweep(5.5,rng,true);
    near(p-g.plaq());
    auto s=spatial(g,3);
    for(int i=0;i<3;i++) for(int x=0;x<g.n;x++){
        near(std::abs(det(s[i][x])-1.0));
        near(real(trprod(s[i][x],adj(s[i][x])))-3);
        Mat h=magnetic(g,s,x,i), h1=magnetic(g,s,g.up[x][3],i);
        Mat u=g.u[3][x],v=s[i][x]*g.u[3][g.up[x][i]]*adj(s[i][g.up[x][3]]);
        Mat w=v*adj(u),k=u*h1*adj(u);
        Reading r;
        r.add(tr(w),tr(w)*tr(h*k),tr(h*k*w),tr(k*h*w));
        near(r.six-real(direct(h,h1,u,v,1)));
        near(r.anti-real(direct(h,h1,u,v,-1)));
        Mat traceless=h*k+k*h+C(-2.0/3)*tr(h*k)*unit();
        near(3*r.six-r.anti-2*r.product+2*real(trprod(traceless,w)));
    }
    Probe f(g,3);
    check_average(g,s,f,1,1);
    check_average(g,s,f,2,2);
    check_spatial_reflection(g,s);
    std::vector<Mat> rot(g.n);
    for(auto &m:rot) m=randu();
    for(int i=0;i<4;i++) for(int x=0;x<g.n;x++)
        g.u[i][x]=rot[x]*g.u[i][x]*adj(rot[g.up[x][i]]);
    Probe a(g,3);
    near(p-g.plaq());
    for(int t=0;t<=5;t++) for(int r=0;r<=4;r++){
        Reading x=f.data[t][r],y=a.data[t][r];
        near((x.singlet-y.singlet)/g.n);
        near((x.six-y.six)/g.n);
        near((x.anti-y.anti)/g.n);
        near((x.product-y.product)/g.n);
        if(t*r==0) near((x.six-x.anti)/g.n);
    }
    double v=0,avg=0;
    constexpr int n=100000;
    double z=4;
    for(int k=0;k<n;k++){
        Quat q=draw(rng,z);
        near(q.a*q.a+q.b*q.b+q.c*q.c+q.d*q.d-1);
        avg+=q.a/n;
        v+=q.b/n;
    }
    near(avg-std::cyl_bessel_i(2,z)/std::cyl_bessel_i(1,z),0.005);
    near(v,0.005);
    std::cout<<"Colour contractions, gauge covariance, reflection and subgroup checks passed.\n";
}
