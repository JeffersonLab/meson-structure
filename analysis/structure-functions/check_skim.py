#!/usr/bin/env python3
"""Compare a skim with the generator record in the CSV table mc_dis (check only, not part of the analysis)."""
import csv, glob, io, sys, zipfile
import numpy as np, ROOT
skim, csvs = sys.argv[1], sys.argv[2:]
gen = {}
for f in csvs:
    number = f.split("1000evt_")[1]; key = 10 * int(number[:5]) + int(number[7:11])
    z = zipfile.ZipFile(f)
    for r in csv.DictReader(io.TextIOWrapper(z.open(z.namelist()[0]))):
        gen[key, int(r["evt"])] = [float(r[k]) for k in ("xbj", "q2", "y_d", "alphas", "tspectator", "mx2")]
d = ROOT.RDataFrame("events", skim).AsNumpy(["file", "event", "tru_xB", "tru_Q2", "tru_y", "tru_xL", "tru_mt", "tru_MX2"])
row = {}
for i, f in enumerate(d["file"]): row.setdefault(int(f), []).append(i)
a, b = [], []
for f, idx in row.items():
    idx = sorted(idx, key=lambda i: d["event"][i])
    for n, i in enumerate(idx):
        if (f, n) in gen:
            a.append([d["tru_" + k][i] for k in ("xB", "Q2", "y", "xL", "mt", "MX2")]); b.append(gen[f, n])
a, b = np.array(a), np.array(b); b[:, 4] *= -1
print("matched", len(a))
for j, k in enumerate(("xB", "Q2", "y", "xL", "-t", "MX2")):
    print(k, "ratio to generator, 1/50/99 %:", np.percentile(a[:, j] / b[:, j], [1, 50, 99]).round(5))
