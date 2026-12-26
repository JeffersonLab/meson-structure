# Data
*(last update of 26 December 2026 — [campaign 2027-01](./campaign-2027-01/campaign-2027-01.md))*

## Latest campaign (2027-01)

Campaign [2027-01](./campaign-2027-01/campaign-2027-01.md) has two channels, the tagged Λ (`k_lambda`, kaon) and the tagged
neutron (`pi_n`, pion), from generator v2.0.0. Each channel has 100 000 events per beam energy in three samples, taken through
EICrecon and the CSV conversion, and a larger signal sample at four energies:

| sample | content | events per channel and energy | energies |
| --- | --- | ---: | --- |
| signal | signal events alone through Geant4, no background | 100 000 | 5x41, 9x100, 10x100, 9x130, 9x275, 18x275 |
| 200 ns frames | 20 bunch crossings, the signal in crossing 1, machine background | 100 000 | all but 5x41 |
| 2 µs frames | the signal on a random filled crossing, same background | 100 000 | all but 5x41 |
| larger signal sample | the next 900 000 signal events, no background, no CSV | 900 000 | 5x41, 9x100, 9x130, 9x275 |

> The events have weights. Every distribution needs them: `event_index.event_weight` in the CSV tables, `EventHeader.weight` in the
> ROOT files, the frame parameter `EventWeights` in time frames. See [Event weights](./campaign-2027-01/campaign-2027-01.md#event-weights).

On JLab ifarm, `<channel>` is `k_lambda` or `pi_n`, `<E>` the beam energy:

```bash
/work/eic3/users/romanov/meson-structure-2027-01
  afterburner/<channel>/<E>/      # all 10 million generated events, 1000 per file, crossing angle and beam effects
  dd4hep/<channel>/<E>/           # signal, Geant4: 200 files x 500 events (*.edm4hep.root)
  dd4hep-tfb200ns/<channel>/<E>/  # 200 ns frames: 200 files x 500 frames
  dd4hep-tfb2us/<channel>/<E>/    # 2 us frames: 200 files x 500 frames
  reco/<channel>/<E>/ reco-tfb200ns/<channel>/<E>/ reco-tfb2us/<channel>/<E>/    # EICrecon output (*.edm4eic.root)
  csv-reco/<channel>/<E>/ csv-tfb200ns/<channel>/<E>/ csv-tfb2us/<channel>/<E>/  # CSV tables, <stem>.<table>.csv.zip
  signal-ext/dd4hep/<channel>/<E>/  signal-ext/reco/<channel>/<E>/   # larger signal sample: 1800 files x 500 events
```

Sizes of the 100 000-event samples in GB, K-Λ / π-n:

| Energy | `dd4hep` | `reco` | `csv-reco` | `dd4hep-tfb200ns` | `reco-tfb200ns` | `csv-tfb200ns` | `dd4hep-tfb2us` | `reco-tfb2us` | `csv-tfb2us` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 5x41 | 31 / 30 | 38 / 39 | 14 / 14 | — | — | — | — | — | — |
| 9x100 | 81 / 72 | 76 / 69 | 53 / 45 | 133 / 124 | 128 / 121 | 136 / 127 | 556 / 548 | 550 / 543 | 339 / 357 |
| 10x100 | 85 / 76 | 79 / 71 | 55 / 48 | 137 / 128 | 131 / 123 | 128 / 125 | 561 / 552 | 553 / 546 | 354 / 352 |
| 9x130 | 88 / 78 | 82 / 73 | 58 / 48 | 140 / 129 | 133 / 124 | 122 / 116 | 563 / 554 | 553 / 544 | 250 / 243 |
| 9x275 | 73 / 74 | 68 / 62 | 44 / 37 | 126 / 127 | 122 / 117 | 144 / 151 | 561 / 561 | 561 / 556 | 597 / 611 |
| 18x275 | 110 / 111 | 89 / 84 | 66 / 58 | 112 / 113 | 93 / 87 | 79 / 73 | 135 / 135 | 120 / 116 | 84 / 114 |

Sizes of the larger signal sample in TB, K-Λ / π-n:

| Energy | `signal-ext/dd4hep` | `signal-ext/reco` |
| --- | ---: | ---: |
| 5x41 | 0.26 / 0.25 | 0.33 / 0.32 |
| 9x100 | 0.34 / 0.33 | 0.30 / 0.30 |
| 9x130 | 0.36 / 0.36 | 0.30 / 0.31 |
| 9x275 | 0.36 / 0.44 | 0.31 / 0.34 |

CSV tables per file: K-Λ has the 19 tables of campaign 2026-12, π-n the 8 tables that need no Λ. The 2 µs frames have no `mc_particles` table.

## Campaign 2026-12

Campaign [2026-12](https://jeffersonlab.github.io/meson-structure/campaign-2026-12/campaign-2026-12.html)
has 100 000 K⁺Λ events per energy (5x41, 9x100, 9x130,
9x275), each in three samples, all taken through EICrecon and the CSV
conversion:

| sample | content |
| --- | --- |
| signal | K⁺Λ events alone through Geant4, no background |
| 200 ns frames | 20 bunch crossings; the signal in crossing 1; machine background on the EIC bunch pattern |
| 2 µs frames | the signal on a random filled crossing; same background pools |

5x41 has the signal sample only: the background inputs for this energy do not
exist. Image `eicdev/eic-full:2026-12` (epic 26.12.0, geometry
`epic_craterlake_no_zdc_lyso`, EICrecon 1.44.0 with Λ → p π⁻
reconstruction); CSV tables written by [eic2ai](https://github.com/sroai/eic2ai).

On JLab ifarm:

```bash
/work/eic3/users/romanov/meson-structure-2026-12
  afterburner/<E>/        # generator events with crossing angle and beam effects
  dd4hep/<E>/             # signal, Geant4: 200 files x 500 events (*.edm4hep.root)
  dd4hep-tfb200ns/<E>/    # 200 ns frames: 200 files x 500 frames
  dd4hep-tfb2us/<E>/      # 2 us frames: 200 files x 500 frames
  reco/<E>/ reco-tfb200ns/<E>/ reco-tfb2us/<E>/    # EICrecon output (*.edm4eic.root)
  csv-reco/<E>/ csv-tfb200ns/<E>/ csv-tfb2us/<E>/  # CSV tables, one <stem>.<table>.csv.zip per table
  csv-unpacked/<E>/       # the per-event tables of csv-reco as plain *.csv
  pools/<E>/<source>/     # each background source alone through Geant4
```

Production is complete. Sizes on disk (200 files per energy and sample):

| Energy | `dd4hep` | `reco` | `csv-reco` | `dd4hep-tfb200ns` | `reco-tfb200ns` | `csv-tfb200ns` | `dd4hep-tfb2us` | `reco-tfb2us` | `csv-tfb2us` |
| ------ | -------: | -----: | ---------: | ----------------: | --------------: | -------------: | --------------: | ------------: | -----------: |
| 5x41   | 53 GB    | 44 GB  | 13 GB      | —                 | —               | —              | —               | —             | —            |
| 9x100  | 114 GB   | 97 GB  | 64 GB      | 166 GB            | 149 GB          | 147 GB         | 589 GB          | 569 GB        | 336 GB       |
| 9x130  | 136 GB   | 115 GB | 81 GB      | 187 GB            | 166 GB          | 144 GB         | 610 GB          | 585 GB        | 243 GB       |
| 9x275  | 111 GB   | 90 GB  | 56 GB      | 163 GB            | 143 GB          | 154 GB         | 597 GB          | 578 GB*       | 586 GB*      |

\* 199 of 200 files: EICrecon does not finish frame file
`msf_tfb2us_9x275_0060` (it stops at frame 182 above 40 GB of memory), so
that file has no reconstruction and no CSV.

CSV tables per file: 19 for the signal and 200 ns samples (`event_index`, `mc_dis`,
`mc_particles`, `mcpart_lambda`, `lambda_acceptance`, `acceptance_npi0`,
`acceptance_ppim`, `acceptance_ppim_prot_hits`, `acceptance_ppim_pimin_hits`,
`combinatorics_ppim`, `comb_candidates`, `comb_candidates_events`,
`trk_hits`, `cal_hits`, `calo_clusters`, `reco_particles`, `reco_dis`,
`reco_ff_lambda`, `reco_charged_lambda`); the 2 µs frames have the same
tables without `mc_particles`. Charged Λ → p π⁻ candidates exist only at
9x130; see the campaign page for the collection renames of EICrecon 1.44
that analysis code has to follow.

## Timeframe data (2026-11)

Campaign [2026-11](https://jeffersonlab.github.io/meson-structure/campaign-2026-11/campaign-2026-11.html)
is the streaming-readout study set: 40k K⁺Λ events per energy (9x100, 9x130,
9x275; 5x41 signal only) simulated alone through Geant4 and mixed after
Geant4 by TimeframeBuilder with the official ePIC background cocktails. It
stops at EDM4hep (no `reco`, no CSV). Image `eic_xl:26.11-stable`.

On JLab ifarm:

```bash
/work/eic3/users/romanov/meson-structure-2026-11
  dd4hep/<E>/           # signal only, 80 files x 500 events per energy (*.edm4hep.root)
  dd4hep-tfb2us/<E>/    # 2 us frames: one signal at a random crossing + background, 500 frames per file
  dd4hep-tfb200ns/<E>/  # 200 ns "found event" frames: signal pinned at t = 0 + background, 500 frames per file
  reco/<E>/ reco-tfb200ns/<E>/ reco-tfb2us/<E>/     # EICrecon 1.43.0 output of the three above (in production)
  csv-reco/<E>/ csv-tfb200ns/<E>/ csv-tfb2us/<E>/   # eic2ai CSV zips, one per role (in production)
  dd4hep-merger/<E>/    # control sample: merger-path 2 us frames (9x100, 9x275; 40 files)
/work/eic3/users/romanov/background-only-2026-11
  frames-2us/<E>/       # background-only 2 us frames, 80 files x 500 frames per energy
  reco-2us/<E>/ csv-2us/<E>/   # their EICrecon output and eic2ai CSV zips (in production)
  frames-2us-merger/<E>/       # control sample: merger-path background-only frames (9x100, 9x275; 40 files)
  pools/<E>/<source>/   # per-source Geant4 pools the frames are built from
```

Frame files carry the ePIC status offsets per background source (2000 SynRad,
3000 e-gas, 4000 Coulomb, 5000 Touschek, 6000 p-gas) and a `SubEventHeaders`
collection listing every sub-event with its time offset; see
[Backgrounds in ePIC simulation](./background.md).

Production finished 2026-11-05: 80 files × 500 events or frames per energy
in every dataset. Sizes per energy (9x100 / 9x130 / 9x275): signal 60 / 72 /
62 GB (5x41: 28 GB), 200 ns frames 87 / 99 / 89 GB, 2 µs frames 325 / 338 /
335 GB, background-only 2 µs frames 265 / 265 / 271 GB, pools 98 / 98 /
116 GB. EICrecon output (`reco/<E>`, `reco-tfb200ns/<E>`, `reco-tfb2us/<E>`,
`background-only-2026-11/reco-2us/<E>`) and eic2ai CSV zips (`csv-reco/<E>`,
`csv-tfb200ns/<E>`, `csv-tfb2us/<E>`, `background-only-2026-11/csv-2us/<E>`)
are in production (2026-11-05); a merger-path control sample (20,000 frames
at 9x100 and 9x275, `dd4hep-merger/<E>`, `frames-2us-merger/<E>`) is being
produced for the comparison of the two mixing methods. See the campaign page
for the details.

## Location (2026-07)
Campaign 2026-07 introduces the new `9xN` energy scheme (5x41, 9x100, 9x130,
9x275 GeV) for the EIC early-science program. 

> For machine-background-mixed data, see the
> [Machine background (2026-06)](#machine-background-2026-06) section below.

Reconstruction-based analyses can use `reco` / `csv_reco` directly.

On JLab ifarm:

```bash
/work/eic3/users/romanov/meson-structure-2026-07
```

XRootD: not exported from the new public door (see
[Accessing Data with XRootD](#accessing-data-with-xrootd)).


Subdirectories (per-energy dirs `5x41`, `9x100`, `9x130`, `9x275`; files named
`msf_ev1000_NNNN.*`) :

- `afterburner` — eg output with crossing-angle + beam effects
- `bg_merged`   — Afterburner + background merged
- `dd4hep`      — DD4hep full simulation (`*.edm4hep.root`; ~5.0 TB, ~1000 files/energy)
- `reco`        — EICrecon reconstruction of `dd4hep` (`*.edm4eic.root`; ~2.2 TB, ~1000 files/energy)
- `csv_dd4hep`  — acceptance / MC-truth CSVs from `dd4hep` (~21 GB)
- `csv_reco`    — reconstruction CSVs from `reco` (`*.mc_dis.csv`, `*.reco_dis.csv`, `*.mcpart_lambda.csv`, `*.reco_ff_lambda.csv`; ~1.2 GB)
- `eg-split`, `eg-hepmc`, `eg-original-2026-06` — event-generator inputs

1000 events per file (~1000 files per energy)

```bash
# on ifarm (not exported through XRootD, see below)
/work/eic/users/romanov/meson-structure-2026-07/eg-hepmc
/work/eic/users/romanov/meson-structure-2026-07/eg-original-2026-06
/work/eic/users/romanov/meson-structure-2026-07/eg-split
/work/eic/users/romanov/meson-structure-2026-07/afterburner
/work/eic/users/romanov/meson-structure-2026-07/bg_merged
/work/eic/users/romanov/meson-structure-2026-07/dd4hep
/work/eic/users/romanov/meson-structure-2026-07/reco
/work/eic/users/romanov/meson-structure-2026-07/csv_dd4hep
/work/eic/users/romanov/meson-structure-2026-07/csv_for_ai
/work/eic/users/romanov/meson-structure-2026-07/csv_reco
/work/eic/users/romanov/meson-structure-2026-07/analysis
/work/eic/users/romanov/meson-structure-2026-07/datasets-no-background
```

Per-energy `.root` counts / sizes:

| Energy | `dd4hep` (`.edm4hep.root`) | `reco` (`.edm4eic.root`) |
| ------ | ------------------------: | -----------------------: |
| 5x41   | 998 (647 GB)              | 998 (472 GB)             |
| 9x100  | 1000 (1.4 TB)             | 999 (718 GB)             |
| 9x130  | 1000 (1.7 TB)             | 1000 (421 GB)            |
| 9x275  | 1000 (1.4 TB)             | 1000 (630 GB)            |


## Machine background (2026-06)

Machine-background-mixed data comes from campaign
[2026-06](https://jeffersonlab.github.io/meson-structure/campaign-2026-06/campaign-2026-06.html),
where the afterburned signal is mixed with the official ePIC background cocktails
(`synrad`, `ebrems`, `ecoulomb`, `etouschek`) via `SignalBackgroundMerger` into
2 µs timeframes (one signal per frame), then run through npsim with status-offset
flags. See **[Backgrounds in ePIC simulation](./background.md)** for the full
mechanism.

> (!) The background datasets use the **old energy scheme** `10x100, 10x130,
> 18x275` (5x41 is skipped) and 5000 events per fil, named `k_lambda_{beam}_5000evt_NNNN.*`.

On JLab ifarm, under `/work/eic3/users/romanov/meson-structure-2026-06`:

- `bg_merged`             — `SignalBackgroundMerger` output (`*.bg.hepmc3.tree.root`; the merged input to npsim; ~5.0 TB, 200 files/energy)
- `dd4hep-background`     — DD4hep on the background-merged input (`*.edm4hep.root`; ~12 TB)
- `reco-background`       — EICrecon reconstruction of `dd4hep-background` (`*.edm4eic.root`; ~4.1 TB, partial)
- `csv_dd4hep-background` — acceptance / combinatorics CSVs from `dd4hep-background` (~9.1 GB)

Per-energy `.root` file counts (background):

| Energy | `bg_merged` | `dd4hep-background` | `reco-background` |
| ------ | ----------: | ------------------: | ----------------: |
| 10x100 | 200         | 133                 | 68                |
| 10x130 | 200         | 200                 | 43                |
| 18x275 | 200         | 200                 | 107               |


> Campaign 2026-06 also produced non-background flavors (`dd4hep-official`,
> `dd4hep-saveall`, `dd4hep-stv`, and their `reco`/`csv`) — see the
> [campaign 2026-06](https://jeffersonlab.github.io/meson-structure/campaign-2026-06/campaign-2026-06.html)
> page.


## Accessing Data with XRootD

> (!) `dtn-eic.jlab.org` is retired (it no longer resolves, checked 2026-10-14).
> The public JLab door is now `root://dtn2304.jlab.org:8443/` and it exports
> `/jlab-osdf-ro/eic/EPIC/{volatile,cache,work}` only — the user campaign
> directories under `/work/eic3/users/romanov` are **not** reachable through
> it. Use the ifarm paths above on the JLab farm, or ask for a copy. The
> `xrdfs`/`xrdcp` examples below are kept for the exported ePIC directories.
> The door needs an XRootD 5.9+ client (the `eic_xl` images have it).

**To browse the exported files** one can use `xrdfs` command:

```bash
xrdfs root://dtn2304.jlab.org:8443/
ls /jlab-osdf-ro/eic/EPIC/volatile/EVGEN/BACKGROUNDS
```

**To download** files: 

```bash
xrdcp root://dtn2304.jlab.org:8443//jlab-osdf-ro/eic/EPIC/volatile/EVGEN/BACKGROUNDS/BEAMGAS/electron/coulomb/EIC_ESR_Xsuite/dataprod_rel_1.0.1/10x275/10000Ahr/MachineRuntime50s/dataprod_rel_1.0.1_electron_coulomb_10x275_10000Ahr.hepmc3.tree.root ./
```

**To use directly in scripts**:

```python
# Both uproot and pyroot can work with links directly 
# if XRootD is installed in the system
import uproot
file = uproot.open("root://dtn2304.jlab.org:8443//jlab-osdf-ro/eic/EPIC/volatile/EVGEN/BACKGROUNDS/BEAMGAS/electron/coulomb/EIC_ESR_Xsuite/dataprod_rel_1.0.1/10x275/10000Ahr/MachineRuntime50s/dataprod_rel_1.0.1_electron_coulomb_10x275_10000Ahr.hepmc3.tree.root")
```
