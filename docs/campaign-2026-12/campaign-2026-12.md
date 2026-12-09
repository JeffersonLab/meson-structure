# Campaign 2026-12

This page documents the 2026-12 meson structure simulation campaign.

> Production is complete (2026-12-03). One 2 µs frame file at 9x275 has no reconstruction; see [Status](#status).


## Overview

The December 2026 campaign repeats the time-frame samples of campaign
[2026-11](../campaign-2026-11/campaign-2026-11.md) (**machine background in time frames**) with more
events and takes them through reconstruction and CSV conversion. It moves to EICrecon 1.44 with the
charged Λ → p π⁻ reconstruction. Per beam energy it produces three samples
from the same 100 000 signal events:

| sample | directory suffix | content |
| --- | --- | --- |
| signal | (none) | K⁺Λ events alone through Geant4, no background |
| 200 ns frames | `-tfb200ns` | 20 bunch crossings (203 ns); the signal sits in crossing 1 at 15.23 ns; machine background on the EIC bunch pattern |
| 2 µs frames | `-tfb2us` | 2 µs frames; the signal sits on a random filled crossing; same background pools |

Every sample goes through EICrecon and the CSV conversion.

Energy ranges:

1. 5x41 GeV (signal only: the background inputs for this energy do not exist)
2. 9x100 GeV
3. 9x130 GeV
4. 9x275 GeV

Statistics:

- Signal: the first 100 generator files of campaign [2026-07](../campaign-2026-07/campaign-2026-07.md)
  (1000 events each), afterburned with a random seed per file.
- **500 events (or frames) per file, 200 files per energy and sample**, 100 000 events per energy.

Machine background: synchrotron radiation, electron beam-gas (bremsstrahlung, Coulomb, Touschek) and
hadron beam-gas, from the 10 GeV × N cocktails (gold coating 10 µm) of the ePIC background group. Each
source is simulated alone into a pool; the TimeframeBuilder draws from the pools.


## Status

Files of 200 on disk, checked 2026-12-09:

| sample | energy | Geant4 | EICrecon | CSV |
| --- | --- | ---: | ---: | ---: |
| signal | 5x41, 9x100, 9x130, 9x275 | 200 | 200 | 200 |
| 200 ns frames | 9x100, 9x130, 9x275 | 200 | 200 | 200 |
| 2 µs frames | 9x100, 9x130 | 200 | 200 | 200 |
| 2 µs frames | 9x275 | 200 | 199 | 199 |

EICrecon does not finish 2 µs frame file `msf_tfb2us_9x275_0060`: at frame 182 of 500 an ONNX
algorithm runs past the 180 s worker timeout and, without the timeout, past 40 GB of memory. The
file is kept as a reproducer of that EICrecon issue; the partial output is in
`reco-tfb2us/9x275/accepted-missing/`.


## Software stack

Custom image `eicdev/eic-full:2026-12` (recipe:
[JeffersonLab/eicdev-containers](https://github.com/JeffersonLab/eicdev-containers)):

```
/work/eic3/users/romanov/eicdev-eic-full-2026-12.sif
```

| component | version | what it brings |
| --- | --- | --- |
| geometry | epic 26.12.0, `epic_craterlake_no_zdc_lyso_<beams>.xml` | no ZDC LYSO crystal calorimeter, in simulation and reconstruction |
| reconstruction | EICrecon 1.44.0 | Λ → p π⁻ reconstruction, relaxed Λ cuts and ranking, B0 triplet seeding, ZDC n/γ parameters |
| afterburner | main + PR 42 | random seed per file; interaction point in the same crossing frame as the beams |
| TimeframeBuilder | branch `fixed-time-offset-bunch-pattern` | EIC bunch pattern with the abort gap; signal pinned to a crossing; beam background at crossing time + z/c |
| ROOT | 6.40.04 | |
| CSV converter | [eic2ai](https://github.com/sroai/eic2ai) | writes `<stem>.<table>.csv.zip` |


## Changes for analysis code

EICrecon 1.44 renames collections that older analysis scripts read:

| before | in this campaign |
| --- | --- |
| `ReconstructedLambdas` | `ReconstructedLambdaCandidates` (decay products in `ReconstructedLambdaCandidateDecayProductsCM`) |
| `MCBeamElectrons_objIdx`, `MCBeamProtons_objIdx` | gone; `MCBeamElectrons` and `MCBeamHadrons` are full collections. In `MCParticles` index 0 is the beam proton, index 1 the beam electron |
| `InclusiveKinematicsTruth.x` … | `InclusiveKinematicsTruth` is a subset collection; the values are in `InclusiveKinematicsTruthBare` |
| (new) | `ReconstructedChargedLambdas`, `ReconstructedTruthSeededChargedLambdas`: Λ → p π⁻ candidates |

CSV tables:

- Tables are stored only as `<stem>.<table>.csv.zip`. `analysis/unpack_csv.py` extracts the per-event
  tables to plain `*.csv` for the analysis scripts.
- New table `reco_charged_lambda`: one row per Λ → p π⁻ candidate with the proton and the π⁻
  ([column list](https://sroai.github.io/ai-epic-background/csv-schema)).
- `reco_ff_lambda` holds the ZDC Λ → n π⁰ candidates of `ReconstructedLambdaCandidates`.

**Charged Λ candidates exist only at 9x130.** Rows per 100 000 signal events:

| energy | `reco_ff_lambda` (ZDC, n π⁰) | `reco_charged_lambda` (p π⁻) |
| --- | ---: | ---: |
| 5x41 | 7 297 | 0 |
| 9x100 | 1 601 | 0 |
| 9x130 | 1 611 | 17 208 (8 262 of them truth-seeded) |
| 9x275 | 2 595 | 0 |

At 5x41 and 9x275 the EICrecon output itself has no charged Λ and no off-momentum detector particles
(`ForwardOffMRecParticles`), while Roman Pot particles exist. The off-momentum transport matrix in
EICrecon is defined for 130 GeV only.

ROOT 6.40 of this image rejects a non-boolean `Filter` expression used by RAD v1.0.0;
`analysis/gary_scripts` therefore runs in `eic_xl:26.06-stable` (ROOT 6.38).


## Data layout (ifarm)

Base directory:

```bash
/work/eic3/users/romanov/meson-structure-2026-12
```

Subdirectories (per-energy dirs `5x41`, `9x100`, `9x130`, `9x275`):

- `afterburner`       — generator events with crossing angle and beam effects (`*.hepmc3.tree.root`)
- `pools/<energy>/<source>` — each background source alone through Geant4 (81–94 GB per energy)
- `dd4hep`            — signal, Geant4 (`msf_<energy>_1000evt_NNNN.cNNNN.edm4hep.root`)
- `dd4hep-tfb200ns`   — 200 ns frames (`msf_tfb200ns_<energy>_NNNN.edm4hep.root`)
- `dd4hep-tfb2us`     — 2 µs frames
- `reco`, `reco-tfb200ns`, `reco-tfb2us` — EICrecon output (`*.edm4eic.root`)
- `csv-reco`, `csv-tfb200ns`, `csv-tfb2us` — CSV tables, 19 tables per file
- `csv-unpacked`      — the per-event tables of `csv-reco` as plain `*.csv`
- `analysis`          — analysis outputs

The generator inputs are those of campaign 2026-07:
`/work/eic3/users/romanov/meson-structure-2026-07/eg-hepmc/<energy>-priority`.

Sizes on disk (200 files each unless noted; checked 2026-12-09):

| Energy | `dd4hep` | `reco` | `csv-reco` | `dd4hep-tfb200ns` | `reco-tfb200ns` | `csv-tfb200ns` | `dd4hep-tfb2us` | `reco-tfb2us` | `csv-tfb2us` |
| ------ | -------: | -----: | ---------: | ----------------: | --------------: | -------------: | --------------: | ------------: | -----------: |
| 5x41   | 53 GB    | 44 GB  | 13 GB      | —                 | —               | —              | —               | —             | —            |
| 9x100  | 114 GB   | 97 GB  | 64 GB      | 166 GB            | 149 GB          | 147 GB         | 589 GB          | 569 GB        | 336 GB       |
| 9x130  | 136 GB   | 115 GB | 81 GB      | 187 GB            | 166 GB          | 144 GB         | 610 GB          | 585 GB        | 243 GB       |
| 9x275  | 111 GB   | 90 GB  | 56 GB      | 163 GB            | 143 GB          | 154 GB         | 597 GB          | 578 GB (199)  | 586 GB (199) |

CSV tables per file: `event_index`, `mc_dis`, `mc_particles`, `mcpart_lambda`, `lambda_acceptance`,
`acceptance_npi0`, `acceptance_ppim`, `acceptance_ppim_prot_hits`, `acceptance_ppim_pimin_hits`,
`combinatorics_ppim`, `comb_candidates`, `comb_candidates_events`, `trk_hits`, `cal_hits`,
`calo_clusters`, `reco_particles`, `reco_dis`, `reco_ff_lambda`, `reco_charged_lambda`. The 2 µs frames
have 18: the same without `mc_particles`.


## Pipeline config

The campaign is driven by `configs/config-msf-26-12.yaml` of
[JeffersonLab/msf-simulation-pipeline](https://github.com/JeffersonLab/msf-simulation-pipeline)
(the `simulation-pipeline` submodule of this repository). Stages:

```
afterburner      beam effects on the generator events         -> afterburner/<E>
npsim            K+ Lambda signal alone through Geant4        -> dd4hep/<E>
npsim_bgsource   each background source alone through Geant4  -> pools/<E>/<source>
tfb_200ns        20-crossing frames, signal in crossing 1     -> dd4hep-tfb200ns/<E>
tfb_2us          2 us frames, signal on a random crossing     -> dd4hep-tfb2us/<E>
eicrecon, csv    on the signal and on both frame flavours
```

Bunch pattern of the frames: 1260 crossings per revolution, the last 100 empty (abort gap), every
crossing outside the gap filled.


## Analyses

Run on the signal sample of all four energies with `analysis/run.py -c analysis/analysis-2026-12.yaml`:

| page | input | script |
| --- | --- | --- |
| [Generator kinematics](./eg-kinematics.md) | generator files | `eg-kinematics` |
| [Generator distributions by beam energy](./eg-beams-compare.md) | generator files | `eg-beams-compare` |
| [Generator DIS variables](./mc-dis.md) | `mc_dis` | `csv_mc_dis_analysis` |
| [Λ decays in the simulation](./mcpart-lambda.md) | `mcpart_lambda` | `csv_mcpart_lambda` |
| [Acceptance of the Λ decay products](./acceptance.md) | `acceptance_ppim*` | `acceptance` |
| [Decay products by detector](./acceptance-detectors.md) | acceptance tables, `reco_dis` | `antonio_scripts` |
| [Reconstructed DIS table, every column](./reco-dis-all.md) | `reco_dis` | `csv_reco_dis_analysis` |
| [Reconstructed DIS variables, 1D](./reco-dis-1d.md) | `reco_dis` | `csv_reco_dis_analysis` |
| [Reconstructed against true, 2D](./reco-dis-2d.md) | `reco_dis` | `csv_reco_dis_analysis` |
| [Scattered electron](./scattered-electron.md) | `reco_dis` | `csv_reco_dis_analysis` |
| [−t from the Λ](./t-analysis.md) | `reco_dis` | `csv_reco_dis_analysis` |
| [Beam direction and the −t error](./beam-t-error.md) | `reco_dis` | `csv_reco_dis_analysis` |
| [Λ → n π⁰ in the ZDC](./multicalo-lambda.md) | EICrecon files | `multicalo-lambda` (replaced by `kaon-lambda` in the repository) |

Not on the website yet: `edm4hep_lambda` and `gary_scripts` (batch jobs submitted, waiting in the farm
queue). No analysis has been run on the frame samples.

The pages are written by `tools/make_campaign_analysis_pages.py` from the `analysis` directory.
