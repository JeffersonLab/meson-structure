#!/usr/bin/env python3
"""How far the generator's model choices are from other published ones: F2 of the meson, and the meson flux."""
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import quad
import lhagrid
from theory_check import flux, CHANNELS, MP

L = Path(sys.argv[1])
cteq = lhagrid.member(L / "cteq66", 0)
def pion(x, q2, fl=(1, 2, 3, 4)): return np.mean([lhagrid.f2_lo(g, x, q2, fl) for g in PI], axis=0)
PI = [lhagrid.member(L / "JAM21PionPDFnlo", i) for i in range(0, 41, 2)]
KA = [lhagrid.member(L / "JAM25kaon_nlonll", i) for i in range(1, 41, 2)]
KF = [lhagrid.member(L / "JAM25kaon_nlonll_F2K", i) for i in range(1, 41, 2)]
f2k_nlo = lambda x, q2: np.array([sum(g.xfx(p, x, q2) for p in g.pids) for g in KF])
f2k_lo = lambda x, q2: np.array([lhagrid.f2_lo(g, x, q2) for g in KA])
f2pi = lambda x, q2: np.array([lhagrid.f2_lo(g, x, q2) for g in PI[1:]])
x = np.array([1e-3, 3e-3, .01, .03, .1, .2, .3, .5, .7, .9])
for q2 in (10., 60.):
    print(f"\nQ2 = {q2:g} GeV2\n   x      0.361F2p  JAM21pi(LO)+-    JAM25K NLO+-     JAM25K LO")
    a, b, c, d = 0.361 * lhagrid.f2_lo(cteq, x, q2, (1, 2, 3)), f2pi(x, q2), f2k_nlo(x, q2), f2k_lo(x, q2)
    for i, v in enumerate(x):
        print(f"{v:7.3f}  {a[i]:.4f}   {b[:, i].mean():.4f} {b[:, i].std():.4f}   {c[:, i].mean():.4f} {c[:, i].std():.4f}   {d[:, i].mean():.4f}")

# Other regulators, squared, with parameters from the JAM leading-baryon fits quoted in avnish_scripts.
def variant(z, u, ch, name, par):
    mb, mm, c, *_ = CHANNELS[ch]
    t = -u
    base = c / (4 * np.pi) * (1 - z) * (u + (mb - MP)**2) / (u + mm**2)**2
    s = MP**2 + (u + mm**2) / (1 - z)
    reg = {"s-exp": np.exp(2 * (MP**2 - s) / par**2), "t-exp": np.exp(2 * (t - mm**2) / par**2),
           "t-mon": ((par**2 - mm**2) / (par**2 - t))**2,
           "Regge": (1 - z)**(-2 * t) * np.exp(2 * (t - mm**2) / par**2),
           "PV": 1 - ((t - mm**2) / (t - par**2))**2}[name]
    return base * reg
sets = {"k_lambda": {"s-exp": 1.532, "t-exp": .774, "t-mon": .532, "Regge": .977, "PV": .551}}
for ch in CHANNELS:
    mb = CHANNELS[ch][0]
    tm = lambda z: (1 - z) / z * (mb**2 - z * MP**2)
    def total(f, zlo=.02, umax=2.):
        return quad(lambda z: quad(lambda u: f(z, u), tm(z), umax, limit=80)[0] if tm(z) < umax else 0, zlo, .9999, limit=80)[0]
    print(f"\n{ch}: mesons per proton, |t| < 2 GeV2: generator {total(lambda z, u: flux(z, u, ch)):.4f}")
    for name, par in sets.get(ch, {}).items():
        print(f"   {name:6s} {total(lambda z, u: variant(z, u, ch, name, par)):.4f}", end="")
    print("\n   xL, |t|-tmin=0.1: flux and ratio of the variants to the generator")
    for z in (.5, .6, .7, .8, .9):
        u = tm(z) + .1
        print(f"   {z:.1f} t={u:.2f} {flux(z, u, ch):.4f} ", " ".join(f"{n}:{variant(z, u, ch, n, p) / flux(z, u, ch):.2f}" for n, p in sets.get(ch, {}).items()))
