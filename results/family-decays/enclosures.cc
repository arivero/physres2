#define main publishedMain
#include "../common-quark/bounds.cpp"
#undef main
using Vec=array<Z,3>;
Z dot(Vec x,Vec y){return x[0]*y[1]+x[1]*y[0]+x[2]*y[2];}
Z J(Vec x,Vec y){return x[0].bar()*y[0]-x[1].bar()*y[1];}
Vec cross(Vec x,Vec y){return {(x[1]*y[2]-x[2]*y[1]).bar(),(x[2]*y[0]-x[0]*y[2]).bar(),(x[0]*y[1]-x[1]*y[0]).bar()};}
I crt(I x){double a=cbrt(x.l),b=cbrt(x.h);while((I(a)*a*a).h>x.l)a=dn(a);while((I(b)*b*b).l<x.h)b=up(b);return I(a,b);}
I wmuRange;I envelope;long tried=0,passed=0;
bool band(I x,I q,I m,I range,I assertR,int dep=0){
 tried++;
 I u=2*(1+x)-rt(3*(1+4*x+sq(x))),p=(u-x)/(1-x);
 I a=sq(sq(x)),b=sq(sq(u)),P=p+(1-p)*a,Q=1-p+p*a,e=sq(q),h=sq(m),U=crt(a*b/(e*h));
 I s=(1+e+h)*U-1-a-b,l=(e+h+e*h)*sq(U)-a-b-a*b;
 I prod=p*(1-p)*sq(1-a),alpha=(Q*s-l)/prod,beta=(P*l-a*s)/(b*prod);
 I dm=3*(alpha+beta)-4;
 if(dm.h<range.l||dm.l>range.h)return true;
 dm={max(dm.l,range.l),min(dm.h,range.h)};
 I re=1.5*(beta-alpha),ims=dm-sq(re);
 if(ims.h<0)return true;
 if(ims.l>0 && x.h-x.l<.00012){
  Z d(re,rt(ims));I c=rt(3),t=rt(2),np=rt(p),nq=rt(1-p);
  Vec z{Z(0,-nq/t),Z(1/t),Z(0,np/t)},v{Z(np),Z(0),Z(nq)};
  I D[3]={a,b,1},B[3]={1,a/b,a};Mat T{},E{};
  for(int k:ix){
   Vec r={c*z[k].bar(),(1/c)*(d.bar()*z[k].bar()+z[k]),v[k]};
   Vec l={(1/c)*(z[k].bar()-d*z[k]),c*z[k],v[k]};
   for(int i:ix)for(int j:ix){
     T[i][j]=T[i][j]+D[k]*(r[i]*r[j].bar());
     E[i][j]=E[i][j]+B[k]*(l[i]*l[j].bar());
   }
  }
  for(int i:ix)for(int j:ix){
    Z g=(1/U)*T[i][j],f=(e*U/a)*E[i][j];
    T[i][j]=(1/((1-e)*(1-h)))*(g+h*f-Z((i==j)?e+h:I(0)));
    E[i][j]=(1/((1-e)*(1-e/h)))*((e/h)*g+f-Z((i==j)?e*(1+h)/h:I(0)));
  }
  Vec vt,ve;int t0=0,e0=0;
  for(int i:ix){
   if(T[i][i].r.l>T[t0][t0].r.l)t0=i;
   if(E[i][i].r.l>E[e0][e0].r.l)e0=i;
  }
  for(int i:ix){vt[i]=T[i][t0];ve[i]=E[i][e0];}
  Vec vm=cross(vt,ve);
  auto ts=[&](Vec vl){return mag(dot(ve,ve).bar()*dot(vt,vl)-J(ve,vt)*J(ve,vl));};
  I de=ts(ve)*T[t0][t0].r;
  if(de.l>0){
    I rr=ts(vm)/de;
    I mu=2*mag(dot(ve,ve).bar()*dot(vm,ve)-J(ve,vm)*J(ve,ve))/(sq(sq(E[e0][e0].r))*T[t0][t0].r);
    if(rr.l>assertR.l&&rr.h<assertR.h&&mu.l>(range.l>30?.335:.009)&&mu.h<(range.l>30?.65:.305)){
      wmuRange=I(min(wmuRange.l,mu.l),max(wmuRange.h,mu.h));
      passed++; envelope=I(min(rr.l,envelope.l),max(rr.h,envelope.h));return true;
    }
  }
 }
 if(dep>48){printf("FAIL x %.12g %.12g q %.12g m %.12g\n",x.l,x.h,q.l,m.l);return false;}
 auto halves=[](I y){double u=(y.l+y.h)/2;return array<I,2>{I(y.l,u),I(u,y.h)};};
 double wx=(x.h-x.l)/.013,wq=(q.h-q.l)/.0005,wm=(m.h-m.l)/.1;
 if(wx>max(wq,wm)){for(I a:halves(x))if(!band(a,q,m,range,assertR,dep+1))return false;}
 else if(wq>wm){for(I a:halves(q))if(!band(x,a,m,range,assertR,dep+1))return false;}
 else {for(I a:halves(m))if(!band(x,q,a,range,assertR,dep+1))return false;}
 return true;
}
int main(){
 for(int i:{0,1}){
  I r=i?I(6170,6730)/1000:I(3466,4831)/1000;
  I R=i?I(.28,.61):I(.65,5.);
  wmuRange=envelope=I(1e8,-1e8);tried=passed=0;
  if(!band(I(1630,4386)/100000,I(26729,26835)/100000000,I(5631,5654)/100000,sq(r),R))return 1;
  printf("r=[%.9g,%.9g] R=[%.10g,%.10g] nodes %ld leaves %ld\n",r.l,r.h,envelope.l,envelope.h,tried,passed);
  printf("mu=[%.10g,%.10g]\n",wmuRange.l,wmuRange.h);
 }
}
