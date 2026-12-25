#!/usr/bin/env python3
"""Markdown tables and CSV files for the website.   python tables.py <results dir> <docs/structure-functions dir> <docs/public/... dir>"""
import json, sys
from pathlib import Path
import numpy as np
RES, DOCS, PUB = (Path(a) for a in sys.argv[1:4]); T = DOCS / "tables"; T.mkdir(parents=True, exist_ok=True); PUB.mkdir(parents=True, exist_ok=True)
name = lambda e: e.replace("x", "×")
def md(path, head, rows): (T / path).write_text("| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n" + "\n".join("| " + " | ".join(r) + " |" for r in rows) + "\n")
def num(n): return f"{n:.2g}" if n < 1e3 else f"{n / 1e6:.1f} M" if n >= 1e6 else f"{n / 1e3:.0f} k"
for ch in ("pi_n", "k_lambda"):
    p = RES / f"results_{ch}.json"
    if not p.exists(): continue
    R = json.loads(p.read_text()); M = "K" if ch == "k_lambda" else "π"; rows, clos, csv = [], [], ["energy,xM_low,xM_high,Q2_low,Q2_high,F2_bin_average,sigma_reconstructed_nb,events_10fb,statistical_10fb_percent,statistical_100fb_percent,model_percent,model_nominal_flux_percent,flux_fit_percent,experimental_percent,flux_low_percent,flux_high_percent,flux_other_form_percent,flux_s_exponential_percent,flux_generator_percent,purity,correction,effective_simulated_events"]
    for e, r in R["energies"].items():
        gen, rec = r["fiducial_nb"]["nominal"]; b = {k: np.array(v) for k, v in r["bins"]["meson"].items() if not k.startswith(("summary", "halves", "shift_"))}; adjusted = "model_adjusted" in b; u = b["use"] > 0; ut = np.array(r["bins"]["tagged"]["use"]) > 0
        med = lambda v: f"{100 * np.median(v[u]):.1f}" if u.any() else "–"
        fluxu = f"+{100 * np.median(1 / b['flux_Low'][u] - 1):.0f} / −{100 * np.median(1 - 1 / b['flux_High'][u]):.0f}" if u.any() else "–"
        rows.append([name(e), f"{r['events_simulated']:.0f}", f"{gen:.3g}", f"{rec:.3g}", num(rec * 1e7), str(int(ut.sum())), str(int(u.sum())), *(f"{100 * np.median(1 / np.sqrt(np.maximum(b['counts_per_fb'] * l, 1))[u]):.2f}" if u.any() else "–" for l in (10, 100)), med(b["model"]), *([med(b["model_adjusted"])] if adjusted else []), fluxu])
        for kind, label in (("tagged", "Tagged F₂"), ("meson", f"F₂ of the {'kaon' if ch == 'k_lambda' else 'pion'}")):
            c = r["bins"][kind]
            if "summary_closure_own" in c: clos.append([name(e), label] + [f"{c['summary_closure_' + k][0]:.3f} ± {c['summary_closure_' + k][1]:.3f} ({c['summary_closure_' + k][2]:.0f}/{c['summary_closure_' + k][3]})" if f"summary_closure_{k}" in c else "–" for k in ("own", "same", "generator")])
        q, x = r["edges"]["Q2"], r["edges"]["XM"]; nq = len(q) - 1
        for i in np.where(u)[0]:
            n = b["counts_per_fb"][i] * 10
            csv.append(",".join([e] + ["" if v != v else f"{v:.4g}" for v in (x[i // nq], x[i // nq + 1], q[i % nq], q[i % nq + 1], b["truth"][i], b["sigma_rec_nb"][i], n, 100 / n**.5, 100 / (10 * n)**.5, 100 * b["model_adjusted" if adjusted else "model"][i], 100 * b["model"][i], 100 * b["fit_error"][i] if adjusted else float("nan"), 100 * R["systematic"], 100 * (1 / b["flux_Low"][i] - 1), 100 * (1 / b["flux_High"][i] - 1), 100 * (1 / b["flux_Alternative"][i] - 1), 100 * (1 / b.get("flux_SExponential", b["flux_Alternative"] * np.nan)[i] - 1), 100 * (1 / b["flux_Generator"][i] - 1), b["purity"][i], b["correction"][i], b["neff"][i])]))
    md(f"{ch}-yields.md", ["Beams (GeV)", "Simulated events", "σ generated (nb)", "σ reconstructed (nb)", "Events in 10 fb⁻¹", "Bins of the tagged F₂", f"Bins of F₂ {M}", "Statistical, 10 fb⁻¹ (%)", "Statistical, 100 fb⁻¹ (%)", *(["Model, nominal flux (%)", "Model, adjusted flux (%)"] if adjusted else ["Model (%)"]), "Flux (%)"], rows)
    md(f"{ch}-closure.md", ["Beams (GeV)", "Quantity", "Generator model, own correction", "JAM model, own correction", "JAM model, correction from the generator"], clos)
    (PUB / f"{ch}_f2.csv").write_text("\n".join(csv) + "\n"); print(ch, len(csv) - 1, "bins")
K = RES / "results_k_lambda.json"
if K.exists():
    rows = []; show = lambda two: " / ".join(f"{v[0]:.2f}" for v in two)
    for e, r in json.loads(K.read_text())["energies"].items():
        h = r["bins"]["meson"].get("halves")
        if h: rows.append([name(e), f"{max(v[1] for v in h['nominal']['adjusted']):.2f}"] + [f"{show(h[m]['unchanged'])} → {show(h[m]['adjusted'])}" for m in ("nominal", "fluxAlternative", "fluxSExponential", "asGenerated")])
    if rows: md("k_lambda-adjusted.md", ["Beams (GeV)", "Error", "same model", "Pauli-Villars", "exponential in s", "generator"], rows)
L = RES / "lambda_candidates.json"
if L.exists():
    d = json.loads(L.read_text())
    md("k_lambda-candidates.md", ["Beams (GeV)", "Λ → p π⁻ decays", "found", "Λ → n π⁰ decays", "EICrecon, in the mass window", "this analysis, in the mass window", "true n π⁰ among them"],
       [[name(e), f"{v['ppim_decays']}", f"{v['charged']} ({100 * v['charged'] / v['ppim_decays']:.2g} %)", f"{v['npi0_decays']}", f"{v['eicrecon_npi0_good']} ({100 * v['eicrecon_npi0_good'] / v['npi0_decays']:.2g} %)", f"{v['here_npi0']} ({100 * v['here_npi0'] / v['npi0_decays']:.2g} %)", f"{100 * v['here_npi0_true'] / max(v['here_npi0'], 1):.0f} %"] for e, v in d.items()])
