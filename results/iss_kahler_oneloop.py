"""ISS rank-one link sector for four flavours. See iss_cw_koide.md.

W = h (q Phi qtilde - sum mu_i^2 Phi_ii) + determinant / cutoff.
Keep the renormalizable one-loop part only. Use h mu_i^2 = m_i Lambda.
"""
from mpmath import mp


def kernel(r):
    if r==0:
        return mp.zero
    if r==1:
        return mp.log(4)-1
    if not 0<r<1:
        raise ValueError("the condensed flavour must be the heaviest")
    return (r+1/r)*mp.atanh(r)+mp.log1p(-r*r)-1


def eig_trace(mat):
    # F(x)=x^2 log(x), ignoring field-independent subtraction terms.
    values=mp.eigsy(mat,eigvals_only=True)
    assert min(values)>-mp.mpf('1e-40')
    return sum(x*x*mp.log(x) for x in values if x>mp.mpf('1e-40'))


def potential(ratios, i, j, x, s=0):
    """64 pi^2 V1/(h mu_0)^4, X_ij/mu_0=x, q0/mu0=exp(s).

    Real inputs. The conserved R and vector flavour charges fix the
    quadratic dependence on each complex entry to |x|^2.
    """
    n=len(ratios)
    w=mp.zeros(4*n)
    b=mp.zeros(4*n)
    for k,r in enumerate(ratios):
        w[k,2*n+k]=w[2*n+k,k]=mp.exp(-s)
        w[n+k,3*n+k]=w[3*n+k,n+k]=mp.exp(s)
        b[k,n+k]=b[n+k,k]=-r
    w[i,n+j]=w[n+j,i]=x
    a=w.T*w
    return eig_trace(a+b)+eig_trace(a-b)-2*eig_trace(a)


def coefficients(func):
    e=mp.mpf("1e-7")
    origin=func(0)
    l,r=func(e)-origin,func(2*e)-origin
    return (16*l-r)/(12*e**2), (r-4*l)/(12*e**4)


def run():
    h=mp.sqrt(3)
    scale=mp.mpf(300)
    light=[mp.mpf(x) for x in ('2.16','4.67','93.4')]
    largest=mp.mpf('1270')
    mu=mp.sqrt(largest*scale/h)
    r=[m/largest for m in light]
    k=list(map(kernel,r))
    for a,z in zip(r,k):
        assert mp.almosteq(z,mp.quad(lambda u:a*a*(1-u)**2/(1-a*a*u*u),[0,1]))
    pref=h**4*mu**2/(16*mp.pi**2)
    print("mu0 MeV and mu0 / Lambda",float(mu),float(mu/scale))
    print("abs(F_i), MeV^2", [float(x*scale) for x in light])
    print("kernel",[mp.nstr(x,10) for x in k])
    matrix=mp.matrix(3)
    for i in range(3):
        for j in range(3):
            matrix[i,j]=mp.sqrt(pref*(k[i]+k[j]))
            val,_=coefficients(lambda x:potential(r,i,j,x))
            assert abs(val-4*(k[i]+k[j]))<mp.mpf("1e-21")
    print("scalar masses in MeV, formal inputs")
    print(mp.nstr(matrix,10))
    masses=[matrix[i,i] for i in range(3)]
    q=lambda a:sum(a)/sum(map(mp.sqrt,a))**2
    print("quark and diagonal loop Q",float(q(light)),float(q(masses)))
    val,_=coefficients(lambda t:potential(r,0,0,0,s=t))
    assert abs(val-16*sum(k))<mp.mpf("1e-21")
    print("real baryon partner mass",float(mp.sqrt(2*pref*sum(k))))
    c2,c4=coefficients(lambda t:potential([mp.one],0,0,t))
    assert abs(c2-8*kernel(1))<mp.mpf("1e-20")
    assert abs(c4-(mp.mpf(14)/3-8*mp.log(2)))<mp.mpf("1e-11")
    print("equal-mass c2,c4",float(c2), float(c4))
    print("curvature-equivalent quartic per h^2",float(c2/(256*mp.pi**2)))
    # At equal sources the zero eigenvalue persists along the slice.
    def trace_at(x):
        def tr(center, det):
            w = mp.sqrt(center**2-4*det)
            return sum(z*z*mp.log(z) for z in [(center+w)/2,(center-w)/2] if z>0)
        return 2*(tr(3+x*x,2)+tr(1+x*x,0)-2*tr(2+x*x,1))
    a=mp.sqrt(3)
    slope=mp.diff(trace_at,a)
    quartic=-slope/(4*a**3)
    print("pure quartic, stationary curvature",float(quartic),float(mp.diff(trace_at,a,2)+12*quartic*a**2))
    assert abs(trace_at(a)-potential([mp.one],0,0,a))<mp.mpf("1e-40")
    assert q(masses)>q(light)
    print("Weyl and scalar traces verified for nine directions and real baryon mode")


if __name__=="__main__":
    with mp.workdps(55):
        run()
