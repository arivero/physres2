"""Cross-checks for the finite-time double differences. Uses the published block means."""
from argparse import ArgumentParser
from pathlib import Path
import numpy as np
from analysis import grid, readings, estimate, reblock


def show(x):
    value, error=estimate(x)
    return f"{value:+.6f} +/- {error:.6f}"


def split(c,t,r):
    # For A and C the extra normalization is <G><S>.
    # Logarithms here are diagnostics for the well-resolved early windows only.
    s,a,h,p=c[:,t,r,:].T
    g=c[:,t,0,1]
    aa=a/(s*g)
    cc=h/(s*g)
    pp=p/(s*g)
    assert min(aa.min(),cc.min(),pp.min())>0
    pieces=np.array([np.log((aa+2)/3)-np.log(aa)/3,
                     np.log((aa+2*pp)/(aa+2)),
                     np.log(3*cc/(aa+2*pp))])
    np.testing.assert_allclose(pieces.sum(axis=0),np.log(cc)-np.log(aa)/3,atol=2e-14)
    return pieces


def report(d):
    plaq,c=grid(d)
    print("plaquette",show(plaq))
    for t in (1,2):
        r=1
        components=split(c,t,r+1)-split(c,t+1,r+1)-split(c,t,r)+split(c,t+1,r)
        res=readings(c,t,r)[3]
        np.testing.assert_allclose(components.sum(axis=0),res,atol=2e-14)
        print(f"  t={t} residual {show(res)}")
        for key,x in zip(("nonlinear","covariance","anticommutator"),components):
            print(f"      {key:<16} {show(x)}")
    print("  R(1,1) minus R(1,2), correlated:",show(readings(c,1,1)[4]-readings(c,2,1)[4]))
    errs=[]
    for t in range(1,6):
        vals=c[:,t,1:3,2]
        errs.append(max(estimate(z)[1]/abs(estimate(z)[0]) for z in vals.T))
    print("  larger relative sextet error at r=1,2 for each t:",
          [round(float(z),5) for z in errs])


def check_blocks(d):
    for size in (1,2,5,10,20):
        if len(d)%size:
            continue
        p,c=grid(reblock(d,size))
        e1=estimate(readings(c,1,1)[4])[1]
        e2=estimate(readings(c,2,1)[4])[1]
        print(f"  block length {10*size:3d}  SE(plaquette) {estimate(p)[1]:.7f}"
              f"  ratio SE {e1:.7f} {e2:.7f}")


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--data",type=Path,default=Path(__file__).with_name("data"))
    args=parser.parse_args()
    chains={name:np.loadtxt(args.data/f"{name}.csv.gz",delimiter=",",ndmin=2)
            for name in ("cold","hot","weak","big")}
    chains["combined"]=np.concatenate((chains["cold"],chains["hot"]))
    for label,chain in chains.items():
        print(label)
        assert len(chain)%5==0
        report(reblock(chain,5))
        check_blocks(chain)
        if label=="combined":
            continue
        for i,half in enumerate(np.array_split(chain,2)):
            p,c=grid(reblock(half,5))
            print("  half",i+1,show(p),show(readings(c,1,1)[4]),show(readings(c,2,1)[4]))


if __name__=="__main__":
    main()
