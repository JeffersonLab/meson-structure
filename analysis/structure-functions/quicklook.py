#!/usr/bin/env python3
"""Purity, stability, effective entries and closure per bin (text; development check)."""
import sys, numpy as np, ROOT
def arr(f, name):
    h = f.Get(name); n = h.GetNbinsX()
    v = np.array([[h.GetBinContent(i, j) for j in (1, 2)] for i in range(2, n + 1)]); e = np.array([[h.GetBinError(i, j)**2 for j in (1, 2)] for i in range(2, n + 1)])
    return v, e
for path in sys.argv[1:]:
    f = ROOT.TFile.Open(path); print("\n==", path)
    for kind, nq in (("tagged", 6), ("meson", 6)):
        g, ge = arr(f, f"nominal/{kind}_gen"); r, re = arr(f, f"nominal/{kind}_rec"); s, _ = arr(f, f"nominal/{kind}_same")
        R, G, S = r.sum(1), g.sum(1), s.sum(1); neff = np.where(re.sum(1) > 0, R**2 / np.maximum(re.sum(1), 1e-300), 0)
        ok = (neff > 30)
        pur = S[ok] / R[ok]; acc = R[ok] / G[ok]
        # closure: correction from half 0 with the generator model, pseudo-data from half 1 with the nominal physics model
        a, _ = arr(f, f"fluxGenerator/{kind}_gen"); b, _ = arr(f, f"fluxGenerator/{kind}_rec")
        n0 = r[:, 0]**2 / np.maximum(re[:, 0], 1e-300); n1 = r[:, 1]**2 / np.maximum(re[:, 1], 1e-300)
        k = (n0 > 15) & (n1 > 15)
        same = r[k, 1] * g[k, 0] / r[k, 0] / g[k, 1]; es = np.sqrt(1 / n0[k] + 1 / n1[k])
        print(f"{kind}: bins with neff>30: {ok.sum()} of {(G > 0).sum()}; neff total {neff.sum():.0f}; purity 10/50/90 % {np.percentile(pur, [10, 50, 90]).round(2) if ok.any() else '-'}; rec/gen {np.percentile(acc, [10, 50, 90]).round(3) if ok.any() else '-'}")
        if k.any(): print(f"   split-half closure, same model: chi2/n {np.sum(((same - 1) / es)**2):.1f}/{k.sum()}, weighted mean {np.average(same, weights=1 / es**2):.4f} +- {1 / np.sqrt((1 / es**2).sum()):.4f}")
        if kind == "meson":
            xm = list(f.Get("edgesXM"))
            for ix in range(9):
                i = slice(ix * nq, ix * nq + nq)
                print(f"   xM {xm[ix]:.3f}-{xm[ix + 1]:.3f}: neff {neff[i].round(0).astype(int)} purity {np.nan_to_num(S[i] / np.maximum(R[i], 1e-300)).round(2)} rec/gen {np.nan_to_num(R[i] / np.maximum(G[i], 1e-300)).round(3)}")
