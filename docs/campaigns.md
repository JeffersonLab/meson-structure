# Simulation campaigns

This page documents the meson structure simulation campaigns.

> (!) For the list of files go to [DATA PAGE](data.md) 


## Campaign 2027-01

[Campaign 2027-01 Link](./campaign-2027-01/campaign-2027-01.md)

Overview:
- Generator v2.0.0 with weights that add up to the cross section; two channels: tagged Λ (kaon) and tagged neutron (pion).
- Energies: 5x41, 9x100, 10x100, 9x130, 9x275, 18x275 GeV; signal sample, 200 ns and 2 µs frames (no frames at 5x41),
  100,000 events each. Signal without background to 1 million events per channel at 5x41, 9x100, 9x130, 9x275.
- Charged Λ → p π⁻ reconstruction at every beam energy.
- [Pion](./structure-functions/pion-neutron.md) and [kaon](./structure-functions/kaon-lambda.md) structure functions.


## Campaign 2026-12

[Campaign 2026-12 Link](./campaign-2026-12/campaign-2026-12.md)

Overview:
- Machine background in time frames with reconstruction: per energy a signal sample, 200 ns frames
  (signal in a fixed bunch crossing) and 2 µs frames from the same 100,000 signal events,
  all through EICrecon and the CSV conversion.
- Custom image `eicdev/eic-full:2026-12`: epic 26.12.0 without the ZDC LYSO calorimeter,
  EICrecon 1.44.0 with the charged Λ → p π⁻ reconstruction.
- Energies: 5x41 (signal only), 9x100, 9x130, 9x275 GeV; 500 events per file, 200 files per sample.
- CSV tables from [eic2ai](https://github.com/sroai/eic2ai), stored as `*.csv.zip`.


## Campaign 2026-11

[Campaign 2026-11 Link](./campaign-2026-11/campaign-2026-11.md)

Overview:
- Streaming-readout study set: 40k K⁺Λ signal events per energy (first 500
  events of the first 80 files of 2026-07) simulated alone, then mixed after
  Geant4 by TimeframeBuilder into 2 µs frames, into 200 ns "found event" frames
  with the signal pinned at t = 0, plus 40k background-only 2 µs frames per
  energy under `background-only-2026-11`.
- Stops at EDM4hep: no reconstruction, no CSV.
- Energies 5x41 (signal only), 9x100, 9x130, 9x275; image `eic_xl:26.11-stable`.


## Campaign 2026-07

[Campaign 2026-07 Link](./campaign-2026-07/campaign-2026-07.md)

Overview:
- Introduces the new `9xN` energy scheme for the EIC early-science program:
  5x41, 9x100, 9x130, 9x275 GeV.
- Single-flavor production: one afterburned signal → DD4hep → EICrecon, with CSV
  tables from both the DD4hep and reco outputs (no `-official`/`-saveall`/
  `-background`/`-stv` split).
- 1000 events per file (~1000 files per energy).
- Uses the official cvmfs `eic_xl:26.06-stable` image.


## Campaign 2026-06

[Campaign 2026-06 Link](./campaign-2026-06/campaign-2026-06.md)

Overview:
- Runs the same afterburned signal through four parallel DD4hep variants for
  direct comparison: `-official` (default tracking volume), `-saveall` (all
  MCParticles), `-background` (official ePIC background-mixed), and `-stv`
  (new smart tracking volume, `Geant4TVEicParticleHandler`).
- Non-STV variants use the official cvmfs `eic_xl:nightly`; `-stv` uses
  `eicdev/eic-full:latest` (custom `smart-tracking-volume` npsim branch).
- Energies: 5x41, 10x100, 10x130, 18x275 GeV; 5000 events/job.


## Campaign 2026-05

[Campaign 2026-05 Link](./campaign-2026-05/campaign-2026-05.md)

Overview:
- First full production run after the
  [#1069](https://github.com/eic/epic/issues/1069) /
  [#1081](https://github.com/eic/epic/pull/1081) fixes.
- Produces both `dd4hep` (fixed tracking volume) and `dd4hep_saveall`
  (all MCParticles) flavors.
- EICrecon reconstruction is run on top of the `dd4hep_saveall` flavor.
- Energies: 5x41, 10x100, 10x130, 18x275 GeV; 5000 events/job.


## Campaign 2026-04

[Campaign 2026-04 Link](./campaign-2026-04/campaign-2026-04.md)

Overview:
- Investigation campaign (not a full production run): targets two Lambda
  MCParticle bugs ([eic/epic#1069](https://github.com/eic/epic/issues/1069),
  [eic/epic#1081](https://github.com/eic/epic/pull/1081#pullrequestreview-4143804432)).
- DD4hep + afterburner only; no reconstruction.
- Compares `saveall` (`--part.keepAllParticles=True`) with `longtv` (extended
  tracking volume).


## Campaign 2026-03

[Campaign 2026-03 Link](./campaign-2026-03/campaign-2026-03.md)

Overview: 
- Uses 2026-02 image - EIC software update
- Sets FF magnetic fields correctly
- Uses multiple forward calorimeters for lambda neutral channel identification
- On technical side: analysis automation


## Campaign 2025-10

[Campaign 2025-10 Link](./campaign-2025-10/campaign-2025-10.md)

Overview: 
- Uses 2025-10 image that should be feature freeze before preTDR
- On technical side: better script jobs automation


## Campaign 2025-08

> **Note:** Campaign 2025-08 data has been removed from disk. The commands below are kept for historical reference.

Original MC files located in

```bash
/w/eic-scshelf2104/users/singhav/EIC_mesonsf_generator/OUTPUTS/kaon_lambda_v2
```

### Overview

This campaign introduces the the new energy range 10x130 and increases the statistics to
10 million events for each energy range. 

1. 5x41 GeV
2. 10x100 GeV
2. 10x130 GeV
3. 18x275 GeV

### EG Analysis

Change directories in `full-sim-pipeline` as

```bash
SCRIPT="/home/romanov/meson-structure-work/meson-structure/analysis/eg-kinematics/eg-kinematics.py"
INPUT_DIR="/w/eic-scshelf2104/users/singhav/EIC_mesonsf_generator/OUTPUTS/kaon_lambda_v2"
OUTPUT_DIR="/home/romanov/meson-structure-work/meson-structure/docs/public/analysis/campaign-2025-08/eg-kinematics"
MAX_EVENTS=50000
```

run 

```bash
. /home/romanov/meson-structure-work/meson-structure/full-sim-pipeline/eg_analysis.sh
```

### Overview

This campaign introduces the the new energy range 10x130 and increases the statistics to
10 million events for each energy range. 

1. 5x41 GeV
2. 10x100 GeV
2. 10x130 GeV
3. 18x275 GeV

Each configuration has multiple files (indexed 001-200) with 5000 events per file.

```yaml
timestamp: '2025-06-04T12:05:06.867483'
input_file: /volatile/eic/romanov/meson-structure-2025-06/eg-hepmc/*.hepmc
container_image: /cvmfs/singularity.opensciencegrid.org/eicweb/eic_xl:nightly
```


## Campaign 2025-05

> **Note:** Campaign 2025-05 data has been removed from disk. The commands below are kept for historical reference.

### Overview

The Campaign 2025-05 run to make data current with EIC EPIC software updates. 

The campaign includes simulations with three beam energy configurations:

1. 5x41 GeV
2. 10x100 GeV
3. 18x275 GeV

Each configuration has multiple files (indexed 001-200) with 5000 events per file.

```yaml
timestamp: '2025-06-04T12:05:06.867483'
input_file: /volatile/eic/romanov/meson-structure-2025-06/eg-hepmc/*.hepmc
container_image: /cvmfs/singularity.opensciencegrid.org/eicweb/eic_xl:nightly
```

### Data Location

The campaign data is stored in the following locations (on JLab farm):

- HEPMC files:   
  `/volatile/eic/romanov/meson-structure-2025-03/eg-hepmc`
- reco info: 
  `/volatile/eic/romanov/meson-structure-2025-06/reco`


## Campaign 2025-03

> **Note:** Campaign 2025-03 data has been removed from disk. The commands below are kept for historical reference.

### Overview

The Campaign 2025-03 is focused on testing the new ZDC lambda reconstruction 
algorithm using the latest ePIC software. 
This campaign reuses meson-structure-2025-02, 
reusing some of the existing `hepmc` files while implementing improved reconstruction techniques.

### Processing Details

The campaign uses a processing pipeline that converts Monte Carlo event generator files 
to a format suitable for full detector simulation and reconstruction:

1. MCEG files are converted to HEPMC format (splitting large files into manageable chunks)
2. The HEPMC files are processed through the latest ePIC reconstruction software
3. Output files include both EDM4EIC format and histogram files

### Data Location

The campaign data is stored in the following locations:

- HEPMC files:   
  `/volatile/eic/romanov/meson-structure-2025-03/eg-hepmc`
  
   Note: These are linked from the previous campaign:
   
   `/volatile/eic/romanov/meson-structure-2025-02/eg-hepmc`
- Reconstruction output:  
  `/volatile/eic/romanov/meson-structure-2025-03/reco`



> For details on accessing the data, see the [Data](./data) page.