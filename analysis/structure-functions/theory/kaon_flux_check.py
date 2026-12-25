#!/usr/bin/env python3
"""Kaon flux regulators at the edge where they were fitted (pp -> Lambda X, smallest k_T, largest x_L)."""
import sys, numpy as np
from pathlib import Path
from scipy.integrate import quad
# The script of the JAM parameters has an empty function (get_Fk) that stops an import: keep the class above it.
source = (Path(__file__).resolve().parents[2] / "avnish_scripts/barry_split_func_minimal.py").read_text()
scope = {}
exec(source[source.index("class PP2LAMBDA_SPLITTING"):source.index("    def get_Fk")], {"np": np}, scope)
JAM = scope["PP2LAMBDA_SPLITTING"]
from theory_check import flux, CHANNELS, MP
MB = CHANNELS["k_lambda"][0]
PAR = {"IMF exp": 1.532, "cov exp": .774, "cov mon": .532, "Regge": .977, "Pauli-Villars": .551}
def gen(kt2, z):                            # generator, as d^2N/(dx_L dk_T^2), k_T of the Lambda
    return flux(z, kt2 / z + (1 - z) / z * (MB**2 - z * MP**2), "k_lambda") / z
def jam(name, par):
    m = JAM(name); return lambda kt2, z: m.get_fL(kt2, z) * m.get_regulator(kt2, z, par)
models = {"generator": gen, **{n: jam(n, p) for n, p in PAR.items()}, "IMF exp 1.003": jam("IMF exp", 1.003), "cov exp 1.003": jam("cov exp", 1.003)}
print("invariant cross section at 19.9 mb, E d3sigma/dp3 = x_L f sigma/pi (mb/GeV2)")
print(f"{'x_L':>5s} {'kT':>6s} " + " ".join(f"{n:>14s}" for n in models))
for z in (.6, .7, .8, .85, .9, .95):
    for kt in (.075, .3, .5):
        print(f"{z:5.2f} {kt:6.3f} " + " ".join(f"{f(kt**2, z) * z * 19.9 / np.pi:14.4f}" for f in models.values()))
umax = 2.
print("\nmultiplicity per proton, |t| < 0.9 GeV2, x_L > 0.5")
for n, f in models.items():
    g = lambda z: quad(lambda k: f(k, z), 0, max(0., z * (.9 - (1 - z) / z * (MB**2 - z * MP**2))))[0]
    print(f"  {n:14s} {quad(g, .5, .9999, limit=80)[0]:.5f}")
