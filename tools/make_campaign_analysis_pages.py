#!/usr/bin/env python3
"""Write the website analysis pages of a campaign from its analysis output tree.

Input is a copy of `<campaign base_dir>/analysis` (only the PNG files are needed):

    rsync -a --prune-empty-dirs --include='*/' --include='*.png' --exclude='*' \
        ifarm:/work/eic3/users/romanov/meson-structure-2026-12/analysis/ /some/dir/analysis-2026-12/

    python tools/make_campaign_analysis_pages.py /some/dir/analysis-2026-12 --campaign 2026-12

The script copies the plots to `docs/public/analysis/campaign-<campaign>/<analysis>/<energy>/`
and writes one markdown page per entry of PAGES to `docs/campaign-<campaign>/`. The beam energy
is removed from plot file names (`q2_9x130GeV.png` -> `q2.png`), so one plot has the same name
at every energy and the energy selector of the page can switch between them.

Campaigns with several channels have one folder per channel; run the script once per channel:

    python tools/make_campaign_analysis_pages.py /some/dir/k_lambda --campaign 2027-01 --note '...' \
        --sample 'signal sample (tagged Λ, no background), 100 000 events per beam energy'
    python tools/make_campaign_analysis_pages.py /some/dir/pi_n --campaign 2027-01 --slug-prefix pi-n- \
        --title-suffix ' (tagged neutron)' --sample '...' --only mc-dis reco-dis-all reco-dis-1d reco-dis-2d scattered-electron --skip lam

`--older-than` leaves out, in the sections marked `drop_stale`, the plots a later run did not
rewrite (their content is from old inputs).
Stdlib only. Re-run it after new analysis output arrives; it rewrites pages and plots.
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
from dataclasses import dataclass, field, replace
from datetime import datetime
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
ENERGIES = ["5x41", "9x100", "9x130", "9x275"]


@dataclass
class Section:
    title: str
    subdir: str = ""                 # folder below <analysis>/<energy>/
    name_prefix: str = ""            # keep only plots whose file name starts with this
    drop_stale: bool = False         # apply --older-than to this section
    skip: str = ""                   # regular expression: plots left out, by name
    energy: str = ""                 # show this energy only, outside the selector
    note: str = ""                   # text below the section title


@dataclass
class Page:
    slug: str                        # docs/campaign-<campaign>/<slug>.md
    title: str
    analysis: str                    # folder in the analysis output tree
    intro: str
    sections: list[Section] = field(default_factory=list)
    per_energy: bool = True          # False: one set of plots for all energies
    sample: str = "signal sample (K⁺Λ, no background), 100 000 events per beam energy"


# plots of the group analyses that repeat others (Cartesian components, angles) or hold one constant (neutron mass)
REPEATED = (r"^(pi0_)?(px|py|pz|p|phi|cos_theta|delta_phi_pi|theta_beam_mrad)(_raw)?(_mixed)?\.png|_vs_eta|^pz?_vs_|z_reference"
            r"|production_")
CONSTANT = r"|^mass(_raw)?(_mixed)?\.png"
# before the cuts a few Λ candidates with a failed decay point stretch these axes to 100 000 GeV² and 1.6 rad
FAILED_POINT = r"|^(pi0_)?minus_t\.png|_vs_minus_t|^E_vs_|^pt\.png|^theta_mrad\.png|^pi0_xL|mass_gaussian_fit"

PAGES = [
    Page("eg-kinematics", "Generator kinematics", "eg-kinematics",
         "Momenta and angles of the beam particles, the scattered electron, the kaon and the Λ "
         "in the event-generator files (before the afterburner). Script: `analysis/eg-kinematics`.",
         [Section("Beam electron", name_prefix="inc_e_"), Section("Beam proton", name_prefix="inc_p_"),
          Section("Scattered electron", name_prefix="scat_e_"), Section("Kaon", name_prefix="kaon_"),
          Section("Λ", name_prefix="lambda_")],
         sample="event-generator files, 10 000 000 events per beam energy (the campaign simulates the first 100 000)"),
    Page("eg-beams-compare", "Generator distributions by beam energy", "eg-beams-compare",
         "The same generator-level distribution overlaid for the four beam energies. "
         "Script: `analysis/eg-beams-compare`.",
         [Section("Distributions")], per_energy=False,
         sample="event-generator files, 10 000 000 events per beam energy (the campaign simulates the first 100 000)"),
    Page("mc-dis", "Generator DIS variables", "csv_mc_dis_analysis",
         "DIS and spectator variables stored by the event generator, read from the `mc_dis` CSV table. "
         "Script: `analysis/csv_mc_dis_analysis`.",
         [Section("Distributions")]),
    Page("mcpart-lambda", "Λ decays in the simulation", "csv_mcpart_lambda",
         "Λ kinematics, decay channels and decay points from the Geant4 particle record "
         "(`mcpart_lambda` CSV table). Every Λ of the record is plotted: the generated one of each event "
         "(`lam_is_first` = 1) and the secondary Λ made in the detector material, most of them below 10 GeV. "
         "Script: `analysis/csv_mcpart_lambda`.",
         [Section("Distributions")]),
    Page("acceptance", "Acceptance of the Λ decay products", "acceptance",
         "Where the proton and the π⁻ of Λ → p π⁻ leave hits, from the `acceptance_ppim*` CSV tables. "
         "The decays of secondary Λ made in the detector material are included (`lam_is_first` = 0 in "
         "`acceptance_ppim`). Script: `analysis/acceptance`.",
         [Section("Hits per detector", "plot_detector_acceptance"),
          Section("Proton hit positions", "plot_proton_hits"), Section("π⁻ hit positions", "plot_pion_hits")]),
    Page("acceptance-detectors", "Decay products by detector", "antonio_scripts",
         "Proton and π⁻ kinematics for the decay products seen in B0, the Roman Pots and LFHCAL, the decay "
         "vertex position, and reconstructed against true DIS variables. "
         "The decays of secondary Λ made in the detector material are included (`lam_is_first` = 0 in "
         "`acceptance_ppim`). Script: `analysis/antonio_scripts`.",
         [Section("Proton", "prot"), Section("π⁻", "pimin"), Section("Decay vertex", "vertex"),
          Section("Reconstructed against true DIS variables", "compare_reco")]),
    Page("reco-dis-all", "Reconstructed DIS table, every column", "csv_reco_dis_analysis",
         "One histogram per column of the `reco_dis` CSV table: the DIS variables of each reconstruction "
         "method, the scattered electron, the far-forward Λ and the truth columns. "
         "Script: `analysis/csv_reco_dis_analysis/reco_dis_all.py`.",
         [Section("Columns", "reco_dis_all", drop_stale=True)]),
    Page("reco-dis-1d", "Reconstructed DIS variables, 1D", "csv_reco_dis_analysis",
         "Distributions of the reconstructed DIS variables by method. "
         "Script: `analysis/csv_reco_dis_analysis/csv_reco_dis_analysis.py`.",
         [Section("Histograms", "csv_reco_dis_analysis/1d_histograms")]),
    Page("reco-dis-2d", "Reconstructed against true, 2D", "csv_reco_dis_analysis",
         "Reconstructed quantity against its true value. "
         "Script: `analysis/csv_reco_dis_analysis/csv_reco_dis_analysis.py`.",
         [Section("Correlations", "csv_reco_dis_analysis/2d_correlations")]),
    Page("scattered-electron", "Scattered electron", "csv_reco_dis_analysis",
         "Reconstructed scattered electron against the generated one. "
         "Script: `analysis/csv_reco_dis_analysis/scattered_electron.py`.",
         [Section("Plots", "scattered_electron")]),
    Page("t-analysis", "−t from the Λ", "csv_reco_dis_analysis",
         "−t computed from the generated and from the reconstructed far-forward Λ, against the true value. "
         "Script: `analysis/csv_reco_dis_analysis` (t analysis).",
         [Section("2D", "t_analysis/plots"),
          Section("1D", "t_analysis/plots_1d")]),
    Page("beam-t-error", "Beam direction and the −t error", "csv_reco_dis_analysis",
         "How the event-by-event beam proton direction changes −t. "
         "Script: `analysis/csv_reco_dis_analysis/beam_t_error.py`.",
         [Section("Summary", "beam_t_error"), Section("1D", "beam_t_error/plots_1d"),
          Section("2D", "beam_t_error/plots_2d")]),
    Page("multicalo-lambda", "Λ → n π⁰ in the ZDC", "multicalo-lambda",
         "Λ reconstructed from the neutral decay in the zero-degree calorimeter: spectra, efficiency, "
         "kinematic coverage and projected relative errors. Script: `analysis/multicalo-lambda` as it was "
         "before the refactoring into `analysis/kaon-lambda`, with the collection names of EICrecon 1.44.",
         [Section("Plots")]),
    Page("zdc-lambda", "Λ → n π⁰ in the far-forward calorimeters", "kaon-lambda",
         "EICrecon Λ candidates from a neutron and two photons in the zero-degree and B0 calorimeters, in the signal sample and in the 200 ns frames "
         "with machine background. Script: `analysis/kaon-lambda/run_reconstruction.py`.",
         [Section("Yield and purity after each cut, 9×275 GeV", "reconstruction/purity", energy="9x275",
                  note="The cuts were tuned at 9×275 GeV. With 30 000 events 0 candidates are left after all cuts at 9×100 GeV and 1 at 9×130 GeV, "
                       "so the plots with cuts are shown for 9×275 GeV only."), Section("Candidates", "reconstruction/raw", skip=REPEATED + FAILED_POINT),
          Section("Candidates after all cuts, 9×275 GeV", "reconstruction/post-cut", energy="9x275", skip=REPEATED + r"|^theta_mrad"), Section("Events with the decay products found", "detectors/combined"),
          Section("Generated Λ", "generator", skip=REPEATED + CONSTANT), Section("Background particles by source", "background_sources", skip="^lambda_mc_")]),
    Page("zdc-neutron", "Neutron in the zero-degree calorimeter", "pion-neutron",
         "EICrecon neutron candidates of the zero-degree calorimeter, in the signal sample and in the 200 ns frames with machine background. "
         "Script: `analysis/pion-neutron/run_reconstruction.py`.",
         [Section("Yield and purity after each cut", "reconstruction/purity", skip="_raw_mixed"), Section("Candidates", "reconstruction/raw", skip=REPEATED + CONSTANT),
          Section("Candidates after all cuts", "reconstruction/post-cut", skip=REPEATED + CONSTANT), Section("Events with a neutron found", "detectors/ZDC_HCal"),
          Section("Generated neutron", "generator", skip=REPEATED + CONSTANT), Section("Background particles by source", "background_sources")]),
]


def strip_energy(file_name: str, energy: str) -> str:
    """`q2_9x130GeV.png` -> `q2.png`, `spectrum_9x130_all.png` -> `spectrum_all.png`."""
    name = file_name.replace(f"_{energy}GeV", "")
    name = name.replace(f"_{energy}_", "_")
    name = re.sub(r"^\d\d_", "", name)              # reco_dis_all counts the filled columns, which differ by energy
    return name.replace(f"_{energy}.", ".")


BACKGROUND_SOURCES = {"2000": "synchrotron radiation", "3000": "electron beam-gas", "4000": "electron Coulomb scattering",
                      "5000": "electron Touschek scattering", "6000": "proton beam-gas"}


def plot_title(file_name: str) -> str:
    stem = Path(file_name).stem
    if stem.startswith("pdg_composition_"):
        return "particle types, " + BACKGROUND_SOURCES.get(stem[-4:], stem[-4:])
    stem = re.sub(r"^(plot_|hist_1d_|hist_)", "", stem)
    return stem.replace("_", " ")


def collect(source: Path, section: Section, energy: str | None, older_than: float | None, skip: str = "") -> dict[str, Path]:
    """Plot name on the website -> source file, for one section and one energy."""
    folder = (source / section.subdir).resolve()
    if not folder.is_dir():
        return {}
    plots: dict[str, Path] = {}
    for path in sorted(folder.glob("*.png")):
        if section.drop_stale and older_than is not None and path.stat().st_mtime < older_than:
            continue
        name = strip_energy(path.name, energy) if energy else path.name
        if (section.name_prefix and not name.startswith(section.name_prefix)) or (skip and re.search(skip, name)) or (section.skip and re.search(section.skip, name)):
            continue
        plots[name] = path
    return plots


def write_page(page: Page, analysis_root: Path, campaign: str, older_than: float | None, note: str = "", skip: str = "") -> tuple[int, list[str]]:
    public_base = f"/analysis/campaign-{campaign}/{page.slug}"
    public_dir = DOCS_DIR / "public" / "analysis" / f"campaign-{campaign}" / page.slug
    if public_dir.exists():
        shutil.rmtree(public_dir)
    warnings: list[str] = []
    copied = 0
    lines: list[str] = []
    energies = [e for e in ENERGIES if (analysis_root / page.analysis / e).is_dir()] if page.per_energy else []

    if page.per_energy:
        lines += ["<script setup>", "const sources = {"]
        lines += [f"  '{e.replace('x', '×')} GeV': '{public_base}/{e}/'," for e in energies]
        lines += ["}", "</script>", ""]
    lines += [f"# {page.title}", "", f"Campaign [{campaign}](./campaign-{campaign}.md), {page.sample}.", "", page.intro, ""]
    if note:
        lines += [f"> {note}", ""]
    if page.per_energy:
        lines += ["The selector switches the beam energy or shows two energies side by side.", "",
                  '<PlotCompareViewer :sources="sources" default-mode="9×130 GeV">', ""]

    for index, section in enumerate(page.sections):
        section_folder = f"{index + 1:02d}"          # keeps plots of different folders apart
        lines += [f"## {section.title}", ""]
        if section.note:
            lines += [section.note, ""]
        if section.energy or not page.per_energy:
            folder = f"{section.energy}/{section_folder}/" if section.energy else ""
            plots = collect(analysis_root / page.analysis / section.energy, section, section.energy or None, older_than, skip)
            for name, path in plots.items():
                target = public_dir / folder / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, target)
                copied += 1
                lines += [f"### {plot_title(name)}", "", f"![{plot_title(name)}]({public_base}/{folder}{name})", ""]
            continue
        per_energy = {e: collect(analysis_root / page.analysis / e, section, e, older_than, skip) for e in energies}
        # order of the energy with the most plots, then the names it does not have
        fullest = max(per_energy.values(), key=len, default={})
        names = list(fullest) + sorted(set().union(*map(set, per_energy.values())) - set(fullest))
        for name in names:
            missing = [e for e in energies if name not in per_energy[e]]
            if missing:
                warnings.append(f"{page.slug}: {name} missing at {', '.join(missing)}")
            for energy in energies:
                if name in per_energy[energy]:
                    target = public_dir / energy / section_folder / name
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(per_energy[energy][name], target)
                    copied += 1
            lines += ["<VerticalComparePlot", f'  plot-name="{section_folder}/{name}"',
                      f'  title="{plot_title(name)}"', "/>", ""]
        if not names:
            warnings.append(f"{page.slug}: section '{section.title}' has no plots")
    if page.per_energy:
        lines += ["</PlotCompareViewer>", ""]

    page_path = DOCS_DIR / f"campaign-{campaign}" / f"{page.slug}.md"
    page_path.parent.mkdir(parents=True, exist_ok=True)
    page_path.write_text("\n".join(lines), encoding="utf-8")
    return copied, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("analysis_root", type=Path, help="Copy of <campaign base_dir>/analysis.")
    parser.add_argument("--campaign", default="2026-12")
    parser.add_argument("--older-than", default=None,
                        help="Leave out plots last written before this local time, e.g. '2026-12-01 00:40'.")
    parser.add_argument("--note", default="", help="Notice below the introduction of every page.")
    parser.add_argument("--sample", help="Replaces the sample description of the pages made from simulated events.")
    parser.add_argument("--slug-prefix", default="", help="Before the page and plot folder names, e.g. 'pi-n-'.")
    parser.add_argument("--title-suffix", default="", help="After the page titles.")
    parser.add_argument("--skip", default="", help="Regular expression: plots left out, by name.")
    parser.add_argument("--only", nargs="*", help="Slugs of the pages to write; default all with analysis output.")
    args = parser.parse_args()
    older_than = datetime.strptime(args.older_than, "%Y-%m-%d %H:%M").timestamp() if args.older_than else None

    total = 0
    for page in PAGES:
        if (args.only and page.slug not in args.only) or not (args.analysis_root / page.analysis).is_dir():
            continue
        simulated = page.sample == Page.sample
        page = replace(page, slug=args.slug_prefix + page.slug, title=page.title + args.title_suffix,
                       sample=args.sample if args.sample and simulated else page.sample)
        copied, warnings = write_page(page, args.analysis_root, args.campaign, older_than, args.note, args.skip)
        total += copied
        print(f"[pages] {page.slug:24s} {copied:5d} plots")
        for warning in warnings:
            print(f"        WARNING {warning}", file=sys.stderr)
    print(f"[pages] {total} plots copied")
    return 0


if __name__ == "__main__":
    sys.exit(main())
