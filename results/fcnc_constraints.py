"""Reproduce the two tables in fcnc_constraints.md from any directory.

Units are stated at the input boundary. The first table keeps the coefficients
of the March comparison, the second has the separate operator limits cited
below. No matching of a 92 MeV light pole to a short-distance fit is assumed.
"""
import argparse
from math import isclose, pi, sqrt
from pathlib import Path

# Original inputs, in GeV^-2, for continuity with the March scan.
MARCH = {"K": 9.0e-13, "D": 4.3e-13, "B_d": 2.3e-11, "B_s": 1.0e-9}
# UTfit 0707.0636 Table IV, in GeV^-2 at the new-physics matching scale.
# For K use the positive real endpoint. For D and B use absolute values.
# Order within a row: Q1 (VLL), Q2 (SLL), Q4 (LR).
UTFIT_2008 = {
    "K":   (9.6e-13, 1.9e-14, 3.6e-15),
    "D":   (7.2e-13, 1.6e-13, 4.8e-14),
    "B_d": (2.3e-11, 7.2e-13, 2.1e-13),
    "B_s": (1.1e-9,  5.6e-11, 1.6e-11),
}
MEV_PER_GEV = 1000
MEV_PER_TEV = 1_000_000
REFERENCE_MEV = 92
NDA = 4*pi/sqrt(3)


def per_mev2(coefficient_gev):
    return coefficient_gev / MEV_PER_GEV**2


def scale_tev(limit_gev, coupling=1.0, factor=0.5):
    """Solve |C| = factor * g^2 / mass^2 for mass in TeV."""
    return abs(coupling) * sqrt(factor / per_mev2(limit_gev)) / MEV_PER_TEV


def tables():
    rows = [
        "| Channel | March limit (GeV⁻²) | Limit (MeV⁻²) | Scale (TeV), g=1 | Scale (TeV), NDA | Formal g at 92 MeV |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for channel, limit in MARCH.items():
        scale = scale_tev(limit)
        g_max = REFERENCE_MEV * sqrt(2 * per_mev2(limit))
        assert isclose(scale * 1000, 1 / sqrt(2 * limit))
        assert isclose(g_max * scale * MEV_PER_TEV, REFERENCE_MEV)
        rows.append(f"| {channel} | {limit:.2e} | {per_mev2(limit):.2e} | "
                    f"{scale:.3f} | {scale*NDA:.3f} | {g_max:.4e} |")
    rows.extend([
        "", "### Historical operator comparison", "",
        "| Channel | C₁ limit | C₂ limit | C₄ limit | Q₂ scale (TeV) | Q₄ scale (TeV) |",
        "|---|---:|---:|---:|---:|---:|",
    ])
    for channel, (c1, c2, c4) in UTFIT_2008.items():
        rows.append(f"| {channel} | {c1:.2e} | {c2:.2e} | {c4:.2e} | "
                    f"{scale_tev(c2):.2f} | {scale_tev(c4, factor=1):.2f} |")
    assert isclose(per_mev2(MARCH["K"]), 9.0e-19)
    assert isclose(scale_tev(MARCH["K"]), 745.35599249993)
    return "\n".join(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare tables without writing")
    args = parser.parse_args()
    source = Path(__file__).resolve().with_suffix(".md")
    start, end = "<!-- fcnc-begin -->", "<!-- fcnc-end -->"
    before, block = source.read_text(encoding="utf-8").split(start)
    current, after = block.split(end)
    updated = "\n" + tables() + "\n"
    if args.check:
        if current != updated:
            raise SystemExit("FCNC tables differ from the stated coefficient inputs")
        print("Four unit conversions and four operator comparisons verified")
        return
    path = source.parents[1] / "tmp" / "reports" / source.name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(before + start + updated + end + after, encoding="utf-8")
    print(path)


if __name__ == "__main__":
    main()
