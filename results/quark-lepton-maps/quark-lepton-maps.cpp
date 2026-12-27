// g++ -std=gnu++17 -O2 quark-lepton-maps.cpp -lquadmath -o /tmp/quark-lepton-maps
// Two tree-level flavour maps. The sensitivity columns use standardized deviations from the twelve inputs.
#include <array>
#include <quadmath.h>
#include <cstdio>
#include <algorithm>
using Q=__float128;
struct Z {
 Q x=0,y=0;
 Z(Q a=0,Q b=0):x(a),y(b){}
 Z operator+(Z b)const{return {x+b.x,y+b.y};}
 Z operator-(Z b)const{return {x-b.x,y-b.y};}
 Z operator*(Z b)const{return {x*b.x-y*b.y,x*b.y+y*b.x};}
 Z operator*(Q b)const{return {x*b,y*b};}
 Z conj()const{return {x,-y};}
 Q norm()const{return x*x+y*y;}
};
#define EACH for(int i=0;i<3;i++) for(int j=0;j<3;j++)
struct M {
 Z v[3][3]{};
 M(Q a=0){for(int i=0;i<3;i++)v[i][i]=a;}
 Z* operator[](int i){return v[i];}
 M operator-(M b)const {M a; EACH a[i][j]=v[i][j]-b[i][j];return a;}
 M operator+(M b)const {M a; EACH a[i][j]=v[i][j]+b[i][j];return a;}
 M operator*(M b)const {M a; EACH for(int k=0;k<3;k++)a[i][j]=a[i][j]+v[i][k]*b[k][j];return a;}
 M operator*(Q b)const {M a; EACH a[i][j]=v[i][j]*b;return a;}
 M dag()const {M a; EACH a[i][j]=v[j][i].conj();return a;}
 Q trace()const{return v[0][0].x+v[1][1].x+v[2][2].x;}
 // Independent cofactor route for the direct heavy block, positive Hermitian.
 M inv()const{M a; EACH {
 int u=(j+1)%3,w=(j+2)%3,k=(i+1)%3,l=(i+2)%3;
 a[i][j]=v[u][k]*v[w][l]-v[u][l]*v[w][k];}
 return a*(3/((*this)*a).trace());}
};
Q largest(Q T,Q R,Q P){
 Q x=T;
 for(int k=0;k<10;k++) x-=(((x-T)*x+P*R)*x-P)/((3*x-2*T)*x+P*R);
 return x;
}
M projector(M a,Q x,Q y,Q z){return (a-M(y))*(a-M(z))*(1/((x-y)*(x-z)));}
Q nrm(M a){Q t=0;EACH t+=a[i][j].norm();return sqrtq(t);}
const char* names[]={"u","c","t","d","s","b","l","h","theta12","theta23","theta13","delta"};
const char* obs[]={"z1","z2","z3","r","ym","width","ym/yh","z1/(q^2 z3)","t","y0","p1","p2","p3","G12sq","G13sq","direct width","relative width discrepancy","P2 idempotency","K spectrum residual","Higgs map residual"};
using Out=std::array<Q,20>;
Q sq(Q x){return x*x;}
Out calculate(bool sm,int vary=-1,Q step=0){
 Q a[]={2.76Q,1390,502000,5.2Q,103,6000,2.1128Q,7889,0.22702Q,0.03823Q,0.00337Q,1.139Q};
 Q e[]={0.07Q,30,8100,0.1Q,2,70,0.002Q,8,0.00082Q,0.00038Q,0.00007Q,0.023Q};
 if(vary>=0)a[vary]+=step*e[vary];
 for(int i=0;i<8;i++)a[i]*=1e-6Q*sqrtq(901)/(i<3?30:1);
 Q *u=a,*d=a+3,q=a[6]/a[7];
 M R12(1),R23(1),U13(1);
 R12[0][0]=R12[1][1]=cosq(a[8]);R12[0][1]=sinq(a[8]);R12[1][0]=-sinq(a[8]);
 R23[1][1]=R23[2][2]=cosq(a[9]);R23[1][2]=sinq(a[9]);R23[2][1]=-sinq(a[9]);
 U13[0][0]=U13[2][2]=cosq(a[10]);
 U13[0][2]=Z(cosq(a[11]),-sinq(a[11]))*sinq(a[10]);U13[2][0]=U13[0][2].conj()*(-1);
 M V=R23*U13*R12,S,Si,L,C,F;
 Q P=1;
 for(int i=0;i<3;i++){
  P*=sq((sm?1/u[i]:u[i])/d[i]);
  L[i][i]=sm?sq(d[i]):1/sq(u[i]);
 }
 EACH {
  if(sm){
   S[i][j]=V[i][j].conj()*(1/(u[i]*d[j]));Si[j][i]=V[i][j]*(u[i]*d[j]);
   C[i][j]=V[i][j].conj()*(1/d[j]);F[i][i]=u[i];
  } else {
   S[j][i]=V[i][j]*(u[i]/d[j]);Si[i][j]=V[i][j].conj()*(d[j]/u[i]);
   C[i][i]=u[i]; F[i][j]=V[i][j].conj()*d[j];
  }
 }
 M K=S.dag()*S,Ki=Si*Si.dag();
 Q T=K.trace(),R=Ki.trace(),z3=largest(T,R,P),z1=1/largest(R,T,1/P),z2=P/(z1*z3);
 Q r=(z2-z1)/(z3-z1),ym=a[6]/sqrtq(q*q+(1-q*q)*r);
 Q t2=(1-q*q)/(q*q*z3-z1),y0=a[7]*sqrtq(1+t2*z1);
 M P1=projector(Ki,1/z1,1/z2,1/z3),P3=projector(K,z3,z2,z1),P2=M(1)-P1-P3;
 auto p=[&](Q x){return t2*x/(1+t2*x);};
 Q g12=(P1*L*P2*L).trace(),g13=(P1*L*P3*L).trace();
 Q width=sq(p(z2)/p(z3))*g12/g13;
 M B=(C*C.dag()*t2+F*F.dag()).inv()*C;
 M J=B.dag()*B;
 Q direct=(P1*J*P2*J).trace()/(P1*J*P3*J).trace();
 return {z1,z2,z3,r,ym,width,ym/a[7],z1/z3/sq(q),sqrtq(t2),y0,p(z1),p(z2),p(z3),g12,g13,direct,
 fabsq(direct/width-1),nrm(P2*P2-P2),nrm(K-P1*z1-P2*z2-P3*z3)/z3,nrm(C-F*S)/nrm(C)};
}
int main(){
 for(bool sm:{false,true}){
  puts(sm?"inverse product":"pencil");
  Out x=calculate(sm),sum{};
  for(int j=0;j<20;j++)printf("%-26s %.13Le\n",obs[j],(long double)x[j]);
  printf("input           z1           z2           z3            r           ym        width        ym/yh     z1/(q²z3)\n");
  Q err=0;
  for(int k=0;k<12;k++){
   printf("%-8s",names[k]);
   Q h=1e-6Q;
   auto f=calculate(sm,k,h),g=calculate(sm,k,-h),v=calculate(sm,k,h/2),w=calculate(sm,k,-h/2);
   for(int j=0;j<8;j++){
    Q b=(v[j]-w[j])/(h*x[j]),a=(f[j]-g[j])/(2*h*x[j]),s=(4*b-a)/3;
    err=fmaxq(err,fabsq(a-b));sum[j]+=fabsq(s);
    printf(" %12.6Le",(long double)s);
   }
   puts("");
  }
  printf("sum abs ");
  for(int j=0;j<8;j++)printf(" %12.6Le",(long double)sum[j]);
  puts("");
  printf("abs err ");
  for(int j=0;j<8;j++)printf(" %12.6Le",(long double)(x[j]*sum[j]));
  puts("");
  printf("max step difference %Le\n",(long double)err);
 }
}
