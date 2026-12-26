#!/usr/bin/env python3
"""Figures of the structure-function analysis, drawn with ROOT.   python figures.py <channel> <extract dir> <results dir> <LHAPDF-free theory dir> <out dir>"""
import json, sys
from pathlib import Path
import numpy as np
import ROOT
from scipy.integrate import quad
ROOT.gROOT.SetBatch(True); ROOT.gErrorIgnoreLevel = ROOT.kWarning
CH, EX, RES, OUT = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE / "theory"))
import models
OUT.mkdir(parents=True, exist_ok=True)
KAON = CH == "k_lambda"
R = json.loads((RES / f"results_{CH}.json").read_text())
E = [e for e in ("5x41", "9x100", "9x130", "9x275") if e in R["energies"]]
COLOR = {"5x41": "#0072B2", "9x100": "#009E73", "9x130": "#D55E00", "9x275": "#7B3294"}
MARK = {"5x41": 20, "9x100": 21, "9x130": 22, "9x275": 23}
col = lambda h: ROOT.TColor.GetColor(h)
B, M = ("#Lambda", "K") if KAON else ("n", "#pi")
# model dependence of the correction: with the adjusted flux where flux_adjustment.py was run, its fit error included
def model(b): return np.hypot(b["model_adjusted"], b["fit_error"]) if "model_adjusted" in b else np.asarray(b["model"])
SKIP = ("summary", "halves", "shift_")      # entries of a bin table that are not one number per bin
name_e = lambda e: e.replace("x", " #times ") + " GeV"
S = ROOT.gStyle; S.SetOptStat(0); S.SetPadTickX(1); S.SetPadTickY(1); S.SetLegendBorderSize(0); S.SetEndErrorSize(0); S.SetLineWidth(2)
for a in "xyz": S.SetLabelFont(42, a); S.SetTitleFont(42, a); S.SetLabelSize(.045, a); S.SetTitleSize(.05, a)
KEEP = []

def canvas(w=1500, h=1000, nx=1, ny=1):
    c = ROOT.TCanvas(f"c{len(KEEP)}", "", w, h); KEEP.append(c)
    if nx * ny > 1: c.Divide(nx, ny, .002, .002)
    return c
def frame(pad, x0, y0, x1, y1, title, logx=False, logy=False, l=.14, r=.03, t=.09, b=.14):
    pad.cd(); pad.SetMargin(l, r, b, t); pad.SetLogx(logx); pad.SetLogy(logy)
    h = pad.DrawFrame(x0, y0, x1, y1, title); h.GetYaxis().SetTitleOffset(1.25); h.GetXaxis().SetTitleOffset(1.15); KEEP.append(h); return h
def graph(x, y, ey=None, ex=None, color="#000000", marker=20, size=1.4, line=1, width=3, opt="P"):
    n = len(x); z = np.zeros(n)
    g = ROOT.TGraphErrors() if n == 0 else ROOT.TGraphErrors(n, np.array(x, float), np.array(y, float), z if ex is None else np.array(ex, float), z if ey is None else np.array(ey, float)); KEEP.append(g)
    g.SetMarkerColor(col(color)); g.SetLineColor(col(color)); g.SetMarkerStyle(marker); g.SetMarkerSize(size); g.SetLineWidth(width); g.SetLineStyle(line)
    if n: g.Draw(opt)
    return g
def band(x, lo, hi, color, alpha=.25):
    g = ROOT.TGraph(2 * len(x), np.concatenate([x, x[::-1]]).astype(float), np.concatenate([lo, hi[::-1]]).astype(float)); KEEP.append(g)
    g.SetFillColorAlpha(col(color), alpha); g.SetLineColor(col(color)); g.Draw("F"); return g
def legend(x0, y0, x1, y1, items, size=.042, cols=1):
    l = ROOT.TLegend(x0, y0, x1, y1); l.SetFillStyle(0); l.SetTextFont(42); l.SetTextSize(size); l.SetNColumns(cols); l.SetMargin(.16 if cols == 1 else .12); KEEP.append(l)
    for g, t, o in items: l.AddEntry(g, t, o)
    l.Draw(); return l
def text(x, y, s, size=.045, align=11):
    t = ROOT.TLatex(); t.SetNDC(); t.SetTextFont(42); t.SetTextSize(size); t.SetTextAlign(align); t.DrawLatex(x, y, s); KEEP.append(t)
def save(c, name): c.SaveAs(str(OUT / f"{CH}_{name}.png"))
def table(name):
    rows = (HERE / "f2-tables" / f"{name}.txt").read_text().splitlines()[1:]
    nx, nq = map(int, rows[0].split()); v = np.array(" ".join(rows[1:]).split(), float); x, q = v[:nx], v[nx:nx + nq]; v = v[nx + nq:].reshape(2, nx, nq)
    def f(xv, Q2, k=0):
        i = np.log(q); w = np.array([np.interp(np.log(Q2), i, np.log(v[k][a])) for a in range(nx)]); return np.exp(np.interp(np.log(xv / (1 - xv)), np.log(x / (1 - x)), w))
    return f

# --- flux integrated over t
umax = .9 if KAON else .6
z = np.linspace(.45, .985, 60)
fl = {n: np.array([quad(lambda u: models.flux(CH, n, a, u), models.tmin(CH, a), umax)[0] if models.tmin(CH, a) < umax else 0 for a in z]) for n in models.FLUX[CH]}
nom, lo, hi, alt = ("chiral dipole 1.1", "chiral dipole 1.0", "chiral dipole 1.2", "Pauli-Villars 0.545") if KAON else ("JAM 2026 s-exp 1.62", "JAM 2026 s-exp 1.46", "JAM 2026 s-exp 1.78", "H1 light-cone exp")
c = canvas(1200, 900); frame(c, .45, 0, 1, (1.6 if KAON else 1.45) * fl[hi].max(), f"Flux of {M}^{{+}} in the proton, |t| < {umax} GeV^{{2}};x_{{L}};dN/dx_{{L}}")
b = band(z, fl[lo], fl[hi], "#0072B2"); g0 = graph(z, fl[nom], color="#0072B2", opt="L", width=4); g1 = graph(z, fl[alt], color="#009E73", opt="L", line=7, width=4); g2 = graph(z, fl["generator"], color="#D55E00", opt="L", line=2, width=4)
gs = [(graph(z, fl["JAM s-exp 1.532"], color="#CC79A7", opt="L", line=9, width=4), "Exponential in s, #Lambda = 1.532 GeV", "l")] if KAON else []
legend(.17, .66 if KAON else .70, .9, .89, [(g0, "Chiral theory fit to pp #rightarrow #LambdaX, #Lambda = 1.1 GeV" if KAON else "JAM 2026 fit to HERA neutrons, #Lambda = 1.62 GeV", "l"), (b, "Cutoff #pm 0.1 GeV" if KAON else "Cutoff #pm 0.16 GeV", "f"),
        (g1, "Pauli-Villars, #mu = 0.545 GeV" if KAON else "H1 light-cone exponential", "l")] + gs + [(g2, "Generator v2.0.0", "l")], .037); save(c, "flux")

# --- F2 of the meson, inputs
x = 1 / (1 + np.exp(-np.linspace(np.log(.004), np.log(.93 / .07), 120))); Q = 10.
main, csm = ("JAM25kaon", "CSMkaon") if KAON else ("JAM25pion", "CSMpion")
c = canvas(1200, 900); frame(c, .004, 0, 1, .62, f"Structure function of the {'kaon' if KAON else 'pion'} at Q^{{2}} = 10 GeV^{{2}};x_{{{M}}};F_{{2}}^{{{M}}}", logx=True)
T = table(main); v, e = T(x, Q), T(x, Q, 1)
if KAON:
    ok = x > .1; b = band(x[ok], (v - e)[ok], (v + e)[ok], "#0072B2"); band(x[~ok], (v - e)[~ok], (v + e)[~ok], "#0072B2", .08)
else: b = band(x, v - e, v + e, "#0072B2")
g0 = graph(x, v, color="#0072B2", opt="L", width=4); items = [(g0, f"JAM 2025 {'kaon' if KAON else 'pion'}, #pm 1#sigma" + (" (pale: x < 0.1)" if KAON else ""), "l")]
if not KAON: items.append((graph(x, table("FANTO10pion")(x, Q), color="#CC79A7", opt="L", line=9, width=4), "Fant#hat{o}mas 2025 pion", "l"))
items += [(graph(x, table(csm)(x, Q), color="#009E73", opt="L", line=7, width=4), "Continuum Schwinger methods", "l"), (graph(x, table("generator")(x, Q), color="#D55E00", opt="L", line=2, width=4), "Generator: 0.361 F_{2}^{p}", "l")]
legend(.36, .68, .95, .89, items, .036); save(c, "f2_inputs")

# --- acceptance x efficiency
files = {e: ROOT.TFile.Open(str(EX / f"{CH}_{e}.root")) for e in E}
c = canvas(1800, 800, 2, 1); top = .16 if KAON else 1.25
for i, (v, ttl, a, b1) in enumerate((("xL", "x_{L}", .3, 1.), ("t", "-t (GeV^{2})", 0, .9 if KAON else .6))):
    frame(c.cd(i + 1), a, 0, b1, top, f"Found {'Lambda and electron' if KAON else 'neutron and electron'} / generated;true {ttl};fraction"); it = []
    for e in E:
        n, d = files[e].Get(f"nominal/{v}_gen_found").Clone(), files[e].Get(f"nominal/{v}_gen").Clone()
        if v == "t": n.Rebin(3), d.Rebin(3)
        elif KAON: n.Rebin(2), d.Rebin(2)
        px, py, pe = [], [], []
        for k in range(1, d.GetNbinsX() + 1):
            if d.GetBinContent(k) > 0 and a <= d.GetBinCenter(k) <= b1:
                q = n.GetBinContent(k) / d.GetBinContent(k); ne = d.GetBinContent(k)**2 / d.GetBinError(k)**2
                if ne > 20: px.append(d.GetBinCenter(k)); py.append(q); pe.append(np.sqrt(max(q * (1 - q), .0001) / ne))
        it.append((graph(px, py, pe, color=COLOR[e], marker=MARK[e]), name_e(e), "p"))
    if i == 0: legend(.17, .76, .95, .89, it, .042, 2)
save(c, "acceptance")

# --- resolution
c = canvas(1800, 1000, 3, 2)
for i, (h, lab, x0, x1) in enumerate((("xL", "x_{L} (reco - true)", -.3, .3), ("t", "-t (reco - true) (GeV^{2})", -.4, .4), ("x", "x (reco / true)", 0, 2), ("Q2", "Q^{2} (reco / true)", .7, 1.3), ("xM", f"x_{{{M}}} (reco / true)", 0, 3))):
    pad = c.cd(i + 1); hs = []
    for e in E:
        for kind in ((2, 1) if KAON else (1,)):
            p = files[e].Get(f"res_{h}").ProjectionX(f"p{e}{h}{kind}", kind + 1, kind + 1); p.SetDirectory(0); KEEP.append(p)
            if p.GetEffectiveEntries() < 60 or (KAON and kind == 1 and e != "9x275"): continue
            if KAON: p.Rebin(4)
            p.Scale(1 / p.Integral() / p.GetBinWidth(1)); p.SetLineColor(col(COLOR[e])); p.SetLineWidth(3); p.SetLineStyle(1 if kind == 2 or not KAON else 7); hs.append((p, e, kind))
    frame(pad, x0, 0, x1, 1.35 * max(p.GetMaximum() for p, *_ in hs) if hs else 1, f";{lab};normalised", l=.16); [p.Draw("HIST SAME") for p, *_ in hs]
    if h == "xL": leg = [(p, name_e(e) + ("" if not KAON else ", p#pi^{-}" if k == 2 else ", n#pi^{0}"), "l") for p, e, k in hs]
c.cd(6); legend(.1, .25, .95, .8, leg, .075); save(c, "resolution")

# --- purity and usable bins
c = canvas(1800, 1300, 2, 2); S.SetPalette(ROOT.kViridis);
for i, e in enumerate(E):
    ed, b = R["energies"][e]["edges"], R["energies"][e]["bins"]["meson"]; nq = len(ed["Q2"]) - 1
    h = ROOT.TH2D(f"pur{e}", f"{name_e(e)};x_{{{M}}};Q^{{2}} (GeV^{{2}})", len(ed["XM"]) - 1, np.array(ed["XM"], float), nq, np.array(ed["Q2"], float)); h.SetDirectory(0); KEEP.append(h)
    for k, p in enumerate(b["purity"]):
        if b["neff"][k] >= (5 if KAON else 30) and p > 0: h.SetBinContent(k // nq + 1, k % nq + 1, round(p, 2))
    p = c.cd(i + 1); p.SetLogx(); p.SetLogy(); p.SetMargin(.12, .13, .14, .09); h.SetMinimum(0); h.SetMaximum(1); h.GetYaxis().SetTitleOffset(1.05); h.Draw("COLZ")
    for k, v in enumerate(b["purity"]):         # at the centre of the cell on the logarithmic axes
        if b["neff"][k] >= (5 if KAON else 30) and v > 0:
            (x0, x1), (y0, y1) = ed["XM"][k // nq:k // nq + 2], ed["Q2"][k % nq:k % nq + 2]; t = ROOT.TLatex(np.sqrt(x0 * x1), np.sqrt(y0 * y1), f"{v:.2f}"); t.SetTextFont(42); t.SetTextAlign(22); t.SetTextSize(.033 if KAON else .026); t.SetTextAngle(90 if x1 / x0 < 1.6 else 0); t.SetTextColor(ROOT.kBlack if v > .8 else ROOT.kWhite); t.Draw(); KEEP.append(t)
save(c, "purity")

# --- closure
c = canvas(1800, 1000, 2, 2)
for i, e in enumerate(E):
    b = {k: np.array(v) for k, v in R["energies"][e]["bins"]["meson"].items() if not k.startswith(SKIP)}; ed = R["energies"][e]["edges"]; nq = len(ed["Q2"]) - 1
    u = np.where((b["use"] > 0) & (b["closure_same"] > 0))[0]; n = max(len(u), 1); p = c.cd(i + 1)
    h = frame(p, -.5, .0, n - .5, 2.4, f"{name_e(e)};bin (x_{{{M}}} rises to the right, Q^{{2}} inside each x_{{{M}}});F_{{2}}^{{{M}}} extracted / input", l=.1); h.GetXaxis().SetNdivisions(0); h.GetYaxis().SetTitleOffset(.85); text(.97, .04, h.GetXaxis().GetTitle(), .045, 31); h.GetXaxis().SetTitle("")
    l = ROOT.TLine(-.5, 1, n - .5, 1); l.SetLineStyle(2); l.Draw(); KEEP.append(l); X = np.arange(len(u))
    a = graph(X - .12, b["closure_same"][u], b["closure_same_err"][u], color="#0072B2", marker=20); g = graph(X + .12, b["closure_generator"][u], b["closure_generator_err"][u], color="#D55E00", marker=24)
    if i == 0: legend(.13, .74, .95, .89, [(a, "Correction from the same model", "pe"), (g, "Correction from the generator's model", "pe")], .045)
    if not len(u): text(.5, .5, "No bin with 30 effective events", .05, 22)
save(c, "closure")

# --- model dependence of the correction, before and after the adjustment of the flux
if "model_adjusted" in R["energies"][E[0]]["bins"]["meson"]:
    c = canvas(1800, 1000, 2, 2)
    for i, e in enumerate(E):
        b = R["energies"][e]["bins"]["meson"]; u = np.where(np.array(b["use"]) > 0)[0]; n = len(u); X = np.arange(n); v0, v1 = (100 * np.array(b[k])[u] for k in ("model", "model_adjusted"))
        h = frame(c.cd(i + 1), -.5, .4, n - .5, 1500, f"{name_e(e)};bin (x_{{K}} rises to the right, Q^{{2}} inside each x_{{K}});largest change of the correction (%)", logy=True, l=.1); h.GetXaxis().SetNdivisions(0); h.GetYaxis().SetTitleOffset(.85); text(.97, .04, h.GetXaxis().GetTitle(), .045, 31); h.GetXaxis().SetTitle("")
        a, g = graph(X, v0, color="#D55E00", marker=24, size=1.8), graph(X, v1, color="#0072B2", marker=20, size=1.8)
        if i == 0: legend(.13, .74, .95, .89, [(a, "Nominal flux in the simulation", "p"), (g, "Flux adjusted to the measured x_{L} and -t", "p")], .045)
    save(c, "model_dependence")

# --- projected F2 of the meson
ed = R["energies"][E[0]]["edges"]; nq = len(ed["Q2"]) - 1; ncol = 3 if nq > 4 else 2
c = canvas(1900 if ncol == 3 else 1500, 1250, ncol, 2); G = {}
for j in range(nq):
    q0, q1 = ed["Q2"][j], ed["Q2"][j + 1]; q = np.sqrt(q0 * q1); p = c.cd(j + 1); xx = 1 / (1 + np.exp(-np.linspace(np.log(.0015), np.log(.93 / .07), 120)))
    frame(p, .0015, 0, 1, .85 if q < 100 else .65, f"{q0:g} < Q^{{2}} < {q1:g} GeV^{{2}};x_{{{M}}};F_{{2}}^{{{M}}}", logx=True)
    v, er = T(xx, q), T(xx, q, 1); G["b"] = band(xx, v - er, v + er, "#7f7f7f"); G["c"] = graph(xx, table(csm)(xx, q), color="#000000", opt="L", line=7, width=3); G["g"] = graph(xx, table("generator")(xx, q), color="#7f7f7f", opt="L", line=2, width=3)
    for i, e in enumerate(E):
        b = {k: np.array(w) for k, w in R["energies"][e]["bins"]["meson"].items() if not k.startswith(SKIP)}; xm = ed["XM"]
        k = [a * nq + j for a in range(len(xm) - 1) if b["use"][a * nq + j] > 0]; x0 = np.array([np.sqrt(xm[a // nq] * xm[a // nq + 1]) for a in k]) * 1.07**(i - 1.5)
        # bin-centre correction: the bin average times F2(centre) / F2(average) of the same model, i.e. the model at the centre
        y = T(np.array([np.sqrt(xm[a // nq] * xm[a // nq + 1]) for a in k]), q) if len(k) else np.zeros(0)
        stat = 1 / np.sqrt(np.maximum(b["counts_per_fb"][k] * 10, 1)); tot = np.sqrt(stat**2 + R["systematic"]**2 + model(b)[k]**2)
        G[e] = graph(x0, y, y * tot, color=COLOR[e], marker=MARK[e], size=1.5)
    if not any((np.array(R["energies"][e]["bins"]["meson"]["use"])[j::nq] > 0).any() for e in E): text(.94, .84 if j != 1 else .54, "simulated sample too small", .042, 32)
    if j == 0: legend(.42, .66, .96, .89, [(G["b"], "JAM 2025 #pm 1#sigma", "f"), (G["c"], "Continuum Schwinger", "l"), (G["g"], "Generator", "l")], .042)
    if j == 1: legend(.56, .62, .96, .89, [(G[e], name_e(e), "pe") for e in E], .042)
save(c, "f2_meson")

# --- tagged structure function against x_L, for one x-Q2 bin per energy with most usable x_L bins
def tagged_model(z0, z1, xv, q):
    """Flux x F2 at the centre of a bin in x and Q2, averaged over its x_L range."""
    zz = z0 + (z1 - z0) * (np.arange(8) + .5) / 8
    one = lambda a: quad(lambda u: models.flux(CH, nom, a, u), models.tmin(CH, a), umax)[0] * T(np.array([xv / (1 - a)]), q)[0] if models.tmin(CH, a) < umax and xv / (1 - a) < .95 else 0.
    return np.mean([one(a) for a in zz])
c = canvas(1800, 1000, 2, 2)
for i, e in enumerate(E):
    ed, b = R["energies"][e]["edges"], {k: np.array(v) for k, v in R["energies"][e]["bins"]["tagged"].items() if not k.startswith(SKIP)}
    nx, nq, nl = (len(ed[k]) - 1 for k in ("X", "Q2", "XL")); u = b["use"].reshape(nl, nx, nq); score = u.sum(0)
    best = [np.unravel_index(k, score.shape) for k in np.argsort(-score, axis=None, kind="stable")]; seen, picks = set(), []
    for (ix, iq) in best:
        if score[ix, iq] >= 2 and iq not in seen and len(picks) < 3: picks.append((ix, iq)); seen.add(iq)
    Y = {(ix, iq): np.array([tagged_model(ed["XL"][a], ed["XL"][a + 1], np.sqrt(ed["X"][ix] * ed["X"][ix + 1]), np.sqrt(ed["Q2"][iq] * ed["Q2"][iq + 1])) for a in range(nl)]) for ix, iq in picks}
    ym = max([(Y[p] * (u[:, p[0], p[1]] > 0)).max() for p in picks] or [.1])
    p = c.cd(i + 1); frame(p, .5, 0, 1, 1.75 * ym, f"{name_e(e)};x_{{L}};F_{{2}}^{{L{B if KAON else chr(78)}(3)}}", l=.13); it = []
    for n, (ix, iq) in enumerate(picks):
        k = np.arange(nl) * nx * nq + ix * nq + iq; k = k[b["use"][k] > 0]; zc = np.array([(ed["XL"][a // (nx * nq)] + ed["XL"][a // (nx * nq) + 1]) / 2 for a in k]) + .008 * (n - 1)
        st = 1 / np.sqrt(np.maximum(b["counts_per_fb"][k] * 10, 1)); y = Y[ix, iq][k // (nx * nq)]
        it.append((graph(zc, y, y * np.sqrt(st**2 + R["systematic"]**2 + model(b)[k]**2), color=("#0072B2", "#D55E00", "#009E73")[n], marker=(20, 21, 22)[n]), f"{ed['X'][ix]:g} < x < {ed['X'][ix + 1]:g}, {ed['Q2'][iq]:g} < Q^{{2}} < {ed['Q2'][iq + 1]:g} GeV^{{2}}", "p"))
    if it: legend(.16, .87 - .06 * len(it), .80, .87, it, .042)
    else: text(.5, .5, "Fewer than two x_{L} bins with 30 effective events", .045, 22)
save(c, "f2_tagged")
