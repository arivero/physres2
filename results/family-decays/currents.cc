#include <bits/stdc++.h>
using namespace std;
using R=long double;using C=complex<R>;using V=array<C,3>;using M=array<V,3>;
const C I(0,1);
V cross(V a,V b){return {a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};}
C dot(V a,V b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
C prod(V a,V b){return conj(a[0])*b[0]+conj(a[1])*b[1]+conj(a[2])*b[2];}
V eig(M H,R l){
 V v{};R a=0;
 for(int k=0;k<3;k++)H[k][k]-=l;
 for(int k=0;k<3;k++){V x=cross(H[k],H[(k+1)%3]);R b=real(prod(x,x));if(b>a){v=x;a=b;}}
 for(C &c:v)c/=sqrtl(a);
 return v;
}
struct Fits{ R x,u,p,U,dR,dI,msq; };
Fits fit(R x,R q,R m) {
 R u=2*(1+x)-sqrtl(3*(1+4*x+x*x)),p=(u-x)/(1-x);
 R a=x*x*x*x,b=u*u*u*u,P=p+(1-p)*a,Q=1-p+p*a;
 R e=q*q,h=m*m,U=cbrtl(a*b/(e*h)),s=U*(1+e+h)-1-a-b,l=U*U*(e+h+e*h)-a-b-a*b;
 R A=(Q*s-l)/(P*Q-a),B=(P*l-a*s)/(b*(P*Q-a));
 R r=1.5L*(B-A),msq=3*(A+B)-4;
 return {x,u,p,U,r,sqrtl(msq-r*r),msq};
}
vector<R> calc(R amp,R q,R m,int sign=1,bool print=false) {
 R lo=.018L,hi=.044L;
 for(int i=0;i<80;i++){R x=(lo+hi)/2;if(fit(x,q,m).msq<amp*amp)lo=x;else hi=x;}
 auto [x,u,p,U,dR,dI,m2]=fit((lo+hi)/2,q,m);
 V v{sqrtl(p),0,sqrtl(1-p)},z{-I*v[2]/sqrtl(2),1/sqrtl(2),I*v[0]/sqrtl(2)};
 C d{dR,sign*dI};
 M h{},H{},J{},S{},vec{};
 R wk[3]={x*x*x*x,u*u*u*u,1};
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)
 h[i][j]=v[i]*v[j]+sqrtl(3)*z[i]*conj(z[j])+(conj(z[i])*z[j]+d*z[i]*z[j])/sqrtl(3);
 for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int a=0;a<3;a++)H[i][j]+=wk[a]*conj(h[a][i])*h[a][j];
 R lm[3]={U*q*q,U*m*m,U};
 for(int k=0;k<3;k++)vec[k]=eig(H,lm[k]);
 C vecJ[3][3][3];
 for(int i=0;i<3;i++)for(int j=0;j<3;j++){
  S[i][j]=dot(vec[i],vec[j]);
  J[i][j]=I*prod(vec[i],cross(v,vec[j]));
  for(int a=0;a<3;a++){V e{};e[a]=1;vecJ[a][i][j]=I*prod(vec[i],cross(e,vec[j]));}
 }
 if(print){cout<<"amp "<<amp<<" Gram "<<(13+amp*amp)/3<<" x "<<x<<" Re "<<dR<<" Im "<<sign*dI<<" Jdiag "<<real(J[0][0])<<" "<<real(J[1][1])<<" "<<real(J[2][2])<<" triple "<<imag(J[0][1]*J[1][2]*J[2][0])<<endl;}
 auto T=[&](int i,int j,int k,int l){C b=-conj(S[i][k])*S[j][l]+J[i][j]*J[k][l],c=J[i][j]*J[k][l];for(int a=0;a<3;a++)c+=vecJ[a][i][j]*vecJ[a][k][l];if(abs(b-c)>1e-10L)cerr<<"badT "<<b<<" "<<c<<endl;return b;};
 vector<R> F{};
 for(int j=1;j<=2;j++)for(int i=0;i<j;i++)for(int k=i;k<j;k++)for(int l=0;l<j;l++){
 C t=T(i,j,k,l)+T(k,j,i,l);
 R r=norm(t)/(1+(i==k));F.push_back(r);
 if(print)cout<<j<<" -> "<<i<<k<<l<<": "<<r<<" R/Rmu "<<r/F[0]<<" Tsum "<<t<<endl;
 }
 return F;
}
R amp(int k,int eps){
 R a[3]={2.76L,1390,502000},b[3]={5.2L,103,6000};
 R s=sinl(.22702L),c=cosl(.22702L),u=sinl(.03823L),v=cosl(.03823L),x=sinl(.00337L),y=cosl(.00337L);
 C w=exp(I*1.139L);
 M Vckm{{{c*y,s*y,x*conj(w)},{-s*v-c*u*x*w,c*v-s*u*x*w,u*y},{s*u-c*v*x*w,-c*u-s*v*x*w,v*y}}};
 M N{};
 for(int l=0;l<3;l++)for(int i=0;i<3;i++)for(int j=0;j<3;j++)N[i][j]+=Vckm[i][l]*conj(Vckm[j][l])*b[l]*b[l];
 int i=(k==0),j=2-(k==2);
 R m=eps*a[i]/a[j],l=real(N[i][i]),r=real(N[j][j]);
 C z=N[i][j],t=N[i][k]*conj(N[j][k]),Z=(norm(N[i][k])-m*norm(N[j][k]))*z-(l-m*r)*t;
 R h=real(I*conj(Z)/abs(Z)*z);
 R B=abs((m-1)*h)/sqrtl((m*r-l)*(m*r-l)+4*m*h*h);
 return sqrtl(6*B-8);
}
int main(){
 cout<<setprecision(11);
 R q=2.1128L/7889,m=445.15L/7889;
 for(int k=0;k<3;k++)for(int e:{-1,1}){
 R a=amp(k,e);cout<<"axis "<<k<<" sign "<<e<<" "<<a<<endl;
 if(a<9){auto F=calc(a,q,m,1,true),G=calc(a,q,m,-1,false);for(int i=0;i<7;i++)if(abs(F[i]-G[i])>1e-11)cerr<<"bad signs"<<endl;}
 }
}
