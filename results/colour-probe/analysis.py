"""Correlated block jackknife for the colour probe. Python 3 and NumPy.

Protocol labels A and 6 refer to two different octet-source operators.
No nonlinear ratio is taken on an individual configuration.
"""
import argparse
import csv
import gzip
from pathlib import Path
import numpy as np


def blocks(path, size, maximum=None):
    """Average linear readings in blocks within each chain."""
    with open(path, encoding="ascii") as f:
        labels = f.readline().strip().split(",")
        if len(labels)!=122 or labels[2:6]!=["S_0_0","A_0_0","6_0_0","P_0_0"]:
            raise ValueError(f"Unknown CSV format in {path}")
        data = np.loadtxt(f, delimiter=",", max_rows=maximum, ndmin=2)
    if not np.all(data[:, 0] == 1+np.arange(len(data))):
        raise ValueError("Missing or repeated sample")
    if len(data)%size or not np.isfinite(data).all():
        raise ValueError("An incomplete block or non-finite entry was found")
    c=data[:, 2:].reshape(-1,6,5,4)
    np.testing.assert_allclose(c[:, :, 0, 1],c[:, :, 0, 2],atol=1e-12)
    np.testing.assert_allclose(c[:, 0, :, 0],1,atol=1e-12)
    return data[:, 1:].reshape(-1,size,len(labels)-1).mean(axis=1)


def pack(raw,out,small,big,size):
    """Keep enough linear data to reblock and delete blocks of observations."""
    out.mkdir(exist_ok=True,parents=True)
    for name in ("cold","hot","weak","big"):
        data=blocks(raw/f"{name}.csv",size,big if name=="big" else small)
        assert len(data)*size==(big if name=="big" else small)
        with open(raw/f"{name}.csv",encoding="ascii") as src:
            columns=src.readline().strip().split(",")[1:]
        with open(out/f"{name}.csv.gz","wb") as stream:
            with gzip.GzipFile(filename="",mode="wb",fileobj=stream,mtime=0) as f:
                header=f"means of {size} consecutive samples\n"+",".join(columns)
                np.savetxt(f,data,fmt="%.16g",delimiter=",",header=header)


def reblock(d,n):
    if len(d)%n:
        raise ValueError("Reblock factor must divide block count separately on each chain")
    return d.reshape(-1,n,d.shape[1]).mean(axis=1)


def jack(d):
    """Full sample first, followed by leave-one-block-out means."""
    total=d.sum(axis=0)
    return np.vstack((total/len(d),(total-d)/(len(d)-1)))


def estimate(x):
    v=np.asarray(x)
    if not np.isfinite(v).all():
        return np.nan, np.nan
    return v[0],np.std(v[1:],ddof=0)*np.sqrt(len(v)-2)


def grid(d):
    y=jack(d)
    return y[:,0],y[:,1:].reshape(-1,6,5,4)


def energy(c,t,r):
    a,b=c[:,t,r,:],c[:,t+1,r,:]
    with np.errstate(divide="ignore",invalid="ignore"):
        return np.where((a>0)&(b>0),np.log(a/b),np.nan)


def readings(c,t,r):
    # All log and ratio operations happen after the correlated ensemble average.
    slopes=energy(c,t,r+1)-energy(c,t,r)
    base=slopes[:,0]
    den=slopes[:,1]-base
    num=slopes[:,2]-base
    ref=slopes[:,3]-base
    contrast=num-den/3
    with np.errstate(divide="ignore",invalid="ignore"):
        # A ratio with an unresolved denominator is not a useful inference.
        d0,ds=estimate(den)
        ratio=(num/den if abs(d0)>4*ds and np.all(den*d0>0)
               else np.full_like(num,np.nan))
    return np.array([base,den,num,contrast,ratio,ref])


def show(d):
    p,c=grid(d)
    val,se=estimate(p)
    print(f"  {len(d)} blocks. Plaquette {val:.8f} +/- {se:.8f}")
    print("  t r      S force          denominator       numerator        residual         ratio            product control")
    for t in (1,2,3,4):
        for r in (1,2,3):
            values=readings(c,t,r)
            fields=[]
            for array in values:
                a,b=estimate(array)
                fields.append(f"{a: .5f}({b:.5f})" if np.isfinite(a) else "      --         ")
            print(f"  {t} {r}  "+"  ".join(fields))


def summaries(data,factor,save=None):
    d={k:reblock(v,factor) for k,v in data.items()}
    d["combined"]=np.concatenate((d["cold"],d["hot"]))
    rows=[]
    for name in ["combined","big","weak","cold","hot"]:
        print(name)
        show(d[name])
        p,c=grid(d[name])
        for t in range(1,5):
            for r in range(1,4):
                z=readings(c,t,r)
                for key,quantity in zip(("singlet","den","num","residual","ratio","product"),z):
                    rows.append((name,t,r,key,*estimate(quantity)))
    if save:
        with open(save,"w",newline="",encoding="ascii") as f:
            w=csv.writer(f)
            w.writerow(("ensemble","t","r","quantity","value","standard_error"))
            w.writerows(rows)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data",type=Path,default=Path(__file__).with_name("data"))
    parser.add_argument("--reblock",type=int,default=5)
    parser.add_argument("--table",type=Path)
    parser.add_argument("--pack",type=Path)
    parser.add_argument("--samples",nargs=2,type=int)
    args=parser.parse_args()
    if args.pack:
        if not args.samples:
            parser.error("--pack requires --samples small big")
        pack(args.pack,args.data,*args.samples,10)
    data={name:np.loadtxt(args.data/f"{name}.csv.gz",delimiter=",",ndmin=2)
          for name in ("cold","hot","weak","big")}
    summaries(data,args.reblock,args.table)


if __name__=="__main__":
    main()
