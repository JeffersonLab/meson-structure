#!/usr/bin/env python3

"""
Script: analysis_3energies.py

Processes three k_lambda crossing files (5x41, 10x100, 18x275) simultaneously,
building 1D histograms for various kinematic variables from the "Evnts" TTree's
`invts` struct and the `lamb_scat` TLorentzVector. Compares the three energies
on the same set of plots in a style similar to an older fill + step design.

Usage Example:
    python analysis_3energies.py --outdir my_plots --chunk-size 100000 --max-events 200000

Dependencies:
    pip install uproot hist awkward matplotlib
"""

import os
import argparse
import numpy as np
import awkward as ak
import hist
from hist import Hist
import uproot
import matplotlib.pyplot as plt


###############################################################################
# Global Settings
###############################################################################

# Hardcode the file paths for each beam-energy configuration:
FILE_PATHS = {
    "5x41":   r"/mnt/e/data/meson-structure/k_lambda_crossing_0_5.0on41.0_x0.0001-0.9000_q1.0-500.0.root",
    "10x100": r"/mnt/e/data/meson-structure/k_lambda_crossing_0_10.0on100.0_x0.0001-0.9000_q1.0-500.0.root",
    "10x130": r"/mnt/e/data/meson-structure/k_lambda_crossing_0_10.0on100.0_x0.0001-0.9000_q1.0-500.0.root",
    "18x275": r"/mnt/e/data/meson-structure/k_lambda_crossing_0_18.0on275.0_x0.0001-0.9000_q1.0-500.0.root",
}

# Distinguish each beam energy with a color:
COLORS = {
    "5x41":  "green",
    "10x100": "magenta",
    "10x130": "brown",
    "18x275": "blue",
    # 2026-06 and later campaigns: 9 GeV electrons; same colour per proton energy
    "9x100": "magenta",
    "9x130": "brown",
    "9x275": "blue",
}
FALLBACK_COLORS = ["tab:orange", "tab:cyan", "tab:olive", "tab:purple", "tab:gray"]


def color_of(energy):
    """Colour of a beam setting; settings missing from COLORS get a stable fallback."""
    if energy not in COLORS:
        COLORS[energy] = FALLBACK_COLORS[len(COLORS) % len(FALLBACK_COLORS)]
    return COLORS[energy]


###############################################################################
# Histogram Creation
###############################################################################

def create_histograms():
    """
    Returns a dictionary of scikit-hep hist.Hist objects for the
    relevant variables in the Evnts tree: Q2, xBj, yD, W, |tSpec|, pDrest, alphaS,
    plus lambda_pt, lambda_rapidity from the lamb_scat TLorentzVector.
    """
    # 1D hist: Q2
    h_Q2 = Hist.new.Reg(120, 0, 120, name="Q2", label=r"$Q^2$ (GeV^2)").Double()

    # 1D hist: xBj
    h_xbj = Hist.new.Reg(100, 0, 1, name="xbj", label=r"$x_{\mathrm{Bj}}$").Double()

    # 1D hist: yD
    h_yD = Hist.new.Reg(100, 0, 1, name="yD", label="y_D").Double()

    # 1D hist: W
    h_W = Hist.new.Reg(100, 0, 10, name="W", label="W (GeV)").Double()

    # 1D hist: |tSpec|
    h_tSpec = Hist.new.Reg(100, 0, 2, name="tSpec", label=r"$|t_{\mathrm{spectator}}|$ (GeV^2)").Double()

    # 1D hist: pDrest
    h_pDrest = Hist.new.Reg(100, 0, 5, name="pDrest", label="pDrest").Double()

    # 1D hist: alphaS
    h_alphaS = Hist.new.Reg(100, 0, 2, name="alphaS", label="alphaS").Double()

    # 1D hist: lambda_pt
    h_lambda_pt = Hist.new.Reg(100, 0, 4, name="lambda_pt", label=r"Lambda $p_T$ (GeV/c)").Double()

    # 1D hist: lambda_rapidity
    h_lambda_rap = Hist.new.Reg(100, -5, 5, name="lambda_rapidity", label="Lambda Rapidity").Double()

    # Build a dict for convenience
    return {
        "Q2": h_Q2,
        "xbj": h_xbj,
        "yD": h_yD,
        "W": h_W,
        "tSpec": h_tSpec,
        "pDrest": h_pDrest,
        "alphaS": h_alphaS,
        "lambda_pt": h_lambda_pt,
        "lambda_rapidity": h_lambda_rap,
    }


###############################################################################
# Filling Histograms
###############################################################################

def fill_histograms(hists, invariants, lambda_vector):
    """
    Fills the histogram dictionary with one chunk of the 'Evnts' tree:
    `invariants` is the `invts` struct, `lambda_vector` the Lambda TLorentzVector.
    """
    hists["Q2"].fill(Q2=invariants["Q2"])
    hists["xbj"].fill(xbj=invariants["xBj"])
    hists["yD"].fill(yD=invariants["y_D"])
    hists["W"].fill(W=invariants["W"])
    hists["tSpec"].fill(tSpec=np.abs(invariants["tSpectator"]))  # store absolute value
    hists["pDrest"].fill(pDrest=invariants["pDrest"])
    hists["alphaS"].fill(alphaS=invariants["alphaS"])

    # TLorentzVector as uproot reads it: fP (TVector3: fX, fY, fZ) and fE
    lambda_px = lambda_vector["fP"]["fX"]
    lambda_py = lambda_vector["fP"]["fY"]
    lambda_pz = lambda_vector["fP"]["fZ"]
    lambda_E  = lambda_vector["fE"]

    # Derived Lambda kinematics
    lambda_pt = np.sqrt(lambda_px**2 + lambda_py**2)
    eps = 1e-9
    lambda_rapidity = 0.5 * np.log((lambda_E + lambda_pz + eps) / (lambda_E - lambda_pz + eps))

    hists["lambda_pt"].fill(lambda_pt=lambda_pt)
    hists["lambda_rapidity"].fill(lambda_rapidity=lambda_rapidity)


###############################################################################
# Processing a Single File
###############################################################################

def process_file(filename, chunk_size=100_000, max_events=None):
    """
    Reads the 'Evnts' tree in the given ROOT file, in chunks,
    fills the histograms, and returns the histogram dictionary.
    """
    hists = create_histograms()

    root_tree = uproot.open(f"{filename}:Evnts")
    # `invts` is one branch holding a struct; the TLorentzVector branches are
    # written with a trailing dot ("lamb_scat.") in the 2026-06 generator files.
    branch_names = set(root_tree.keys(recursive=False))
    lambda_branch = next((name for name in ("lamb_scat.", "lamb_scat") if name in branch_names), None)
    if "invts" not in branch_names or lambda_branch is None:
        raise RuntimeError(f"{filename}: expected branches 'invts' and 'lamb_scat.', found {sorted(branch_names)}")

    events_processed = 0
    for chunk in root_tree.iterate(["invts", lambda_branch], step_size=chunk_size, entry_stop=max_events):
        fill_histograms(hists, chunk["invts"], chunk[lambda_branch])
        events_processed += len(chunk)

    if events_processed == 0:
        raise RuntimeError(f"{filename}: no events read from the Evnts tree")
    print(f"  {events_processed} events", flush=True)
    return hists


###############################################################################
# Plotting Routines
###############################################################################

def plot_1d_comparison(hists_by_energy, var_key, outdir="plots", xlog=False):
    """
    Plots the 1D histograms for the same variable across the beam energies on one figure.
    hists_by_energy is a dict: { '5x41': <histdict>, '10x100': <histdict>, ... }
    var_key is the key in each histdict for the variable (e.g. "Q2", "xbj", etc.)
    """
    os.makedirs(outdir, exist_ok=True)

    fig, ax = plt.subplots(figsize=(8,6))

    # We'll define a local function that mimics the fill+step style from your snippet
    def _plot_fill_step(hist_obj, label="", color="blue", alpha=0.2):
        # 'hist_obj.plot1d' can accept histtype='fill', but we can do it in two calls:
        hist_obj.plot1d(ax=ax, histtype='fill', color=color, alpha=alpha, label=label)
        hist_obj.plot1d(ax=ax, histtype='step', color=color)

    # Plot each energy's histogram
    for energy, hdict in hists_by_energy.items():
        hist_obj = hdict[var_key]
        _plot_fill_step(hist_obj, label=energy, color=color_of(energy), alpha=0.3)

    # Set axis labels (take the label from one hist)
    any_hist = list(hists_by_energy.values())[0][var_key]
    if any_hist.axes[0].label is not None:
        ax.set_xlabel(any_hist.axes[0].label)
    else:
        ax.set_xlabel(var_key)

    ax.set_ylabel("Counts")

    if xlog:
        ax.set_xscale("log")

    ax.set_title(f"{var_key} by beam energy ({len(hists_by_energy)} energies)")
    ax.legend(loc='best')
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, f"compare_{var_key}.png"))
    plt.close(fig)


def make_all_comparison_plots(hists_by_energy, outdir="plots"):
    """
    Calls plot_1d_comparison for each variable we want to compare.
    """
    # Just list the keys we used
    variable_keys = [
        "Q2", "xbj", "yD", "W", "tSpec", "pDrest", "alphaS",
        "lambda_pt", "lambda_rapidity"
    ]

    # We can define which ones we might want in log scale, for example Q2:
    logx_vars = {"Q2": True}  # or add more as needed

    for var in variable_keys:
        xlog = logx_vars.get(var, False)
        plot_1d_comparison(hists_by_energy, var, outdir=outdir, xlog=xlog)


###############################################################################
# Main Script Logic
###############################################################################

def parse_args():
    parser = argparse.ArgumentParser(
        description="Process three k_lambda crossing files for 5x41, 10x100, 18x275 energies."
    )
    parser.add_argument("--chunk-size", type=int, default=100000,
                        help="Number of events to read per chunk. (default: 100000)")
    parser.add_argument("--max-events", type=int, default=None,
                        help="Max number of events to process for each file.")
    parser.add_argument("--outdir", default="plots",
                        help="Where to store the output comparison plots.")
    return parser.parse_args()


def main():
    args = parse_args()

    # Process each file to produce a dictionary of histograms
    hists_by_energy = {}

    for energy, filepath in FILE_PATHS.items():
        print(f"\nProcessing {energy} file: {filepath}")
        hdict = process_file(
            filename=filepath,
            chunk_size=args.chunk_size,
            max_events=args.max_events
        )
        hists_by_energy[energy] = hdict

    # Now produce comparison plots for each variable
    make_all_comparison_plots(hists_by_energy, outdir=args.outdir)

    print("\nDone! Comparison plots saved to:", args.outdir)


if __name__ == "__main__":
    main()
