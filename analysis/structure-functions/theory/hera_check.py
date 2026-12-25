#!/usr/bin/env python3
"""Pion flux x F2 of the pion against the leading-neutron data of H1 (EPJC 68, 381; p_T < 0.2 GeV, 5 % normalisation error extra).

    python hera_check.py LHAPDF_DIR

Pure pion exchange must lie below the data: fragmentation and other exchanges add neutrons (H1: 25-35 % in 0.68 < x_L < 0.77).
"""
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import quad
import lhagrid, models, f2_nlo
from hera_data import H1, XL
from theory_check import flux, CHANNELS, MP

L = Path(sys.argv[1])
MN, MPI = CHANNELS["pi_n"][:2]
def h1_flux(z, u):                       # light-cone exponential of H1 eq. (6), R = 0.93 GeV^-1, g^2/4pi = 13.6
    return 13.6 / (2 * np.pi) * (1 - z) * u / (MPI**2 + u)**2 * np.exp(-.93**2 * (MPI**2 + u) / (1 - z))

def gamma(f, z, pt=.2):
    tmin = (1 - z) / z * (MN**2 - z * MP**2)
    return quad(lambda u: f(z, u), tmin, tmin + pt**2 / z)[0]

cteq = lhagrid.member(L / "cteq66", 0)
j21 = f2_nlo.reader(lhagrid.mean_member(L / "JAM21PionPDFnlo", range(1, 100)))
j25 = f2_nlo.reader(lhagrid.mean_member(L / "JAM25pion_nlonll", range(1, 100)))
nlo = lambda xf: lambda x, q: np.array([f2_nlo.f2_nlo(xf, float(v), q)[1] + f2_nlo.f2_charm(xf, float(v), q) for v in np.atleast_1d(x)])
f2 = {"0.361 F2p": lambda x, q: .361 * lhagrid.f2_lo(cteq, x, q, (1, 2, 3)),
      "JAM21 pi": nlo(j21),
      "JAM25 pi": nlo(j25)}
gen = lambda z, u: flux(z, u, "pi_n")
print("flux integrated over p_T < 0.2 GeV at x_L 0.73: generator %.4f, H1 form %.4f (published 0.13)" % (gamma(gen, .73), gamma(h1_flux, .73)))
if len(sys.argv) > 2:                     # figure
    import ROOT, ctypes
    ROOT.gROOT.SetBatch(True); ROOT.gStyle.SetOptStat(0); ROOT.gStyle.SetPadTickX(1); ROOT.gStyle.SetPadTickY(1); ROOT.gStyle.SetEndErrorSize(0)
    c = ROOT.TCanvas("c", "", 1900, 750); c.Divide(3, 1, .002, .002); keep = []; col = ROOT.TColor.GetColor
    for a in "xyz": ROOT.gStyle.SetLabelFont(42, a); ROOT.gStyle.SetTitleFont(42, a); ROOT.gStyle.SetLabelSize(.045, a); ROOT.gStyle.SetTitleSize(.05, a)
    zz = np.linspace(.4, .97, 40)
    for i, ((q2, x), rows) in enumerate(H1.items()):
        p = c.cd(i + 1); p.SetMargin(.15, .03, .14, .09)
        h = p.DrawFrame(.3, 0, 1, .13, f"Q^{{2}} = {q2:g} GeV^{{2}}, x = {x:.3g};x_{{L}};F_{{2}}^{{LN(3)}},  p_{{T}} < 0.2 GeV"); h.GetYaxis().SetTitleOffset(1.45)
        l = ROOT.TLegend(.17, .68, .96, .89); l.SetBorderSize(0); l.SetFillStyle(0); l.SetTextFont(42); l.SetTextSize(.042); l.SetMargin(.14); keep.append(l)
        v = np.array(rows); g = ROOT.TGraphErrors(7, np.array(XL), v[:, 0].copy(), np.zeros(7), np.hypot(v[:, 1], v[:, 2])); g.SetMarkerStyle(20); g.SetMarkerSize(1.6); g.SetLineWidth(3); keep.append(g)
        l.AddEntry(g, "H1 data (EPJC 68, 381)", "pe")
        for n, f, colour, style, label in (("JAM 2026 s-exp 1.62", "JAM25 pi", "#0072B2", 1, "JAM 2026 flux #times JAM 2025 F_{2}^{#pi}"), ("generator", "0.361 F2p", "#D55E00", 2, "Generator v2.0.0")):
            y = np.array([gamma(lambda a, u: models.flux("pi_n", n, a, u), a) * float(f2[f](np.array([x / (1 - a)]), q2)[0]) for a in zz])
            q = ROOT.TGraph(len(zz), zz, y); q.SetLineColor(col(colour)); q.SetLineStyle(style); q.SetLineWidth(4); q.Draw("L"); keep.append(q); l.AddEntry(q, label, "l")
        g.Draw("P"); 
        if i == 0: l.Draw()
    c.SaveAs(sys.argv[2])
for (q2, x), rows in H1.items():
    print(f"\nQ2 = {q2} GeV2, x = {x}\n x_L  x_pi      H1 data          generator flux x: " + "  ".join(f"{n:>9s}" for n in f2) + "   | H1 flux x JAM21")
    for z, (v, a, b) in zip(XL, rows):
        beta = x / (1 - z)
        val = [gamma(gen, z) * float(f(np.array([beta]), q2)[0]) for f in f2.values()]
        h = gamma(h1_flux, z) * float(f2["JAM21 pi"](np.array([beta]), q2)[0])
        print(f"{z:.3f} {beta:.2e} {v:.4f} +- {np.hypot(a, b):.4f}                      " + "  ".join(f"{p:.4f} ({p / v:.2f})" for p in val) + f"   | {h:.4f} ({h / v:.2f})")
