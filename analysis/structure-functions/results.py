#!/usr/bin/env python3
"""Structure functions, closure tests and projected errors from the output of `extract` (ROOT files); writes results_<channel>.json.

    python results.py <k_lambda|pi_n> <directory with <channel>_<energy>.root> <output directory>

Correction: bin by bin, C = reconstructed / generated in the same bins. F2 of the meson in a bin is the corrected cross section over
the cross section for F2 = 1 with the chosen flux. A bin is used when its purity is at least 0.3 and it has at least 30 effective events.
"""
import json, sys
from pathlib import Path
import numpy as np
import ROOT

CH, IN, OUT = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
OUT.mkdir(parents=True, exist_ok=True)
ENERGIES = ["5x41", "9x100", "9x130", "9x275"]
MIN_PURITY, MIN_EVENTS = 0.3, 30
LUMI = (10., 100.)                                       # fb^-1
# Experimental budget of the EicC projection, PRD 113, 114002 (2026): acceptance 8 %, luminosity 3 %, ratio method 2 %,
# Sigma0 feed-down 5 % (kaon). Its detector-resolution item is replaced by the model dependence found here.
SYST = float(np.sqrt(.08**2 + .03**2 + .02**2 + (.05**2 if CH == "k_lambda" else 0)))
FORMS = ("Low", "High", "Alternative", "Generator") + (("SExponential",) if CH == "k_lambda" else ())
VARIED = ("fluxLow", "fluxHigh", "fluxAlternative", "f2CSM", "f2Other") + (("fluxSExponential",) if CH == "k_lambda" else ())

def halves(f, name):
    h = f.Get(name); n = h.GetNbinsX()
    get = lambda g: np.array([[g(i, j) for j in (1, 2)] for i in range(2, n + 1)])
    return get(h.GetBinContent), get(h.GetBinError)**2

def neff(v, e2): return np.divide(v**2, e2, out=np.zeros_like(v), where=e2 > 0)
def ratio(a, b): return np.divide(a, b, out=np.full_like(np.asarray(a, float), np.nan), where=np.asarray(b) > 0)

def kernel(energy, edges):
    """Integral of the DIS kernel (nb) over bins of x, Q2, x_L, with the y cut: sigma = F2^LB(3) * kernel."""
    ee, ep = (float(v) for v in energy.split("x")); s = 4 * ee * ep
    q, x, l = edges["Q2"], edges["X"], edges["XL"]
    out = np.zeros((len(l) - 1, len(x) - 1, len(q) - 1))
    for i in range(len(x) - 1):
        for j in range(len(q) - 1):
            u = np.exp(np.linspace(np.log(x[i]), np.log(x[i + 1]), 401)); v = np.exp(np.linspace(np.log(q[j]), np.log(q[j + 1]), 401))
            u, v = np.sqrt(u[1:] * u[:-1]), np.sqrt(v[1:] * v[:-1])
            X, Q = np.meshgrid(u, v, indexing="ij"); y = Q / (X * s)
            c = 4 * np.pi / 137.035999**2 / (X * Q**2) * (1 - y + y**2 / 2) * 389379.338 * ((y > .05) & (y < .95))
            area = np.log(x[i + 1] / x[i]) / 400 * np.log(q[j + 1] / q[j]) / 400
            out[:, i, j] = (c * X * Q).sum() * area * np.diff(l)
    return out

res = {"channel": CH, "systematic": SYST, "luminosity_fb": LUMI, "energies": {}}
for energy in ENERGIES:
    path = IN / f"{CH}_{energy}.root"
    if not path.exists(): continue
    f = ROOT.TFile.Open(str(path))
    edges = {k: list(f.Get("edges" + k)) for k in ("Q2", "X", "XL", "XM")}
    y0, y1, tmax, xlope, nev = list(f.Get("cuts"))
    r = {"edges": edges, "tmax": tmax, "xL_min_meson": xlope, "events_simulated": nev, "bins": {}}
    for kind in ("tagged", "meson"):
        gen, gen2 = halves(f, f"nominal/{kind}_gen"); rec, rec2 = halves(f, f"nominal/{kind}_rec"); same, _ = halves(f, f"nominal/{kind}_same")
        eid, _ = halves(f, f"nominal/{kind}_rec_calorimeterID")
        G, R, S = gen.sum(1), rec.sum(1), same.sum(1)
        N = neff(R, rec2.sum(1)); purity = np.nan_to_num(ratio(S, R)); C = ratio(R, G)
        use = (purity >= MIN_PURITY) & (N >= MIN_EVENTS)
        # model dependence of the correction, from the same events
        shift = []
        for m in VARIED:
            a, _ = halves(f, f"{m}/{kind}_gen"); b, _ = halves(f, f"{m}/{kind}_rec"); shift.append(ratio(ratio(b.sum(1), a.sum(1)), C) - 1)
        model = np.max(np.nan_to_num(np.abs(shift)), axis=0)
        # normalisation: cross section for structure function 1
        if kind == "meson":
            unit = halves(f, "unitNominal/meson_gen")[0]; U = unit.sum(1)
            fl = {k: ratio(halves(f, f"unit{k}/meson_gen")[0].sum(1), U) for k in FORMS}
        else:
            U = kernel(energy, edges).ravel(); unit = np.stack([U / 2, U / 2], axis=1); fl = {}
        truth = ratio(G, U)
        counts = R * 1e6                                   # per fb^-1
        # closure: correction from half 0, pseudo-data from half 1, one time with the same model and one with the generator model
        ga, ga2 = halves(f, f"asGenerated/{kind}_gen"); ra, ra2 = halves(f, f"asGenerated/{kind}_rec")
        n0, n1, na = neff(rec[:, 0], rec2[:, 0]), neff(rec[:, 1], rec2[:, 1]), neff(ra[:, 0], ra2[:, 0])
        gerr = lambda v, e2: ratio(e2, v**2)
        clos = {}
        for name, g0, r0, n in (("same", gen[:, 0], rec[:, 0], n0), ("generator", ga[:, 0], ra[:, 0], na)):
            v = rec[:, 1] * ratio(g0, r0) / np.where(gen[:, 1] > 0, gen[:, 1], np.nan)
            e = np.sqrt(ratio(np.ones_like(n), n) + ratio(np.ones_like(n1), n1))      # expected value 1: errors that scale with v bias the mean low
            clos[name] = (v, e)
        # the first test, on the generator's own model: correction and pseudo-data both as generated, bins chosen with these weights
        sa, _ = halves(f, f"asGenerated/{kind}_same"); nb = neff(ra[:, 1], ra2[:, 1])
        own_use = (np.nan_to_num(ratio(sa.sum(1), ra.sum(1))) >= MIN_PURITY) & (neff(ra.sum(1), ra2.sum(1)) >= MIN_EVENTS)
        clos["own"] = (ra[:, 1] * ratio(ga[:, 0], ra[:, 0]) / np.where(ga[:, 1] > 0, ga[:, 1], np.nan), np.sqrt(ratio(np.ones_like(na), na) + ratio(np.ones_like(nb), nb)))
        r["bins"][kind] = {k: np.nan_to_num(np.asarray(v, float), nan=0., posinf=0., neginf=0.).tolist() for k, v in dict(
            use=use, truth=truth, sigma_gen_nb=G, sigma_rec_nb=R, correction=C, purity=purity, stability=ratio(S, G), neff=N, counts_per_fb=counts,
            electron_id=ratio(eid.sum(1), R), model=model, mc_stat=ratio(np.ones_like(N), np.sqrt(N)),
            closure_same=clos["same"][0], closure_same_err=clos["same"][1], closure_generator=clos["generator"][0], closure_generator_err=clos["generator"][1],
            closure_own=clos["own"][0], closure_own_err=clos["own"][1], use_own=own_use,
            **{f"flux_{k}": v for k, v in fl.items()}).items()}
        for name in ("own", "same", "generator"):
            v, e = clos[name]; k = (own_use & (np.minimum(na, nb) > 10) if name == "own" else use & (np.minimum(n0, n1) > 10)) & np.isfinite(v) & (e > 0)
            if k.any():
                w = 1 / e[k]**2
                r["bins"][kind][f"summary_closure_{name}"] = [float(np.average(v[k], weights=w)), float(w.sum()**-.5), float((((v - 1) / e)[k]**2).sum()), int(k.sum())]
    r["fiducial_nb"] = {m: [float(f.Get(f"{m}/xL_gen").Integral(26, 50)), float(f.Get(f"{m}/xL_rec").Integral(26, 50))] for m in ("asGenerated", "nominal")}
    res["energies"][energy] = r
    b = r["bins"]
    print(f"\n{CH} {energy}: {nev:.0f} events; x_L > 0.5 fiducial cross section {r['fiducial_nb']['nominal'][0]:.4f} nb, reconstructed {r['fiducial_nb']['nominal'][1]:.4f} nb (generator model {r['fiducial_nb']['asGenerated'][0]:.4f}, {r['fiducial_nb']['asGenerated'][1]:.4f})")
    for kind in b:
        u = np.array(b[kind]["use"]) > 0
        print(f"  {kind}: usable {u.sum()} bins, neff {np.array(b[kind]['neff'])[u].sum():.0f}; model dependence median {np.median(np.array(b[kind]['model'])[u]) if u.any() else 0:.3f}; events per 10 fb^-1 median {np.median(np.array(b[kind]['counts_per_fb'])[u]) * 10 if u.any() else 0:.0f};",
              " ".join(f"closure {n}: {b[kind]['summary_closure_' + n][0]:.3f}+-{b[kind]['summary_closure_' + n][1]:.3f} chi2 {b[kind]['summary_closure_' + n][2]:.0f}/{b[kind]['summary_closure_' + n][3]}" for n in ("own", "same", "generator") if f"summary_closure_{n}" in b[kind]))
        if kind == "meson" and u.any():
            print("   change of F2 with the flux:", *[f"{n} {np.median(1 / np.array(b[kind]['flux_' + n])[u]) - 1:+.3f}" for n in FORMS])
(OUT / f"results_{CH}.json").write_text(json.dumps(res))
