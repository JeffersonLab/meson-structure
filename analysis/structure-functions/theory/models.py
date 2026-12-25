"""Fluxes f(x_L, t) = d2N/(dx_L d|t|) in GeV^-2 and F2 of the meson: the physics inputs of the analysis.

All fluxes: c g^2/(16 pi^2) (1-x_L) [u + (mB-mp)^2]/(u + mM^2)^2 |F|^2 with u = |t|; c = 2 for n pi+, 1 for Lambda K+.
"""
from pathlib import Path
import numpy as np
import lhagrid

MP = 0.93827203
MASS = {"pi_n": (0.93956536, 0.13957018), "k_lambda": (1.1156, 0.493667)}
F_PI, G_A, D, F = 0.093, 1.27, 0.85, 0.41
# Sources. JAM 2026: arXiv:2610.19415, Table III (extended, s-dependent exponential 1.62(16) GeV). JAM 2018: arXiv:1804.01965.
# H1: EPJC 68, 381 (2010). Chiral dipole: PRD 100, 094026 (2019), Lambda_KL = 1.1(1) GeV from pp -> Lambda X at x_L > 0.7.
# Pauli-Villars: PRD 94, 094035 (2016).

# coupling c*g^2/4pi and the squared form factor |F|^2(z, u)
def _sexp(L, mm): return lambda z, u: np.exp(-2 * (u + mm**2) / (1 - z) / L**2)
def _tdip(L, mm): return lambda z, u: ((L**2 - mm**2) / (L**2 + u))**4
def _sdip(L, mm): return lambda z, u: ((L**2 + MP**2) / (L**2 + MP**2 + (u + mm**2) / (1 - z)))**4
def _pv(L, mm):   return lambda z, u: 1 - ((u + mm**2) / (u + L**2))**2
def _h1(R, mm):   return lambda z, u: np.exp(-R**2 * (u + mm**2) / (1 - z))

mpi, mk = MASS["pi_n"][1], MASS["k_lambda"][1]
G_PI_JAM = 2 * G_A**2 * (2 * MP)**2 / (4 * F_PI**2) / (4 * np.pi)          # 2 x g^2/4pi with g = g_A M/f_pi
G_K_SU3 = ((D + 3 * F) / (2 * np.sqrt(3)))**2 * (MASS["k_lambda"][0] + MP)**2 / F_PI**2 / (4 * np.pi)
FLUX = {
    "pi_n": {"generator": (2 * 14.40, _sdip(1.630, mpi)),
             "JAM 2026 s-exp 1.62": (G_PI_JAM, _sexp(1.62, mpi)),
             "JAM 2026 s-exp 1.46": (G_PI_JAM, _sexp(1.46, mpi)), "JAM 2026 s-exp 1.78": (G_PI_JAM, _sexp(1.78, mpi)),
             "JAM 2018 s-exp 1.31": (G_PI_JAM, _sexp(1.31, mpi)),
             "H1 light-cone exp": (2 * 13.6, _h1(0.93, mpi))},
    "k_lambda": {"generator": (15.56, _sdip(1.003, mk)),
                 "chiral dipole 1.1": (G_K_SU3, _tdip(1.1, mk)),
                 "chiral dipole 1.0": (G_K_SU3, _tdip(1.0, mk)), "chiral dipole 1.2": (G_K_SU3, _tdip(1.2, mk)),
                 "Pauli-Villars 0.545": (G_K_SU3, _pv(0.545, mk)),
                 "JAM s-exp 1.532": (G_K_SU3, _sexp(1.532, mk))}}

def tmin(channel, z):
    mb = MASS[channel][0]
    return (1 - z) / z * (mb**2 - z * MP**2)

def flux(channel, name, z, u):
    c, ff = FLUX[channel][name]
    mb, mm = MASS[channel]
    # H1 uses the vertex factor u alone; the mass difference term is negligible for the neutron
    return c / (4 * np.pi) * (1 - z) * (u + (mb - MP)**2) / (u + mm**2)**2 * ff(z, u)

if __name__ == "__main__":
    from scipy.integrate import quad
    print("couplings g^2/4pi: pion JAM %.2f, kaon SU(3) %.2f" % (G_PI_JAM / 2, G_K_SU3))
    for ch, umax in (("pi_n", .6), ("k_lambda", .9)):
        print(f"\n{ch}, |t| < {umax}: x_L 0.6 0.7 0.8 0.9, integral over 0.5-1")
        for n in FLUX[ch]:
            g = lambda z: quad(lambda u: flux(ch, n, z, u), tmin(ch, z), umax)[0] if tmin(ch, z) < umax else 0.
            print(f"  {n:22s}", " ".join(f"{g(z):.4f}" for z in (.6, .7, .8, .9)), f" {quad(g, .5, .9999, limit=60)[0]:.4f}")
