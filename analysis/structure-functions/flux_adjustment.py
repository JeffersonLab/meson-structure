#!/usr/bin/env python3
"""Detector correction with the flux shape adjusted to the reconstructed (x_L, -t) distribution (K-Lambda).

    python flux_adjustment.py <extract dir> <results dir> <skim directory> [more skim directories]      skims in <directory>/<energy>/*.root

The simulation has the nominal model. Its weights are multiplied by exp(second-order polynomial in the true x_L and -t); the six
coefficients are fitted to the measured distribution. Pseudo-data of every other model test how far the correction still depends on
the model:
  1. all events in both roles, no statistical fluctuation: change of the correction when the pseudo-data's own model is used;
  2. independent halves: corrected pseudo-data over their truth.
Adds to results_k_lambda.json, for each bin: model_adjusted (largest deviation of the models in results.py), generator_adjusted
(the generator's own flux and F2) and fit_error (statistical error of the fit in the correction, 10 fb^-1).
"""
import glob, json, os, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
import ROOT

EX, RES, SKIMS = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:]
HERE = Path(__file__).resolve().parent
MODELS = {"nominal": ("nominal", "JAM25kaon"), "fluxLow": ("low", "JAM25kaon"), "fluxHigh": ("high", "JAM25kaon"),
          "fluxAlternative": ("alternative", "JAM25kaon"), "fluxSExponential": ("sExponential", "JAM25kaon"),
          "f2CSM": ("nominal", "CSMkaon"), "f2Other": ("nominal", "JAM25pion"), "asGenerated": ("generator", "generator")}
TRUE = ("xL", "mt", "xB", "xM", "Q2", "y")
LUMI = 1e7                                              # 10 fb^-1 in nb^-1

with tempfile.TemporaryDirectory(dir=RES) as tmp:       # farm nodes do not load libraries from /tmp
    flags = subprocess.check_output(["root-config", "--cflags", "--libs"], text=True).split()
    subprocess.run(["g++", "-O2", "-shared", "-fPIC", str(HERE / "flux_adjustment.cxx"), "-o", f"{tmp}/lib.so", *flags], check=True)
    ROOT.gInterpreter.Declare("""#include <ROOT/RVec.hxx>
void setEnergy(std::string); void addResponse(double, double); void loadF2(std::string, std::string);
double modelWeight(std::string, std::string, double, double, double, double);
ROOT::RVecD reconstructed(int, double, double, double, float, double, double, double, float, double, double, double);
int regionOf(double, double, double, double); int sourceFiles(std::string, int);""")
    if ROOT.gSystem.Load(f"{tmp}/lib.so") < 0: sys.exit("cannot load the library")
ROOT.EnableImplicitMT(min(12, os.cpu_count()))
for name in ("generator", "JAM25kaon", "CSMkaon", "JAM25pion"): ROOT.loadF2(name, str(HERE / "f2-tables" / f"{name}.txt"))

def load(energy, extract):
    """Events as arrays: weight in nb for each model, true and reconstructed kinematics."""
    ROOT.setEnergy(energy)
    p = extract.Get("response")
    for b in range(1, p.GetNbinsX() + 1):
        if p.GetBinEffectiveEntries(b) >= 20: ROOT.addResponse(p.GetBinCenter(b), p.GetBinContent(b))
    files = [f for d in SKIMS for f in sorted(glob.glob(f"{d}/{energy}/*.root"))]
    d = ROOT.RDataFrame("events", files).Define("region", "regionOf(tru_xL, tru_mt, tru_Q2, tru_y)")
    d = d.Define("r", "reconstructed(e_index, e_px, e_py, e_pz, charged_mass, charged_px, charged_py, charged_pz, neutral_mass, neutral_px, neutral_py, neutral_pz)")
    for i, k in enumerate(("found",) + TRUE): d = d.Define(f"r_{k}", f"r[{i}]")
    for m, (flux, f2) in MODELS.items(): d = d.Define(f"m_{m}", f'modelWeight("{flux}", "{f2}", tru_xL, tru_mt, tru_xM, tru_Q2)')
    a = d.AsNumpy(["w", "file", "region", "r_found"] + [f"tru_{k}" for k in TRUE] + [f"r_{k}" for k in TRUE] + [f"m_{m}" for m in MODELS])
    # generated events covered in each region, as strata::covered
    file = a["file"] // 10; own = np.where(file <= 10000, 0, file // 20000)
    covered = [np.inf] + [(own == 0).sum() + 1000. * len(np.unique(file[own == q])) * ROOT.sourceFiles(energy, q) for q in (1, 2, 3)]
    nb = a["w"] * 1e7 / np.array(covered)[a["region"]]
    return a, file % 2, {m: nb * a[f"m_{m}"] for m in MODELS}

def basis(xL, mt):
    u, v = (np.clip(xL, .45, 1) - .8) / .1, (np.clip(mt, 0, 1.1) - .4) / .2
    return np.stack([np.ones_like(u), u, v, u * u, v * v, u * v], 1)
def factor(P, c): return np.exp(np.clip(P @ c, -8, 8))

class Fit:
    """Coefficients of the polynomial from a measured distribution in 10 x 10 bins of reconstructed x_L and -t."""
    def __init__(self, a, P):
        r = {k: a[f"r_{k}"] for k in TRUE}
        self.s = s = (a["r_found"] > 0) & (r["Q2"] > 3) & (r["Q2"] < 300) & (r["y"] > .05) & (r["y"] < .95) & (r["xL"] > .5) & (r["xL"] < 1) & (r["mt"] > -.1) & (r["mt"] < .9)
        self.cell = ((r["xL"][s] - .5) / .05).astype(int) * 10 + ((r["mt"][s] + .1) / .1).astype(int); self.P = P[s]
    def histogram(self, w): return np.bincount(self.cell, w, 100)
    def __call__(self, data, variance, w):
        """data, variance: measured cells; w: weights of the simulated events, all events. Returns coefficients, covariance, chi2, ndf."""
        w = w[self.s]; h0 = self.histogram(w); c = np.zeros(6)
        ok = (data > 0) & (h0 > 0) & (data**2 > 10 * variance)
        V = (variance + self.histogram(w**2) * (data / np.where(h0 > 0, h0, 1))**2)[ok]
        for _ in range(20):
            now = w * factor(self.P, c)
            J = np.stack([self.histogram(now * p) for p in self.P.T], 1)[ok]; A = (J / V[:, None]).T @ J + .01 * np.eye(6)      # weak pull to 0
            step = np.linalg.solve(A, (J / V[:, None]).T @ (data - self.histogram(now))[ok] - .01 * c); c += np.clip(step, -1, 1)
            if np.abs(step).max() < 1e-4: break
        chi2 = ((data - self.histogram(w * factor(self.P, c)))[ok]**2 / V).sum()
        cov = np.linalg.inv((J / (data[ok] / LUMI)[:, None]).T @ J + .01 * np.eye(6))      # data errors of 10 fb^-1 only
        return c, cov, float(chi2), int(ok.sum() - 6)

def cells(kind, r, v):
    """Bin number as in extract.cxx, -1 outside."""
    e = r["edges"]; nq = len(e["Q2"]) - 1; name, first = ("XM", v["xM"]) if kind == "meson" else ("X", v["xB"]); nx = len(e[name]) - 1
    q, x, l = np.digitize(v["Q2"], e["Q2"]) - 1, np.digitize(first, e[name]) - 1, np.digitize(v["xL"], e["XL"]) - 1
    ok = (v["y"] > .05) & (v["y"] < .95) & (v["mt"] < r["tmax"]) & (q >= 0) & (q < nq) & (x >= 0) & (x < nx)
    if kind == "meson": return np.where(ok & (v["xL"] > r["xL_min_meson"]) & (v["xL"] < 1), x * nq + q, -1)
    return np.where(ok & (l >= 0) & (l < len(e["XL"]) - 1), (l * nx + x) * nq + q, -1)

path = RES / "results_k_lambda.json"; R = json.loads(path.read_text())
for energy, r in R["energies"].items():
    a, half, W = load(energy, ROOT.TFile.Open(str(EX / f"k_lambda_{energy}.root")))
    P = basis(a["tru_xL"], a["tru_mt"]); fit = Fit(a, P); H = fit.histogram; every = np.ones(len(P)); r["flux_fit"] = {}
    adjusted = {}
    for m in MODELS:
        data = H(W[m][fit.s]); c, cov, chi2, ndf = fit(data, data / LUMI, W["nominal"]); adjusted[m] = factor(P, c), cov
        r["flux_fit"][m] = {"coefficients": c.tolist(), "chi2_all_events": chi2, "ndf": ndf}
    exchanged = {}
    for m in MODELS:
        for h in (0, 1):                                # simulation from half h, pseudo-data from the other
            sim, w = W["nominal"] * (half == h), W[m] * (half != h)
            c, _, chi2, ndf = fit(H(w[fit.s]), H(w[fit.s]**2), sim); exchanged[m, h] = sim, w, sim * factor(P, c), chi2, ndf
    print(f"\n{energy}: {len(P)} events, {fit.s.sum()} in the fitted distribution")
    for kind in ("tagged", "meson"):
        b = r["bins"][kind]; use = np.array(b["use"]) > 0; n = len(use)
        g = cells(kind, r, {k: a[f"tru_{k}"] for k in TRUE}); d = np.where(a["r_found"] > 0, cells(kind, r, {k: a[f"r_{k}"] for k in TRUE}), -1)
        total = lambda i, w: np.bincount(i[i >= 0], w[i >= 0], n)
        with np.errstate(divide="ignore", invalid="ignore"):
            correction = lambda w: total(d, w) / total(g, w)
            now = correction(W["nominal"]); assert np.nanmax(np.abs(now[use] / np.array(b["correction"])[use] - 1)) < 1e-6, "differs from extract"
            before, after = {}, {}
            for m in MODELS:
                own = correction(W[m]); before[m] = own / now - 1; after[m] = own / correction(W["nominal"] * adjusted[m][0]) - 1      # as in results.py
            slope = np.stack([total(d, W["nominal"] * p) / total(d, W["nominal"]) - total(g, W["nominal"] * p) / total(g, W["nominal"]) for p in P.T], 1)
            varied = [m for m in MODELS if m not in ("nominal", "asGenerated")]; clean = lambda v: np.nan_to_num(np.asarray(v, float), nan=0., posinf=0., neginf=0.)
            b["model_adjusted"] = clean(np.max(np.abs([after[m] for m in varied]), 0)).tolist(); b["generator_adjusted"] = clean(np.abs(after["asGenerated"])).tolist()
            b["fit_error"] = clean(np.sqrt(np.einsum("ij,jk,ik->i", slope, adjusted["nominal"][1], slope))).tolist()
            b["shift_before"], b["shift_after"] = ({m: clean(v[m]).tolist() for m in MODELS} for v in (before, after))
            med = lambda v: np.median(np.abs(np.asarray(v))[use]) if use.any() else 0.
            print(f"  {kind}: {use.sum()} bins, largest of the models, median {med(np.max(np.abs([before[m] for m in varied]), 0)):.3f} -> {med(b['model_adjusted']):.3f}, worst bin {np.max(np.abs([before[m][use] for m in varied])):.3f} -> {np.max(np.array(b['model_adjusted'])[use]):.3f}; fit error median {med(b['fit_error']):.4f}")
            b["halves"] = {}
            for m in MODELS:
                line = []
                for h in (0, 1):
                    sim, w, better, chi2, ndf = exchanged[m, h]; got, got2, want = total(d, w), total(d, w**2), total(g, w)
                    for s in (sim, better):
                        q, q2 = total(d, s), total(d, s**2); v = got / want / correction(s); e = np.sqrt(got2 / got**2 + q2 / q**2)
                        u = use & np.isfinite(v) & np.isfinite(e); z = 1 / e[u]**2; line.append([float(np.average(v[u], weights=z)), float(z.sum()**-.5), float(((v[u] - 1)**2 * z).sum()), int(u.sum())])
                b["halves"][m] = {"unchanged": [line[0], line[2]], "adjusted": [line[1], line[3]]}
                show = lambda l: f"{l[0]:.3f} +- {l[1]:.3f} ({l[2]:.0f}/{l[3]})"
                print(f"    {m:17s} median shift {med(before[m]):.3f} -> {med(after[m]):.3f}, largest {np.abs(before[m][use]).max():.3f} -> {np.abs(after[m][use]).max():.3f}; halves unchanged {show(line[0])}, {show(line[2])}; adjusted {show(line[1])}, {show(line[3])}; fit chi2 {exchanged[m, 0][3]:.0f}/{exchanged[m, 0][4]}, {exchanged[m, 1][3]:.0f}/{exchanged[m, 1][4]}")
path.write_text(json.dumps(R))
