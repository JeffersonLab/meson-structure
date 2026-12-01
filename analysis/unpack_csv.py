#!/usr/bin/env python3
"""Unpack the analysis tables of a campaign from `*.csv.zip` to plain `*.csv`.

The 2026-12 CSV conversion keeps only `<stem>.<table>.csv.zip`; the analysis
runners glob `*.<table>.csv`. This script extracts the small per-event tables
(not the hit tables) into a separate directory that the campaign config points
`csv_reco_dir` / `csv_dd4hep_dir` at.

    python analysis/unpack_csv.py <csv-reco>/9x130 <csv-unpacked>/9x130

Files already unpacked (same size as the zip member) are skipped, so the
script can be re-run while a campaign is still converting. Stdlib only.
"""
from __future__ import annotations

import argparse
import shutil
import sys
import zipfile
from pathlib import Path

DEFAULT_TABLES = [
    "mc_dis", "reco_dis", "mcpart_lambda", "reco_ff_lambda", "reco_charged_lambda", "lambda_acceptance",
    "acceptance_npi0", "acceptance_ppim", "acceptance_ppim_pimin_hits", "acceptance_ppim_prot_hits",
]


def unpack_table(source_dir: Path, target_dir: Path, table: str) -> tuple[int, int]:
    extracted = skipped = 0
    for zip_path in sorted(source_dir.glob(f"*.{table}.csv.zip")):
        target = target_dir / zip_path.name[: -len(".zip")]
        with zipfile.ZipFile(zip_path) as archive:
            members = [m for m in archive.infolist() if m.filename.endswith(".csv")]
            if len(members) != 1:
                print(f"[unpack] {zip_path.name}: expected one csv inside, found {len(members)}", file=sys.stderr)
                continue
            member = members[0]
            if target.is_file() and target.stat().st_size == member.file_size:
                skipped += 1
                continue
            temporary = target.with_suffix(".csv.part")
            with archive.open(member) as source, open(temporary, "wb") as sink:
                shutil.copyfileobj(source, sink, length=4 * 1024 * 1024)
            temporary.rename(target)
            extracted += 1
    return extracted, skipped


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("source_dir", type=Path, help="Directory with <stem>.<table>.csv.zip files.")
    parser.add_argument("target_dir", type=Path, help="Directory for the plain <stem>.<table>.csv files.")
    parser.add_argument("--tables", default=",".join(DEFAULT_TABLES), help="Comma-separated table names.")
    args = parser.parse_args()

    args.target_dir.mkdir(parents=True, exist_ok=True)
    for table in [name.strip() for name in args.tables.split(",") if name.strip()]:
        extracted, skipped = unpack_table(args.source_dir, args.target_dir, table)
        print(f"[unpack] {table:30s} extracted {extracted:4d}, already there {skipped:4d}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
