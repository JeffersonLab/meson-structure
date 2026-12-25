#!/usr/bin/env python3
"""Order and charm treatment of F2 against H1 leading neutrons (JAM 2026 flux, p_T < 0.2 GeV, x_L > 0.7).   python nlo_check.py LHAPDF_DIR"""
import sys
from pathlib import Path
import numpy as np, lhagrid, models
from scipy.integrate import quad
from f2_nlo import f2_nlo, f2_charm, reader
from hera_data import H1, XL
L = Path(sys.argv[1]); pf = reader(lhagrid.member(L / "cteq66", 0))
print("proton charm (CTEQ6.6), x Q2: massive, massless LO"); [print("  ", x, q, round(f2_charm(pf, x, q), 3), round(f2_nlo(pf, x, q, (4,))[0], 3)) for x, q in ((.002, 12.), (.005, 12.), (.002, 32.))]
for s in ("JAM25pion_nlonll", "JAM21PionPDFnlo"):
    xf = reader(lhagrid.mean_member(L / s, range(1, 100))); chi = np.zeros(3); n = 0
    print(f"\n{s}: model / H1:  Q2  x_L | massless LO | massless NLO | NLO u d s + massive charm | H1 error")
    for (q2, x), rows in H1.items():
        for z, v in zip(XL, rows):
            if z < .7: continue
            tm = models.tmin("pi_n", z); fl = quad(lambda u: models.flux("pi_n", "JAM 2026 s-exp 1.62", z, u), tm, tm + .04 / z)[0]; X = x / (1 - z); e = np.hypot(v[1], v[2])
            a, b = f2_nlo(xf, X, q2, (1, 2, 3, 4)); r = fl*np.array([a, b, f2_nlo(xf, X, q2)[1] + f2_charm(xf, X, q2)]); chi += ((r - v[0])/e)**2; n += 1
            print(f"  {q2:5.1f} {z:.3f} | " + " | ".join(f"{k/v[0]:.2f}" for k in r) + f" | {e/v[0]:.2f}")
    print("  chi2:", chi.round(1), "points:", n)
