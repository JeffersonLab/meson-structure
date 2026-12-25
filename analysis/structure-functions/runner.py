#!/usr/bin/env python3
"""Skim and extraction of one energy; results and figures of a channel with --summary. Runs inside the EIC container.

    python runner.py --channel pi_n --energy 9x130 --reco-dir RECO/pi_n/9x130 --outdir OUT/structure-functions/9x130
    python runner.py --summary --channel pi_n --outdir OUT/structure-functions       # after all energies

Large samples: skim in chunks with skim.slurm.sh and pass --skims 'DIR/*.root' in place of --reco-dir.
With --summary, --skims 'DIR1 DIR2' (skims in DIR/<energy>/*.root) adds the correction with the adjusted flux for k_lambda.
"""
import argparse, glob, os, shutil, subprocess, sys, tempfile
from pathlib import Path

here = Path(__file__).resolve().parent

def run(*argv):
    print("[runner]", " ".join(map(str, argv))[:400], flush=True)
    subprocess.run([str(a) for a in argv], check=True)

def build(name, where):
    flags = subprocess.check_output(["root-config", "--cflags", "--libs"], text=True).split()
    run("g++", "-O2", here / f"{name}.cxx", "-o", where / name, *flags)
    return where / name

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--channel", required=True, choices=["k_lambda", "pi_n"])
    ap.add_argument("--energy")
    ap.add_argument("--reco-dir", type=Path)
    ap.add_argument("--skims", help="glob of existing skims")
    ap.add_argument("--outdir", type=Path, required=True)
    ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--summary", action="store_true")
    a = ap.parse_args()
    a.outdir.mkdir(parents=True, exist_ok=True)
    if a.summary:
        extracts = a.outdir / "extract"; extracts.mkdir(exist_ok=True)
        for f in a.outdir.glob(f"*/{a.channel}_*.root"):
            if f.parent != extracts: shutil.copy(f, extracts / f.name)
        run(sys.executable, here / "results.py", a.channel, extracts, a.outdir / "results")
        if a.channel == "k_lambda" and a.skims:
            run(sys.executable, here / "flux_adjustment.py", extracts, a.outdir / "results", *a.skims.split())
        run(sys.executable, here / "figures.py", a.channel, extracts, a.outdir / "results", a.outdir / "figures")
        return
    with tempfile.TemporaryDirectory(dir=a.outdir) as tmp:   # farm nodes do not execute programs from /tmp
        tmp = Path(tmp)
        if a.skims: skims = sorted(glob.glob(a.skims))
        else:
            files = sorted(a.reco_dir.glob("*.edm4eic.root"))
            if not files: sys.exit(f"no *.edm4eic.root in {a.reco_dir}")
            skims = [a.outdir / f"skim_{a.channel}_{a.energy}.root"]
            run(build("skim", tmp), a.channel, a.energy, skims[0], a.threads, *files)
        run(build("extract", tmp), a.channel, a.energy, here / "f2-tables", a.outdir / f"{a.channel}_{a.energy}.root", a.threads, *skims)

if __name__ == "__main__":
    main()
