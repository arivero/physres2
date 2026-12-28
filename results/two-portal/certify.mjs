// Outward-rounded interval certificate for the k=4 two-portal comparison.
// Run with node certify.mjs. All endpoints are multiples of 10^(-32).
const scale = 10n ** 32n;
function down(a, b) {
  if (b <= 0n) throw Error("nonpositive divisor");
  return a / b - (a % b < 0n ? 1n : 0n);
}
const up = (a,b) => -down(-a,b);
const min = (a,b) => a < b ? a : b, max = (a,b) => a > b ? a : b;
function decimal(s) {
  const [whole, fraction = ""] = String(s).split(".");
  if (!/^[0-9]+$/.test(whole) || fraction.length > 32) throw Error("bad decimal");
  return BigInt(whole) * scale + BigInt(fraction.padEnd(32,"0"));
}
function print(n) {
  if (n < 0n) return "-" + print(-n);
  return String(n / scale) + "." + String(n % scale).padStart(32,"0");
}
function integerRoot(n, r) {
  if (n < 0n) throw Error("negative radicand");
  if (n <= 1n) return n;
  let x = 1n << ((BigInt(n.toString(2).length) + r - 1n) / r);
  for (;;) {
    const next = ((r - 1n) * x + n / x ** (r - 1n)) / r;
    if (next >= x) {
      if (!(x ** r <= n && n < (x + 1n) ** r)) throw Error("root not enclosed");
      return x;
    }
    x = next;
  }
}
class Interval {
  constructor(lo, hi = lo) {
    if (lo > hi) throw Error("unordered interval");
    this.lo = lo; this.hi = hi;
  }
  add(v) { return new Interval(this.lo + v.lo, this.hi + v.hi); }
  sub(v) { return new Interval(this.lo - v.hi, this.hi - v.lo); }
  mul(v) {
    const a=this.lo*v.lo, b=this.lo*v.hi, c=this.hi*v.lo, d=this.hi*v.hi;
    return new Interval(down(min(min(a,b),min(c,d)),scale),
                         up(max(max(a,b),max(c,d)),scale));
  }
  inv() { return new Interval(down(scale*scale,this.hi),up(scale*scale,this.lo)); }
  root(r) {
    const power=scale ** (r-1n);
    return new Interval(integerRoot(this.lo*power,r),integerRoot(this.hi*power,r)+1n);
  }
  mid() { return (this.lo + this.hi) / 2n; }
  halves() { return [new Interval(this.lo,this.mid()), new Interval(this.mid(),this.hi)]; }
  sign() { return this.lo>0n ? 1 : this.hi<0n ? -1 : 0; }
  toString() { return "[" + print(this.lo) + "," + print(this.hi) + "]"; }
}
const zero = new Interval(0n), one = new Interval(scale);
const range=(l,h=l)=>new Interval(decimal(l),decimal(h));
// First jets. Only x is differentiated. All denominators below are positive.
class Jet {
  constructor(v,d=zero) {this.v=v; this.d=d;}
  add(b){return new Jet(this.v.add(b.v),this.d.add(b.d));}
  sub(b){return new Jet(this.v.sub(b.v),this.d.sub(b.d));}
  mul(b){return new Jet(this.v.mul(b.v),this.d.mul(b.v).add(this.v.mul(b.d)));}
  div(b){
    const t=b.v.inv(), y=this.v.mul(t);
    return new Jet(y,this.d.sub(y.mul(b.d)).mul(t));
  }
  sq(){return this.mul(this);}
  root(r){
    const y=this.v.root(r);
    const k=new Interval(r*scale).mul(r===2n ? y : y.mul(y));
    return new Jet(y,this.d.mul(k.inv()));
  }
}
const constant=n=>new Jet(new Interval(BigInt(n)*scale));
const O=constant(1), two=constant(2), three=constant(3), four=constant(4);
const nine=constant(9), twelve=constant(12), sixteen=constant(16);
function evaluate(interval, q, m) {
  const x=new Jet(interval,one), e=new Jet(q.mul(q)), h=new Jet(m.mul(m));
  const u=two.mul(O.add(x)).sub(three.mul(O.add(four.mul(x)).add(x.sq())).root(2n));
  const a=x.sq().sq(), b=u.sq().sq(), p=u.sub(x).div(O.sub(x));
  const P=p.add(O.sub(p).mul(a)), Q=O.sub(p).add(p.mul(a));
  const S0=O.add(a).add(b), L0=a.add(b).add(a.mul(b));
  const U=a.mul(b).div(e.mul(h)).root(3n);
  const s=O.add(e).add(h).mul(U).sub(S0);
  const l=e.add(h).add(e.mul(h)).mul(U.sq()).sub(L0);
  const D=b.mul(p).mul(O.sub(p)).mul(O.sub(a).sq());
  const A=b.mul(Q.mul(s).sub(l)), B=P.mul(l).sub(a.mul(s));
  const E=twelve.mul(D).mul(A.add(B)).sub(sixteen.mul(D.sq())).sub(nine.mul(B.sub(A).sq()));
  const Sbar=S0.add(two.mul(P.add(b))), Lbar=L0.add(two.mul(a.add(b.mul(Q))));
  const j=Sbar.div(U).sub(Lbar.div(U.sq())).sub(O).add(e.mul(h)).div(O.sub(e).mul(O.sub(h)));
  return {E, j, D, A, B};
}
// Signs in gaps, derivative signs inside the four transition windows.
const edges=["0.01630","0.01864","0.01879","0.04305","0.04386",
             "0.11200","0.11232","0.11317","0.11352","0.12133"].map(decimal);
const signs=[-1,+1,+1,-1,-1,+1,+1,-1,-1];
let proofs=0, deepest=0;
function cover(x,q,m,mode,sign,depth=0){
  if ((x.hi-x.lo)*100n > scale) {
    for(const piece of x.halves()) cover(piece,q,m,mode,sign,depth+1);
    return;
  }
  const jet=evaluate(x,q,m).E;
  if ((mode==="d"?jet.d:jet.v).sign()===sign) {
    ++proofs; deepest=Math.max(deepest,depth); return;
  }
  if (depth>=55) throw Error([mode,String(x),String(q),String(m),String(jet.v),String(jet.d)].join(" "));
  // Prefer splitting x; compensate for the sensitivity to the two small endpoint ratios.
  const widths=[x.hi-x.lo,80n*(q.hi-q.lo),m.hi-m.lo];
  let which=widths[1]>widths[0]?1:0;
  if (widths[2]>widths[which]) which=2;
  const args=[x,q,m];
  for (const piece of args[which].halves()){
    args[which]=piece; cover(...args,mode,sign,depth+1);
  }
}
const qBox=range("0.00026729","0.00026835"), mBox=range("0.05631","0.05654");
for(let k=0;k<signs.length;k++){
  const mode=k%2?"d":"v", previous=proofs;
  cover(new Interval(edges[k],edges[k+1]),qBox,mBox,mode,signs[k]);
  console.log(k+1,mode,signs[k],proofs-previous,"interval boxes");
}
console.log("certified",proofs,"maximum depth",deepest);
// Central ratios use the original decimals, not rounded floating-point ratios.
const q=range("2.1128").mul(range(7889).inv()), m=range("445.15").mul(range(7889).inv());
for(let i=1;i<signs.length;i+=2){
  let x=new Interval(edges[i],edges[i+1]);
  while(x.hi-x.lo>10n**17n) {
    const [left,right]=x.halves(), sg=evaluate(new Interval(x.mid()),q,m).E.v.sign();
    if (!sg) throw Error("unresolved bisection sign");
    x=sg===signs[i]?left:right;
  }
  const {A,B,D,j}=evaluate(x,q,m);
  const G=three.add(A.add(B).div(D)), delta=three.mul(B.sub(A)).div(two.mul(D));
  console.log("x",String(x),"delta",String(delta.v),"Gram",String(G.v),"j",String(j.v));
}
// Enclose each real solution of E=0 on the whole input box by exclusion.
// A sign for E discards a box. Otherwise bound Re(delta) and 3 G - 13 = |delta|^2.
const bounds = [
  [-1, "0.64", "0.74"], [1, "9.20", "9.40"],
  [1, "37", "39"], [-1, "38", "40"]
];
let visits=0;
function realRange(x,q,m,row,depth=0){
  ++visits;
  const {E,A,B,D}=evaluate(x,q,m);
  if(E.v.sign()) return;
  const sign=B.v.sub(A.v).sign();
  const sq=three.mul(A.add(B)).div(D).sub(four).v;
  const [expectedSign,low,high]=bounds[row];
  if(sign===expectedSign && sq.lo>range(low).mul(range(low)).hi
                         && sq.hi<range(high).mul(range(high)).lo) return;
  if(depth>50) throw Error(["outside bound",row,String(x),String(q),String(m),String(sq)].join(" "));
  const widths=[x.hi-x.lo,80n*(q.hi-q.lo),m.hi-m.lo];
  let which=widths[1]>widths[0]?1:0;
  if(widths[2]>widths[which]) which=2;
  const args=[x,q,m];
  for(const piece of args[which].halves()){
    args[which]=piece; realRange(...args,row,depth+1);
  }
}
for(let i=0;i<4;i++){
  const n=visits;
  realRange(new Interval(edges[2*i+1],edges[2*i+2]),qBox,mBox,i);
  console.log("boundary",i+1,"sign and magnitude bounds",...bounds[i],"boxes visited",visits-n);
}
