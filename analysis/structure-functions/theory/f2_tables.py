#!/usr/bin/env python3
"""Write F2 of the meson as text tables for the ROOT program: rows = x, columns = Q2, one file per model.

    python f2_tables.py LHAPDF_DIR OUT_DIR

Mesons: u, d, s at next-to-leading order, charm with its mass (f2_nlo.py). Generator: 0.361 F2p, CTEQ6.6, u, d, s at leading order.
JAM sets: mean and standard deviation of 99 replicas. FANTO10: central member and symmetric Hessian error.
"""
import sys
from pathlib import Path
import numpy as np
from multiprocessing import Pool
import lhagrid, f2_nlo
L, OUT = Path(sys.argv[1]), Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
X = 1 / (1 + np.exp(-np.linspace(np.log(1e-4 / (1 - 1e-4)), np.log(.98 / .02), 90)))
Q2 = np.geomspace(2, 500, 18)
xx, qq = np.meshgrid(X, Q2, indexing="ij")

def write(name, value, error, note):
    with open(OUT / f"{name}.txt", "w") as f:
        f.write(f"# {note}\n{len(X)} {len(Q2)}\n" + " ".join(f"{v:.8g}" for v in X) + "\n" + " ".join(f"{v:.8g}" for v in Q2) + "\n")
        for block in (value, error):
            for row in block: f.write(" ".join(f"{max(v, 1e-12):.6g}" for v in row) + "\n")
    print(name, "F2(0.01, 0.1, 0.5; 10 GeV2) =", [round(float(np.interp(v, X, value[:, np.argmin(abs(Q2 - 10))])), 4) for v in (.01, .1, .5)])

f2 = lambda s, i, fl=(1, 2, 3, 4): lhagrid.f2_lo(lhagrid.member(L / s, i), xx, qq, fl)
def nlo(grid): return np.array([[f2_nlo.f2(grid, x, q) for q in Q2] for x in X])
def make(job):
    """One table: central value at next-to-leading order with massive charm, relative error from the members at leading order."""
    name, s, kind = job
    if kind == "replicas":
        lo = np.array([f2(s, i) for i in range(1, 100)]); c = nlo(lhagrid.mean_member(L / s, range(1, 100))); return name, c, c * lo.std(0) / lo.mean(0), f"{s}, mean of 99 replicas"
    lo = np.array([lhagrid.f2_lo(lhagrid.member(L / s, i), xx, np.minimum(qq, 99.9) if kind == "csm" else qq) for i in range(3 if kind == "csm" else 16)])
    c = nlo(lhagrid.member(L / s, 0)); d = abs(lo[1:] - lo[0]); return name, c, c / lo[0] * (d.max(0) if kind == "csm" else np.sqrt((d**2).sum(0))), s + (", parton distributions frozen above Q2 = 100 GeV2" if kind == "csm" else "")

if __name__ == "__main__":
    write("generator", .361 * f2("cteq66", 0, (1, 2, 3)), 0 * xx, "0.361 F2p, CTEQ6.6, u d s, leading order: generator v2.0.0, both mesons")
    jobs = [("JAM25pion", "JAM25pion_nlonll", "replicas"), ("JAM21pion", "JAM21PionPDFnlo", "replicas"), ("JAM25kaon", "JAM25kaon_nlonll", "replicas"),
            ("FANTO10pion", "FANTO10_n15", "hessian"), ("CSMpion", "CoSMAO22Pion", "csm"), ("CSMkaon", "CoSMAO22Kaon", "csm")]
    with Pool(6) as pool:
        for name, c, e, note in pool.imap(make, jobs): write(name, c, e, note + "; u d s at NLO, charm with mass 1.28 GeV")
