#!/usr/bin/env python3
"""Charm treatment against the combined HERA charm data (arXiv:1804.01019, Table 2), CTEQ6.6 proton.   python proton_charm_check.py LHAPDF_DIR
Then the size of the charm treatment in F2 of the pion and in the comparison with H1 leading neutrons."""
import sys
from pathlib import Path
import numpy as np, lhagrid, models
from scipy.integrate import quad
from f2_nlo import f2_nlo, f2_charm, reader
from hera_data import H1, XL
L = Path(sys.argv[1]); pf = reader(lhagrid.member(L / "cteq66", 0))
# Q2: (x, reduced charm cross section, total error in %)
DATA = {7.: [(.0005, .1616, 6.0), (.0008, .1199, 7.8), (.0016, .0902, 7.7)],
        12.: [(.0005, .2410, 5.3), (.0008, .1813, 5.1), (.0015, .1476, 6.2), (.003, .1010, 7.8)],
        18.: [(.0005, .2905, 7.0), (.0008, .2554, 4.9), (.00135, .2016, 4.7), (.0025, .1630, 4.7), (.0045, .1137, 8.7)],
        32.: [(.0008, .3756, 5.2), (.0014, .2807, 4.1), (.0024, .2190, 4.7), (.0032, .2015, 6.6), (.0055, .1553, 6.6), (.008, .0940, 11.9)]}
rows = [(q, x, v, e, v / f2_charm(pf, x, q), v / f2_nlo(pf, x, q, (4,))[1]) for q, d in DATA.items() for x, v, e in d]
print("Q2 x data | data / massive charm, data / massless NLO charm"); [print(f"{q:5.0f} {x:.5f} {v:.3f} | {a:.2f} {b:.2f}") for q, x, v, e, a, b in rows]
w = np.array([1 / r[3]**2 for r in rows]); K, M = (np.average([r[k] for r in rows], weights=w) for k in (4, 5)); print(f"weighted mean: data / massive {K:.2f}, data / massless {M:.2f}")
xf = reader(lhagrid.mean_member(L / "JAM25pion_nlonll", range(1, 100)))
print("\npion F2 relative to u d s NLO + massive charm:  Q2 x | charm share | massive charm x K | massless NLO")
for q in (4.2, 8.5, 17., 35., 70.):
    for x in (.002, .006, .017, .055, .14, .3):
        u, c, m = f2_nlo(xf, x, q)[1], f2_charm(xf, x, q), f2_nlo(xf, x, q, (1, 2, 3, 4))[1]; print(f"{q:5.1f} {x:.3f} | {c/(u+c):.3f} | {(u+K*c)/(u+c):.3f} | {m/(u+c):.3f}")
chi, r, n = np.zeros(3), [], 0
for (q2, x), vals in H1.items():
    for z, v in zip(XL, vals):
        if z < .7: continue
        tm = models.tmin("pi_n", z); X = x / (1 - z); fl = quad(lambda t: models.flux("pi_n", "JAM 2026 s-exp 1.62", z, t), tm, tm + .04 / z)[0]
        u, c, m = f2_nlo(xf, X, q2)[1], f2_charm(xf, X, q2), f2_nlo(xf, X, q2, (1, 2, 3, 4))[1]; p = fl * np.array([u + c, u + K * c, m]) / v[0]; r.append(p); chi += ((p - 1) * v[0] / np.hypot(v[1], v[2]))**2
r = np.array(r); print("\nmodel / H1, nine points: massive | massive x K | massless NLO"); print("  mean", r.mean(0).round(3), " min", r.min(0).round(2), " max", r.max(0).round(2), " chi2", chi.round(1))
