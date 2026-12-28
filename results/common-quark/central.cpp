// g++ -std=c++17 -O2 central.cpp -o /tmp/select-quarks
// Central values and linearized sensitivities for the common portal.
// Inputs only: six quark coefficients, two lepton endpoints and CKM.
#include <array>
#include <cmath>
#include <complex>
#include <cstdio>
#include <algorithm>
using namespace std;
using R=long double; using C=complex<R>;
using V=array<R,3>; using M=array<V,3>; using Z=array<array<C,3>,3>;
constexpr int I[]={0,1,2};
constexpr R sq(R x){return x*x;}
V a{},b{};
Z CKM{},N{};
R E,Tau;
void initialize(int col=-1,R shift=0){
 R p[]={2.76L,1390.L,502000.L,5.2L,103.L,6000.L,2.1128L,7889.L,.22702L,.03823L,.00337L,1.139L};
 R sigma[]={.07L,30,8100,.1L,2,70,.002L,8,.00082L,.00038L,.00007L,.023L};
 if(col>=0)p[col]+=shift*sigma[col];
 for(int i:I){a[i]=p[i]/p[2];b[i]=p[3+i]/p[5];}
 E=p[6];Tau=p[7];N=Z{};
 R x=p[8],y=p[9],z=p[10];
 R s=sin(x),c=cos(x),t=sin(y),d=cos(y),r=sin(z),e=cos(z);C h=polar(1.L,p[11]);
 CKM[0]={c*e,s*e,r*conj(h)};
 CKM[1]={-s*d-c*t*r*h,c*d-s*t*r*h,t*e};
 CKM[2]={s*t-c*d*r*h,-c*t-s*d*r*h,d*e};
 for(int i:I)for(int j:I)for(int h:I)N[i][j]+=CKM[i][h]*conj(CKM[j][h])*sq(b[h]);
}
struct Root {R U,tau;};
Root largest(V d,V A,V B,V w){
 R S=0,P=0,K=1,T=0,W=0;
 for(int i:I){
   R q=d[(i+1)%3]*d[(i+2)%3];
   S+=d[i]*A[i]; P+=q*B[i]; K*=d[i];
   T+=d[i]*(2*(1-w[i])-(A[i]-1)); W+=q*(2*(1-w[i])-(B[i]-1));
 }
 R u=S;for(int it=0;it<25;it++)u-=(((u-S)*u+P)*u-K)/(3*u*u-2*S*u+P);
 return {u,(u*T-W)/(3*u*u-2*S*u+P)};
}
using Result=array<R,8>;
Result lepton(R delta){
 R q=E/Tau,s=(4+sq(delta)-2*delta)/6,t=(4+sq(delta)+2*delta)/6;
 R l=0,h=.092L;
 if(s<1.9L||t<1.9L||s>95||t>95||max(s/t,t/s)>2.4L) puts("outside analytic bound");
 for(int it=0;it<=80;it++){
   R x=(h+l)/2,u=2*(1+x)-sqrt(3*(1+4*x+x*x)),p=(u-x)/(1-x);
   V d{sq(sq(x)),sq(sq(u)),1},di{1,sq(sq(x/u)),sq(sq(x))};
   V w{p,0,1-p},A{1+s*(1-p),1+t,1+s*p},B{1+t*(1-p),1+s,1+t*p};
   Root up=largest(d,A,B,w),vp=largest(di,B,A,w);R U=up.U,Vv=vp.U;
   R r=x*x/sqrt(U*Vv),mid=u*u*sqrt(Vv)/U;
   if(r<q)l=x;else h=x;
   if(it==80)return {delta,x,u,p,mid*Tau,up.tau,13.L/3+sq(delta)/3,up.tau*up.tau/2};
 }
 return {};
}
M mul(M A,M B){M C{};for(int i:I)for(int j:I)for(int l:I)C[i][j]+=A[i][l]*B[l][j];return C;}
M tr(M A){for(int i:I)for(int j:I)if(i<j)swap(A[i][j],A[j][i]);return A;}
M inv(M A){M B{};R D=A[0][0]*A[1][1]-A[0][1]*A[1][0];B[0][0]=A[1][1]/D; B[1][1]=A[0][0]/D; B[0][1]=-A[0][1]/D;B[1][0]=-A[1][0]/D;B[2][2]=1;return B;}
void check(int i,int j,int k,R x,R y,C phase,R dlt){
 R l=real(N[i][i]),r=real(N[j][j]),s=real(N[i][j]*phase),c=2/sqrt(3.L),h=1/sqrt(3.L),q=dlt/(2*sqrt(3.L));
 M L{},U{},O{},T{};
 L[0][0]=sqrt(l);L[1][0]=s/L[0][0];L[1][1]=sqrt(r-L[1][0]*L[1][0]);L[2][2]=1;
 U[0][0]=x;U[1][1]=y;U[2][2]=a[k];
 M K=mul(inv(L),mul(U,tr(inv(L))));
 R t=atan2(2*K[0][1],K[0][0]-K[1][1])/2;
 O[0][0]=O[1][1]=cos(t);O[1][0]=sin(t);O[0][1]=-sin(t);O[2][2]=1;
 T[0][0]=c+q;T[0][1]=h-q;T[1][0]=h+q;T[1][1]=c-q;T[2][2]=1;
 R tol=0,nu=0,nd=0;
 for(int perm:{0,1}){
  M F=tr(mul(L,O));if(perm)swap(F[0],F[1]);
  M H=mul(F,tr(F)),W=mul(T,tr(T));
  for(int m:{0,1}) for(int n:{0,1})F[m][n]*=sqrt(W[m][m]/H[m][m])*(m==0?1:copysign(1.L,H[0][1]));
  M rot=mul(inv(T),F),unit=mul(rot,tr(rot)),V=inv(F),up=mul(tr(V),mul(U,V));
  for(int m:I)for(int n:I)tol=max(tol,abs(unit[m][n]-(m==n)));
  tol=max(tol,abs(up[0][1]));for(int m:I)nu=max(nu,abs(up[m][m]));
  C w0=V[0][0]*N[i][k]*phase+V[1][0]*N[j][k],p[]={phase,1.L,w0/abs(w0)},pc[]={1.L,C(0,1),1.L};
  int a[]={i,j,k};
  Z down{};R fn=0;
  for(int m:I)for(int n:I){
    for(int u:I)for(int v:I)down[m][n]+=pc[m]*V[u][m]*p[u]*N[a[u]][a[v]]*conj(p[v])*V[v][n]*conj(pc[n]);
    tol=max(tol,abs(imag(down[m][n])));fn+=norm(down[m][n]);
  }
  nd=max(nd,sqrt(sqrt(fn)));
 }
 if(tol>1e-14L) printf("Reconstruction failed with residual %.4Le\n",tol);
}
Result solve(int k,int sig,int sign,int col=-1,R shift=0){
 initialize(col,shift);
 int i=(k+1)%3,j=(k+2)%3;
 if(i>j)swap(i,j);
 R x=a[i]*sig,y=a[j],l=real(N[i][i]),r=real(N[j][j]),m=norm(N[i][k]),n=norm(N[j][k]);
 C z=N[i][j],w=N[i][k]*conj(N[j][k]),u=(y*m-x*n)*z-(y*l-x*r)*w;
 C phase=C(0,1)*conj(u)/abs(u);
 R s=real(z*phase),t=real(w*phase);
 R disc=sq(x*r-y*l)+4*x*y*s*s;
 R eff=abs((x-y)*s)/sqrt(disc),del2=6*eff-8;
 if(del2<0||!isfinite(del2)){puts("no solution");return {};}
 R delta=sign*sqrt(del2);
 if(col<0){
    R cp=imag(z*conj(w));
    R alt=abs((x-y)*cp)/sqrt(norm(u)+4*x*y*cp*cp);
    if(abs(alt-eff)>1e-10L)puts("phase-free check failed");
    check(i,j,k,x,y,phase,delta);
 }
 return lepton(delta);
}
int main(){
 puts("axis rel  [delta,x,u,p, 10^6y_mid cos beta, signed normalized tau, Gram, tau fraction]");
 for(int k:I)for(int sig:{-1,1})for(int sign:{-1,1}){
    Result r=solve(k,sig,sign),err{};
    for(int col=0;col<12;col++){
       R step=.00001L;
       Result left=solve(k,sig,sign,col,-step),right=solve(k,sig,sign,col,step);
       for(int j=0;j<8;j++)err[j]+=abs(right[j]-left[j])/(2*step);
    }
    printf("%d %+d",k,sig);for(R p:r)printf(" %.9Lf",p);puts("");
    printf("box ");for(R p:err)printf(" %.9Lf",p);puts("");
 }
}
