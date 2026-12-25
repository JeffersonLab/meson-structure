#!/usr/bin/env python3
"""Check the physics of EIC_mesonsf_generator v2.0.0 with formulas written independently of its code.

    python theory_check.py --samples DIR --lhapdf DIR

DIR/samples holds <channel>_<beams>.npz: the first 200,000 entries of the generator's Process tree, the
sampling Jacobian, and (integrated cross section, accepted, attempted, phase volume) of the run.
"""
import argparse
from pathlib import Path

import numpy as np

import lhagrid

ALPHA, GEV2_NB = 1 / 137.035999084, 389379.338
MP, ME = 0.93827203, 0.000510999
CHANNELS = {  # baryon mass, meson mass, isospin factor * g^2/4pi, dipole cut-off (GeV), lightest X
    "k_lambda": (1.1156, 0.493667, 15.56, 1.003, 0.493667),
    "pi_n": (0.93956536, 0.13957018, 2 * 14.40, 1.630, 0.13957018)}


def flux(z, u, channel):
    """d^2N/(dx_L d|t|) from the light-cone wave function in k_T, converted with dk_T^2/d|t| = x_L."""
    mb, mm, c, cut, _ = CHANNELS[channel]
    a = 1 - z                                     # light-cone fraction of the meson
    kt2 = z * u - a * (mb**2 - z * MP**2)         # from -t = [kT^2 + (1-z)(mB^2 - z mp^2)]/z
    s = (kt2 + mb**2) / z + (kt2 + mm**2) / a
    ff = ((cut**2 + MP**2) / (cut**2 + s))**2
    # |psi|^2: pseudoscalar vertex, kT^2 + (mB - z mp)^2, energy denominator (s - mp^2)
    dn_dz_dkt2 = c * 4 * np.pi / (16 * np.pi**2) * (kt2 + (mb - z * MP)**2) / (z**2 * a * (s - MP**2)**2) * ff**2
    return dn_dz_dkt2 * z


def coefficient(x, y, q2):
    return 4 * np.pi * ALPHA**2 / (x * q2**2) * (1 - y + y**2 / 2) * GEV2_NB


def integrate(channel, ee, ep, f2p, n=4_000_000, seed=1):
    """Tagged cross section (nb) by plain Monte Carlo in ln x, 1/Q^2, x_L, |t|, phi; f2p(x, Q2) is the proton F2."""
    rng = np.random.default_rng(seed)
    mb, mm, _, _, mx_min = CHANNELS[channel]
    s = 2 * (np.hypot(ee, ME) * np.hypot(ep, MP) + ee * ep)
    lnx = np.log(1e-4) * rng.random(n)
    x = np.exp(lnx)
    iq = 1 / 500 + (1 / 2 - 1 / 500) * rng.random(n)
    q2 = 1 / iq
    z = 0.02 + 0.98 * rng.random(n)
    tmin = (1 - z) / z * (mb**2 - z * MP**2)
    u = 2.0 * rng.random(n)
    phi = 2 * np.pi * rng.random(n)
    y = q2 / (x * s)
    ok = (y < 1) & (u > tmin)
    jac = -np.log(1e-4) * x * (1 / 2 - 1 / 500) * q2**2 * 0.98 * 2.0
    x, q2, z, u, y, jac, tmin, phi = (v[ok] for v in (x, q2, z, u, y, jac, tmin, phi))
    # Meson four-momentum M = P - B in the proton rest frame, z axis along -k.
    pt = np.sqrt(z * (u - tmin))
    eb = (MP**2 + mb**2 + u) / (2 * MP)
    pbz = z * MP - eb                             # x_L = (E_B + p_z)/m_p with +z opposite to the electron
    k = s / (2 * MP)                              # electron energy, massless
    e2 = k * (1 - y)
    kz = q2 / (2 * k)                             # e2(1-cos) from Q2 = 2 k e2 (1 - cos)
    pl, pte = e2 - kz, np.sqrt(np.maximum(q2 * (1 - y) - kz**2, 0))
    qe, qz, qx, qy = k - e2, -(k - pl), -pte * np.cos(phi), -pte * np.sin(phi)
    me_, mz, mx = MP - eb, -pbz, -pt
    mq = me_ * qe - mz * qz - mx * qx
    xm = q2 / (2 * mq)
    mx2 = -u + 2 * mq - q2
    good = (mq > 0) & (xm < 1) & (mx2 > mx_min**2)
    w = np.zeros(len(x))
    w[good] = (coefficient(x, y, q2) * flux(z, u, channel) * jac)[good] * 0.361 * f2p(xm[good], q2[good])
    return w.sum() / n, np.sqrt((w**2).sum()) / n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--samples", required=True)
    ap.add_argument("--lhapdf", required=True)
    args = ap.parse_args()
    cteq = lhagrid.member(Path(args.lhapdf) / "cteq66", 0)
    f2p = lambda x, q2: lhagrid.f2_lo(cteq, x, q2, (1, 2, 3))
    for path in sorted(Path(args.samples).glob("*.npz")):
        channel, beams = path.stem.rsplit("_", 1)
        ee, ep = (float(v) for v in beams.split("on"))
        d = np.load(path)
        total, r, attempts, volume = d["run"]
        u = -d["t"] if d["t"].mean() < 0 else d["t"]
        ratio = lambda a, b: "median %.5f, 1-99 %% %.4f-%.4f" % (np.median(a / b), *np.percentile(a / b, [1, 99]))
        w = (r - 1) / (attempts - 1) * volume / r * d["kernel"] * d["flux"] * d["jac"]
        print(f"== {channel} {beams}")
        print("  flux   generator/independent:", ratio(d["flux"], flux(d["xL"], u, channel)))
        print("  kernel generator/independent:", ratio(d["kernel"], coefficient(d["xbj"], d["y_inelasticity"], d["Q2"]) * d["f2m"]))
        print("  F2p    generator/CTEQ6.6 LHAPDF:", ratio(d["f2N"], f2p(d["xbj"], d["Q2"])))
        print("  F2M    generator/0.361 F2p(xM):", ratio(d["f2m"], 0.361 * f2p(d["xm"], d["Q2"])))
        print("  xM / [xB/(1-xL)], weighted 5-50-95 %%: %.3f %.3f %.3f" % tuple(wq(d["xm"] / d["xM_collinear"], w, [.05, .5, .95])))
        value, error = integrate(channel, ee, ep, f2p)
        print(f"  cross section: generator {total:.4f} nb, independent {value:.4f} +- {error:.4f} nb, ratio {total / value:.4f}")


def wq(v, w, q):
    order = np.argsort(v)
    c = np.cumsum(w[order]) / w.sum()
    return [v[order][min(np.searchsorted(c, p), len(v) - 1)] for p in q]


if __name__ == "__main__":
    main()
