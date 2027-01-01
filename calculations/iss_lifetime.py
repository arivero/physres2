"""ISS, Nc=3 and Nf=4. Leading equal-mass, canonical, permutation-symmetric path.
The comparison with the March mass scales is outside the asymptotic hierarchy.
"""
from math import pi, sqrt
from pathlib import Path
import argparse
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def shoot(center, tol=1e-10):
    def slope(x):
        return -24*x*x*(1-x**3)

    def ode(r, state):
        x, v, kinetic, potential = state
        return (v, slope(x)-3*v/r, r**3*v**2/2,
                r**3*(4*(1-x**3)**2-3))

    def boundary(r, state):
        return state[0]

    boundary.terminal = True
    boundary.direction = -1
    r0 = 1e-6
    init = (center+slope(center)*r0**2/8, slope(center)*r0/4, 0, 0)
    sol = solve_ivp(ode, (r0, 30), init, events=boundary, method="DOP853",
                    atol=tol*1e-3, rtol=tol)
    if not sol.t_events[0].size:
        raise ArithmeticError("the trajectory did not reach the matching layer")
    r, state = sol.t_events[0][0], sol.y_events[0][0]
    return -state[1], r, state[2], state[3]


def solution(tol):
    center = brentq(lambda z: shoot(z,tol)[0]-sqrt(2), .5, 1-1.e-7,
                    xtol=2e-14)
    speed, radius, kin, pot = shoot(center,tol)
    assert abs(speed-sqrt(2)) < 1e-7
    assert abs(kin+2*pot) < 1e-7*kin
    return center, radius, kin, pot, 128*pi**2*(kin+pot)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    args = parser.parse_args()
    result=solution(1e-11)
    assert abs(result[-1]/solution(1e-9)[-1]-1)<1e-7
    print("centre, radius, kinetic, potential, path coefficient", result)
    print("bare power for m=93 and for mu=93:",(300/93)**(2/3),(300/93)**(4/3))
    if args.check:
        return
    path = Path(__file__).resolve().parents[1] / "tmp" / "reports" / "iss_lifetime.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("# ISS symmetric path, dimensionless shooting results\n\n"
                    + "\n".join(f"- {k} = {v:.10g}" for k,v in zip(
                        ["Centre","Radius","Kinetic","Potential","Coefficient"],result))
                    + "\n\nUse the small-mass limit and assumptions of results/iss_lifetime.md.\n",
                    encoding="utf-8")
    print(path)


if __name__ == "__main__":
    main()
