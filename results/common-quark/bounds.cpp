// Independent marginal-box test after freezing the common-portal predictions.
// g++ -O3 -std=c++17 -fno-fast-math -ffp-contract=off bounds.cpp -o /tmp/family-box
#include <array>
#include <cmath>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
using namespace std;
double dn(double a){return nextafter(a,-INFINITY);}
double up(double a){return nextafter(a,INFINITY);}
struct I {double l,h;I(double a=0):l(a),h(a){} I(double a,double b):l(a),h(b){} bool has0()const{return l<=0&&h>=0;} };
I operator+(I a,I b){return {dn(a.l+b.l),up(a.h+b.h)};}
I operator-(I a){return {-a.h,-a.l};}
I operator-(I a,I b){return a+(-b);}
I operator*(I a,I b){
 double x=a.l*b.l,y=a.l*b.h,z=a.h*b.l,w=a.h*b.h;
 return {dn(min({x,y,z,w})),up(max({x,y,z,w}))};
}
I operator/(I a,I b){
 if(b.has0()){puts("division through zero");abort();}
 return a*I(dn(1/b.h),up(1/b.l));
}
I sq(I a){I c=a*a;if(a.has0())c.l=0;return c;}
I rt(I a){if(a.l<0){puts("negative sqrt");abort();}return {dn(sqrt(a.l)),up(sqrt(a.h))};}
I trigon(I x,int odd){
 I s=1;
 for(int k=12;k>=1;k--)s=1-sq(x)*s/((2*k+odd)*(2*k-1+odd));
 return (odd?x*s:s)+I(-1e-20,1e-20);
}
struct Z{I r,i;Z(I x=0,I y=0):r(x),i(y){} Z bar()const{return {r,-i};}};
Z operator*(Z a,Z b){return {a.r*b.r-a.i*b.i,a.r*b.i+a.i*b.r};}
Z operator+(Z a,Z b){return {a.r+b.r,a.i+b.i};}
Z operator-(Z a,Z b){return {a.r-b.r,a.i-b.i};}
Z operator*(I a,Z b){return {a*b.r,a*b.i};}
I mag(Z z){return sq(z.r)+sq(z.i);}
using Box=array<I,7>;
constexpr int ix[]={0,1,2};
using Mat=array<array<Z,3>,3>;
I bounds(const Box&p,int k){
 I m=p[0],d=p[1],s=p[2],d2=sq(d),s2=sq(s),e2=sq(d/s);
 I a=trigon(p[3],1),b=trigon(p[3],0),c=trigon(p[4],1),f=trigon(p[4],0),r=trigon(p[5],1),h=trigon(p[5],0);
 Z t(trigon(p[6],0),trigon(p[6],1));
 Mat V;
 V[0]={Z(b*h),Z(a*h),r*t.bar()};
 V[1]={Z(-a*f)-b*c*r*t,Z(b*f)-a*c*r*t,Z(c*h)};
 V[2]={Z(a*c)-b*f*r*t,Z(-b*c)-a*f*r*t,Z(f*h)};
 auto N=[&](int i,int j){return (1-d2)*(V[i][2]*V[j][2].bar())+(s2-d2)*(V[i][1]*V[j][1].bar());};
 auto W=[&](int i,int j){return (1-d2)*(V[i][0]*V[j][0].bar())+(e2-d2)*(V[i][1]*V[j][1].bar());};
 I J=a*b*c*f*r*sq(h)*t.i*(1-d2)*(1-s2)*(1-e2);
 int i=(k+1)%3,j=(k+2)%3;if(i>j)swap(i,j);
 I rank=d2+N(i,i).r-m*(d2+N(j,j).r);
 if(rank.has0()||J.has0()){puts("unresolved rank");abort();}
 if(k==0){
   I A=a*b*h*(s2-d2),B=r*h*(1-d2*sq(b)-s2*sq(a));
   I C=a*b*h*(1-e2),D=r*h*(sq(b)+e2*sq(a)-d2);
   I Q=B*C-A*D,z=A*D/Q,L=(A*C-B*D)/Q;
   I o=m/(1-m),e=sq(c)-sq(f);
   I real=(L+t.r*(sq(c)+o+e*z)/(c*f))/t.i;
   I hyp=sq(real)+(sq(sq(c)+o)+2*z*(sq(c)+e*o)+sq(z))/sq(c*f);
   if(hyp.l<=0)return {0,1e10};
   I eff=1/rt(hyp);
   if(eff.l<=4./3)return {0,1e10};
   return rt(6*eff-8);
 }

 Z K=N(i,k)*W(k,j)-m*(N(k,j)*W(i,k));
 I w=mag(K)/sq(J)+4*m;
 if(w.l<=0)return {0,1e10};
 I B=(1-m)/rt(w);
 if(B.l<=4./3)return {0,1e10};
 return rt(6*B-8);
}
I interval(int a,int b,int scale){return I(a-b,a+b)/scale;}
Box initial(int k,int sign){
 I t[]={interval(276,7,100),interval(1390,30,1),interval(502000,8100,1)};
 int i=(k+1)%3,j=(k+2)%3;if(i>j)swap(i,j);
 return {sign*t[i]/t[j],interval(52,1,10)/interval(6000,70,1),interval(103,2,1)/interval(6000,70,1),interval(22702,82,100000),interval(3823,38,100000),interval(337,7,100000),interval(1139,23,1000)};
}
long nodes=0;
I refine(Box p,int k,int depth){
 ++nodes;
 I b=bounds(p,k);
 if(k!=0||p[0].l>0||(b.l>=9.51&&b.h<=15.)||depth>32)return b;
 double best=-INFINITY;int index=0;
 for(int i=0;i<7;i++){
  Box p1=p;double mid=(p[i].l+p[i].h)/2;
  p1[i]=I(mid);I r=bounds(p1,k);
  double gain=r.l-r.h;
  if(gain>best){best=gain;index=i;}
 }
 double mid=(p[index].l+p[index].h)/2;Box a=p; a[index].h=mid;p[index].l=mid;
 I x=refine(a,k,depth+1),y=refine(p,k,depth+1);
 return {min(x.l,y.l),max(x.h,y.h)};
}
long visits=0;
bool exclude(I x,I dd,int depth=0){
 visits++;
 I q=interval(21128,20,10000)/interval(7889,8,1),y=interval(44515,42,100)/interval(7889,8,1);
 I e=sq(q),h=sq(y),t=1+e+h,r=e+h+e*h;
 I u=2*(1+x)-rt(3*(1+4*x+sq(x))),p=(u-x)/(1-x);
 I a=sq(sq(x)),b=sq(sq(u)),al=(3+sq(dd-1))/6,be=(3+sq(dd+1))/6;
 I S=1+a+b+(p+(1-p)*a)*al+b*be,L=a+b+a*b+a*al+b*(1-p+p*a)*be;
 if(!(S*S*S*e*h-t*t*t*a*b).has0()||!(L*sq(t)-r*sq(S)).has0())return true;
 if(depth>100){
  printf("unresolved %.12f %.12f %.12f %.12f\n",x.l,x.h,dd.l,dd.h);return false;
 }
 if(100*(x.h-x.l)>(dd.h-dd.l)){
  double m=(x.l+x.h)/2;
  return exclude({x.l,m},dd,depth+1)&&exclude({m,x.h},dd,depth+1);
 }
 double m=(dd.l+dd.h)/2;
 return exclude(x,{dd.l,m},depth+1)&&exclude(x,{m,dd.h},depth+1);
}
int main(){
 bool pass=true;
 for(int k:ix)for(int sign:{-1,1}){
    nodes=0;
    Box p=initial(k,sign);I v=refine(p,k,0);
    printf("%i %+i %.9f %.9f nodes %ld\n",k,sign,v.l,v.h,nodes);
    pass &= (v.l>=3.401&&v.h<=6.799)||(v.l>=9.501&&v.h<=25.299);
 }
 for(int sign:{-1,1})for(I r:{I(34,68)/10,I(95,253)/10}){
    visits=0;bool ok=exclude(I(0,122)/1000,sign*r);
    printf("lepton box sign %+i %.5f,%.5f status %d nodes %ld\n",sign,r.l,r.h,int(ok),visits);
    pass &= ok;
 }
 return pass?0:1;
}
