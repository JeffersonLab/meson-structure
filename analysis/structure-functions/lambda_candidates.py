#!/usr/bin/env python3
"""Lambda candidates per decay mode, and this analysis' n pi0 vertex solution against EICrecon's.   python lambda_candidates.py <skim dir/k_lambda> <out.json>"""
import json, sys, glob
import ROOT
out = {}
for e in ("5x41", "9x100", "9x130", "9x275"):
    d = ROOT.RDataFrame("events", glob.glob(f"{sys.argv[1]}/{e}/0*.root"))
    good = "std::abs(eicrecon_mass-1.115683)<0.08 && eicrecon_pz>0 && std::abs(eicrecon_vz)<4e4"
    c = {"events": d.Count(), "ppim_decays": d.Filter("mode==1").Count(), "npi0_decays": d.Filter("mode==2").Count(),
         "charged": d.Filter("std::abs(charged_mass-1.115683)<0.02").Count(), "charged_true": d.Filter("std::abs(charged_mass-1.115683)<0.02 && mode==1").Count(),
         "eicrecon_npi0": d.Filter("eicrecon_mass>0").Count(), "eicrecon_npi0_backward_or_diverged": d.Filter("eicrecon_mass>0 && !(eicrecon_pz>0 && std::abs(eicrecon_vz)<4e4)").Count(),
         "eicrecon_npi0_good": d.Filter(good).Count(), "eicrecon_npi0_good_true": d.Filter(good + " && mode==2").Count(),
         "here_npi0": d.Filter("std::abs(neutral_mass-1.115683)<0.08").Count(), "here_npi0_true": d.Filter("std::abs(neutral_mass-1.115683)<0.08 && mode==2").Count()}
    out[e] = {k: int(v.GetValue()) for k, v in c.items()}; print(e, out[e])
json.dump(out, open(sys.argv[2], "w"), indent=1)
