// Reconstruction AFTER the real-portal test. Uses the measured middle entry.
// Read six magnitudes from the negative representative of each signed quark row.
import { readFileSync } from "node:fs";
const input=readFileSync(process.argv[2] || "central.txt", "utf8").trim().split(/\r?\n/);
const q=2.1128/7889, m=445.15/7889, e=q*q, h=m*m;
const up=[2.76,1390,502000];
function evaluate(x) {
  const u=2*(1+x)-Math.sqrt(3*(1+4*x+x*x)), a=x**4, b=u**4, p=(u-x)/(1-x);
  const P=p+(1-p)*a, Q=1-p+p*a, S0=1+a+b, L0=a+b+a*b;
  const U=Math.cbrt(a*b/(e*h)), S=U*(1+e+h), L=U*U*(e+h+e*h);
  const s=S-S0, l=L-L0, W=p*(1-p)*(1-a)**2;
  const alpha=(Q*s-l)/W, beta=(P*l-a*s)/(b*W);
  const re=1.5*(beta-alpha), im2=3*(alpha+beta)-4-re**2;
  const G=3+alpha+beta;
  const j=((S0+2*(P+b))/U-(L0+2*(a+b*Q))/(U*U)-1+e*h)/((1-e)*(1-h));
  const coeff=b*W/(U**3*(h-e)*(1-e)*(1-h));
  return {x,u,U,G,re,im2,j,coeff};
}
console.log("axis sign modulus Gram x Re absIm absJ widthFraction absTriple");
let n=0;
for(const line of input) {
  if(!/^[012]\s+[+-]1\s+-/.test(line)) continue;
  const [k,sign,delta]=line.split(/\s+/).map(Number);
  const G=13/3+delta**2/3;
  // Covers the candidate magnitudes of this input file. Strict monotonicity on the
  // feasible part and the mass-box exclusion are proved in the companion note.
  let lo=0.018, hi=0.114;
  if(evaluate(lo).G>G || evaluate(hi).G<G) throw Error("outside central bracket");
  for(let i=0;i<60;i++) {
    const x=(lo+hi)/2;
    if(evaluate(x).G<G) lo=x;
    else hi=x;
  }
  const p=evaluate((lo+hi)/2), labels=up.filter((_,i)=>i!==k);
  const [a,b]=labels;
  const prefix=["uct"[k],sign,Math.abs(delta).toFixed(9),G.toFixed(7)];
  ++n;
  if(p.im2<0) {console.log(...prefix,"no lepton phase");continue;}
  if((sign*a+b)**2+4*sign*a*b*p.im2/9<0) {
    console.log(...prefix,"no diagonal up seed");continue;
  }
  const im=Math.sqrt(p.im2);
  console.log(...prefix,...[p.x,p.re,im,Math.abs(p.j),p.j*p.j/2,p.coeff*im].map(x=>x.toFixed(9)));
}
if(n!==6) throw Error("expected six quark branches");
