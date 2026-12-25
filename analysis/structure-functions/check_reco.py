#!/usr/bin/env python3
"""Reconstructed columns of a skim against EICrecon and the truth (check only)."""
import sys, numpy as np, ROOT
ch, *files = sys.argv[1:]
d = ROOT.RDataFrame("events", files).AsNumpy()
pc = lambda v: np.percentile(v, [5, 16, 50, 84, 95]).round(4) if len(v) else "none"
e = d["e_index"] >= 0; n = len(e)
print(ch, "events", n, "e found", e.mean().round(4), "is the true one", d["e_true"][e].mean().round(4), "calorimeter ID", d["e_id"].mean().round(4))
k = "neutral"; m = e & (d["ek_Q2"] > 0) & d["e_true"]
print(" Q2 / EICrecon", pc(d[k + "_Q2"][m] / d["ek_Q2"][m]), " x", pc(d[k + "_xB"][m] / d["ek_x"][m]))
print(" Q2 / true", pc(d[k + "_Q2"][m] / d["tru_Q2"][m]), " x (y>0.05)", pc((d[k + "_xB"] / d["tru_xB"])[m & (d["tru_y"] > .05)]))
P = lambda k: np.sqrt(d[k + "_px"]**2 + d[k + "_py"]**2 + d[k + "_pz"]**2)
for k in (["charged", "neutral"] if ch == "k_lambda" else ["neutral"]):
    f = d[k + "_mass"] > 0
    if ch == "k_lambda":
        print(f" {k}: found {f.mean():.4f}; true mode of the found ones p pi-, n pi0, other:", [int(((d["mode"] == i) & f).sum()) for i in (1, 2, 0)], "mass", pc(d[k + "_mass"][f]))
        f &= np.abs(d[k + "_mass"] - 1.1157) < (.02 if k == "charged" else .08)
        f &= d["mode"] == (1 if k == "charged" else 2)
    if k == "neutral" and ch == "k_lambda":
        o = d["eicrecon_mass"] > 0; good = o & (np.abs(d["eicrecon_mass"] - 1.1157) < .08) & (d["eicrecon_pz"] > 0) & (np.abs(d["eicrecon_vz"]) < 4e4)
        print("  EICrecon candidates", int(o.sum()), "in the mass window and forward", int(good.sum()), "| mine in the window", int(f.sum()), "both", int((good & f).sum()))
    print(f" {k}: selected {f.sum()}, E/E true", pc(P(k)[f] / d["tru_E_b"][f]), " xL-true", pc((d[k + "_xL"] - d["tru_xL"])[f & e]), " -t minus true", pc((d[k + "_mt"] - d["tru_mt"])[f & e]))
    if ch == "k_lambda": print("  decay vertex z, reco - true (mm)", pc((d[k + "_vz"] - d["tru_vz_b"])[f]))
