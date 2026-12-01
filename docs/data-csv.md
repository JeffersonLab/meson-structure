# CSV Data

We provide the relevant part `*.EDM4EIC.root` data converted to the CSV format 

- The CVS files are located in `csv` folder in the campaign directory. See [DATA ACCESS](data)
- File names start the same as source `edm4eic.root` file and correspond to each other. E.g. `msf_ev1000_0001.*`
- We also provide .csv.zip - zipped versions. Pandas can work with such files out of the box
- Access to the CSV and .csv.zip files is the same. See [DATA ACCESS](data) page
- CSV table names are embedded in extension before `.csv` , 
  e.g. `*.mc_dis.csv`, `*.mcpart_lambda.csv`
- Column names are listed in the first line of the file (standard for CSV)

Example file names: 

```bash
# Original file
msf_ev1000_0001.edm4eic.root

# Related CSV-s
msf_ev1000_0001.mc_dis.csv
msf_ev1000_0001.mcpart_lambda.csv
msf_ev1000_0001.reco_particles.csv
```

All scripts that make EDM4HEP to CSV conversion are located at 
[csv_convert](https://github.com/JeffersonLab/meson-structure/tree/main/csv_convert) dir.

## Column vocabulary (since 2026-09-30)

Every column is `<prefix>_<quantity>` from one vocabulary shared by all tables. The prefix names the
object (`lam`, `prot`, `pimin`, `neut`, `pizero`, `gamone`, `gamtwo`, `elec`, `rec`, `hit`, `prt`, ...), the
quantity is one of: `index`, `pdg`, `gen_status`, `sim_status`, `mass`, `energy`, `charge`, `mom_x/y/z`,
`vtx_time`, `vtx_pos_x/y/z`, `end_pos_x/y/z`, `n_parents`, `n_daughters`, `ref_pos_x/y/z`, `pid_goodness`,
`type`, `n_clusters`, ..., `cov_*`, `pos_x/y/z`, `edep`, `time`, `path_length`, `collection`. The event
index is `evt` in every table.

Files converted before 2026-09-30 carry the older names (`event`, `lam_id`, `lam_gen`, `lam_px`, `lam_vx`,
`lam_epx`, `lam_time`, `lam_nd`, `lam_np`, `elec_px`, `id`, `px`, `x`, `eDep`, ...). The table that maps
them lives in `simulation-pipeline/eic2ai/column_renames.py`; load an older file with
`df.rename(columns=column_renames.OLD_TO_NEW["mcpart_lambda"])`. Rows never changed.

## Table definitions
 
For analyzing data, we can work with multiple CSV files that contain related information.
The files are linked relationally. The first columns of a CSV table is always 
a primary key (e.g. event number). Or a composite key (e.g. event number + particle index). 
For example, all data related to e.g. `k_lambda_5x41_5000evt_001.*` 
will refer the same events. 

```mermaid
erDiagram
    MC_Events {
        int event_id PK "Event Number"
        float xBj "True x"
        float Q2 "True Q2"
        float etc "True values"
    }
    Reconstructed_Events {
        int event_id PK "Event Number"
        float xBj "Reconstructed x"
        float Q2 "Reconstructed Q2"
        float etc "Reconstructed values"
    }
    Lambda_Decays {
        int event_id FK "Event Number"
        int lambda_id PK "Lambda Number"
        float info "Lambda reco data"
    }

    MC_Events ||--|| Reconstructed_Events : "links to"
    MC_Events ||--o{ Lambda_Decays : "links to"
```
These CSV files are essentially **database tables**, 
and understanding this relationship helps us organize and analyze data more effectively.

With python and pandas it is easy to organize them joined tables like 
`MCvsReconstructed events`

### mc_dis

- Files: `*.mc_dis.csv`
- Conversion script: [csv_convert/csv_mc_dis.cxx](https://github.com/JeffersonLab/meson-structure/blob/main/csv_convert/csv_mc_dis.cxx)

True event level values that come from the event generator.
`evt` - evnet id in file, the rest of the names correspond to table: 
[mc-variables](mc-variables)

Columns: 

```
evt
alphas
mx2
nu
p_rt
pdrest
pperps
pperpz
q2
s_e,s_q
tempvar
tprime
tspectator
twopdotk
twopdotq
w
x_d
xbj
y_d
yplus
```

### reco_dis

- Files: `*.reco_dis.csv`
- Conversion script: [csv_convert/csv_reco_dis.cxx](https://github.com/JeffersonLab/meson-structure/blob/main/csv_convert/csv_reco_dis.cxx)

Reconstructed (and true MC) event kinematic parameters including the reconstructed scattered electron information, beam particles, Lambda particles, and various t-value calculations. 

EICRecon provides several algorithms calculating the DIS kinematics. 
We save them all to CSV. E.g. `jb_q2` corresponds to Q2 obtained by Jacquet-Blondel method
and `electron_q2` corresponds to scattered electron method. 

#### DIS Kinematics Columns

Prefixes - EDM4EIC Collection name: 

1. `da`       - "InclusiveKinematicsDA"
2. `esigma`   - "InclusiveKinematicsESigma"
3. `electron` - "InclusiveKinematicsElectron"
4. `jb`       - "InclusiveKinematicsJB"
5. `ml`       - "InclusiveKinematicsML"
6. `sigma`    - "InclusiveKinematicsSigma"
7. `mc`       - True MC values from event parameters

For each kinematic method (da, esigma, electron, jb, ml, sigma, mc), variables are saved like: 

1. `{}_x`  - Bjorken x
2. `{}_q2` - Q² [GeV²]
3. `{}_y`  - Inelasticity y
4. `{}_nu` - Energy transfer ν [GeV]
5. `{}_w`  - Invariant mass W [GeV]

#### T-value Columns

The script calculates several t-values (momentum transfer squared) using different beam configurations:

1. `mc_true_t` - True t-value from MC event parameters (dis_tspectator)
2. `mc_lam_tb_t` - t calculated using MC Lambda and **true beam** proton
3. `mc_lam_exp_t` - t calculated using MC Lambda and **experimental beam** proton
4. `ff_lam_tb_t` - t calculated using far-forward reconstructed Lambda and **true beam**
5. `ff_lam_exp_t` - t calculated using far-forward reconstructed Lambda and **experimental beam**

**Important Physics Note**: 
- **True beam** uses the actual MC beam proton momentum from the simulation
- **Experimental beam** approximates what we would know in a real experiment:
  - Detects the beam mode (41, 100, 130, or 275 GeV) from the true momentum
  - Applies crossing angles: 25 mrad horizontal, 100 μrad vertical
  - This mimics experimental conditions where we don't know the exact beam momentum

#### Scattered Electron Columns

For the reconstructed scattered electron (from the Electron method):

1.  `elec_index`              - Particle index in ReconstructedParticles collection
2.  `elec_energy`          - Total energy [GeV]
3.  `elec_mom_x`              - Momentum x-component [GeV/c]
4.  `elec_mom_y`              - Momentum y-component [GeV/c]
5.  `elec_mom_z`              - Momentum z-component [GeV/c]
6.  `elec_ref_pos_x`           - Reference point x-coordinate
7.  `elec_ref_pos_y`           - Reference point y-coordinate
8.  `elec_ref_pos_z`           - Reference point z-coordinate
9.  `elec_pid_goodness`    - Particle ID quality metric
10. `elec_type`            - Reconstruction type flag
11. `elec_n_clusters`      - Number of associated clusters
12. `elec_n_tracks`        - Number of associated tracks
13. `elec_n_particles`     - Number of daughter particles
14. `elec_n_particle_ids`  - Number of particle ID objects

#### MC Scattered Electron Momentum

1. `mc_elec_mom_x` - MC truth scattered electron px [GeV/c]
2. `mc_elec_mom_y` - MC truth scattered electron py [GeV/c]
3. `mc_elec_mom_z` - MC truth scattered electron pz [GeV/c]

#### Lambda Momentum Columns

MC truth Lambda:
1. `mc_lam_mom_x` - MC Lambda px [GeV/c]
2. `mc_lam_mom_y` - MC Lambda py [GeV/c]
3. `mc_lam_mom_z` - MC Lambda pz [GeV/c]

Far-forward reconstructed Lambda:
1. `ff_lam_mom_x` - Far-forward Lambda px [GeV/c]
2. `ff_lam_mom_y` - Far-forward Lambda py [GeV/c]
3. `ff_lam_mom_z` - Far-forward Lambda pz [GeV/c]

#### Beam Particle Momentum Columns

MC beam proton:
1. `mc_beam_prot_mom_x` - Beam proton px [GeV/c]
2. `mc_beam_prot_mom_y` - Beam proton py [GeV/c]
3. `mc_beam_prot_mom_z` - Beam proton pz [GeV/c]

MC beam electron:
1. `mc_beam_elec_mom_x` - Beam electron px [GeV/c]
2. `mc_beam_elec_mom_y` - Beam electron py [GeV/c]
3. `mc_beam_elec_mom_z` - Beam electron pz [GeV/c]

`evt` is the first column = event number. 

So the complete column list is:

```
evt,
da_x,da_q2,da_y,da_nu,da_w,
esigma_x,esigma_q2,esigma_y,esigma_nu,esigma_w,
electron_x,electron_q2,electron_y,electron_nu,electron_w,
jb_x,jb_q2,jb_y,jb_nu,jb_w,
ml_x,ml_q2,ml_y,ml_nu,ml_w,
sigma_x,sigma_q2,sigma_y,sigma_nu,sigma_w,
mc_x,mc_q2,mc_y,mc_nu,mc_w,
mc_true_t,mc_lam_tb_t,mc_lam_exp_t,ff_lam_tb_t,ff_lam_exp_t,
elec_index,elec_energy,elec_mom_x,elec_mom_y,elec_mom_z,elec_ref_pos_x,elec_ref_pos_y,elec_ref_pos_z,elec_pid_goodness,elec_type,elec_n_clusters,elec_n_tracks,elec_n_particles,elec_n_particle_ids,
mc_elec_mom_x,mc_elec_mom_y,mc_elec_mom_z,
mc_lam_mom_x,mc_lam_mom_y,mc_lam_mom_z,
ff_lam_mom_x,ff_lam_mom_y,ff_lam_mom_z,
mc_beam_prot_mom_x,mc_beam_prot_mom_y,mc_beam_prot_mom_z,
mc_beam_elec_mom_x,mc_beam_elec_mom_y,mc_beam_elec_mom_z
```

Notes:

- The electron particle information is only available when the Electron method successfully reconstructs the scattered electron
- If particles are not found/reconstructed, their columns will contain null values
- T-values are calculated as t = (p1 - p2)² using 4-vectors
- The experimental beam approximation is crucial for understanding systematic uncertainties in real experiments


### mcpart_lambda

- Files: `*.mcpart_lambda.csv`
- Conversion script: [csv_convert/csv_mcpart_lambda.cxx](https://github.com/JeffersonLab/meson-structure/blob/main/csv_convert/csv_mcpart_lambda.cxx)

Full MC particles information for a lambda decays chain by using `MCParticles` EDM4EIC table. 
MCParticles has relations like daughters and parents. Those relations are 
flattened by lambda decay. 
The columns represent possible lambda decays are grouped by particles: 

Prefixes (each has the same parameters after)

1. `lam` - Λ 
2. `prot` - p (if pπ- decay or nulls)
3. `pimin` - π- (if pπ- decay or nulls)
4. `neut` - Neutron (if n π0 decay)
5. `pizero` - pi0 - (if n π0 decay)
6. `gamone` - γ one from π0 decay (if pi0 decays)
7. `gamtwo` - γ two from π0 decay (if pi0 decays)

For each particle prefix, the next columns are saved: 

1.  `{0}_index`     -   id - particle index in MCParticles table
2.  `{0}_pdg`    -   pdg - particle PDG
3.  `{0}_gen_status`    -   gen - Generator Status (1 stable... probably)
4.  `{0}_sim_status`    -   sim - Simulation Status (by Geant4)
5.  `{0}_mom_x`     -   px - Momentum
6.  `{0}_mom_y`     -   py
7.  `{0}_mom_z`     -   pz
8.  `{0}_vtx_pos_x`     -   vx - Origin vertex information
9.  `{0}_vtx_pos_y`     -   vy
10. `{0}_vtx_pos_z`     -   vz
11. `{0}_end_pos_x`    -   epx - End Point (decay, or out of detector)
12. `{0}_end_pos_y`    -   epy
13. `{0}_end_pos_z`    -   epz
14. `{0}_vtx_time`   -   time - Time of origin
15. `{0}_n_daughters`     -   nd - Number of daughters
16. `{0}_n_parents`     -   np - Number of parents

In addition to the particle blocks, each row starts with two **event/decay** columns:

1. `evt`          — event number (primary key).
2. `lam_is_first`   — `1` if this Λ is the first Λ encountered in the event (the generated
   spectator Λ), else `0`. One row per Λ is written, so files can contain multiple rows
   per event if more than one Λ appears.
3. `lam_decay`      — decay-channel code (see table below). This is the **shared decay code**
   used by all three Λ CSVs (`mcpart_lambda`, `acceptance_npi0`, `acceptance_ppim`).

| Code | Meaning                          | Daughter rule                 |
|:----:|----------------------------------|-------------------------------|
|  0   | Not decayed                      | `daughters.size() == 0`       |
|  1   | Λ → p π⁻                         | 2 daughters: PDG 2212 + PDG -211   |
|  2   | Λ → n π⁰                         | 2 daughters: PDG 2112 + PDG 111    |
|  3   | Shower                           | `daughters.size() > 2` (any)  |
|  4   | Only p                           | 1 daughter, PDG 2212          |
|  5   | Only π⁺                          | 1 daughter, PDG 211           |
|  6   | Only n                           | 1 daughter, PDG 2112          |
|  7   | Only π⁰                          | 1 daughter, PDG 111           |
|  8   | Other                            | anything not matching above   |

So in the end the columns are:

```yaml
evt,lam_is_first,lam_decay,
lam_index,lam_pdg,lam_gen_status,lam_sim_status,lam_mom_x,lam_mom_y,lam_mom_z,lam_vtx_pos_x,lam_vtx_pos_y,lam_vtx_pos_z,lam_end_pos_x,lam_end_pos_y,lam_end_pos_z,lam_vtx_time,lam_n_daughters,lam_n_parents,
prot_index,prot_pdg,prot_gen_status,prot_sim_status,prot_mom_x,prot_mom_y,prot_mom_z,prot_vtx_pos_x,prot_vtx_pos_y,prot_vtx_pos_z,prot_end_pos_x,prot_end_pos_y,prot_end_pos_z,prot_vtx_time,prot_n_daughters,prot_n_parents,
pimin_index,pimin_pdg,pimin_gen_status,pimin_sim_status,pimin_mom_x,pimin_mom_y,pimin_mom_z,pimin_vtx_pos_x,pimin_vtx_pos_y,pimin_vtx_pos_z,pimin_end_pos_x,pimin_end_pos_y,pimin_end_pos_z,pimin_vtx_time,pimin_n_daughters,pimin_n_parents,
neut_index,neut_pdg,neut_gen_status,neut_sim_status,neut_mom_x,neut_mom_y,neut_mom_z,neut_vtx_pos_x,neut_vtx_pos_y,neut_vtx_pos_z,neut_end_pos_x,neut_end_pos_y,neut_end_pos_z,neut_vtx_time,neut_n_daughters,neut_n_parents,
pizero_index,pizero_pdg,pizero_gen_status,pizero_sim_status,pizero_mom_x,pizero_mom_y,pizero_mom_z,pizero_vtx_pos_x,pizero_vtx_pos_y,pizero_vtx_pos_z,pizero_end_pos_x,pizero_end_pos_y,pizero_end_pos_z,pizero_vtx_time,pizero_n_daughters,pizero_n_parents,
gamone_index,gamone_pdg,gamone_gen_status,gamone_sim_status,gamone_mom_x,gamone_mom_y,gamone_mom_z,gamone_vtx_pos_x,gamone_vtx_pos_y,gamone_vtx_pos_z,gamone_end_pos_x,gamone_end_pos_y,gamone_end_pos_z,gamone_vtx_time,gamone_n_daughters,gamone_n_parents,
gamtwo_index,gamtwo_pdg,gamtwo_gen_status,gamtwo_sim_status,gamtwo_mom_x,gamtwo_mom_y,gamtwo_mom_z,gamtwo_vtx_pos_x,gamtwo_vtx_pos_y,gamtwo_vtx_pos_z,gamtwo_end_pos_x,gamtwo_end_pos_y,gamtwo_end_pos_z,gamtwo_vtx_time,gamtwo_n_daughters,gamtwo_n_parents
```

Notes:

- Particles may not be decayed. E.g. Lambda may just go outside of detector designated volume,
  in this case `lam_n_daughters` - Number of daughters will be 0 and the rest of columns will be null.
- Particle-block columns that don't apply to the observed decay channel are left empty
  (e.g. `neut_*`, `pizero_*`, `gamone_*`, `gamtwo_*` are empty when `lam_decay == 1`).


### acceptance_npi0

- Files: `*.acceptance_npi0.csv`
- Conversion script: [csv_convert/csv_edm4hep_acceptance_npi0.cxx](https://github.com/JeffersonLab/meson-structure/blob/main/csv_convert/csv_edm4hep_acceptance_npi0.cxx)

Same per-Λ rows as [mcpart_lambda](#mcpart_lambda), **plus** per-particle MC-truth acceptance
flags for the Λ → n π⁰ → n γ γ chain. One row per first Λ per event. Detection flags are
`1` only when the Λ decayed via n+π⁰ **and** the π⁰ produced two observable photons; otherwise
they are `0`. A flag is `1` iff the particle contributed to at least one SimCalorimeterHit in
that detector collection.

Column prefix (identical to `mcpart_lambda`):

```yaml
evt,lam_is_first,lam_decay,
<lam_*>, <prot_*>, <pimin_*>, <neut_*>, <pizero_*>, <gamone_*>, <gamtwo_*>
```

Followed by detection flags (column name = `<particle>_<EDM4hep collection name>`):

Neutron in HCALs:

1. `neut_HcalFarForwardZDCHits`
2. `neut_HcalEndcapPInsertHits`
3. `neut_LFHCALHits`

Gamma-one in ECALs:

4. `gamone_EcalFarForwardZDCHits`
5. `gamone_B0ECalHits`
6. `gamone_EcalEndcapPHits`

Gamma-two in ECALs (same three):

7. `gamtwo_EcalFarForwardZDCHits`
8. `gamtwo_B0ECalHits`
9. `gamtwo_EcalEndcapPHits`

> The ECAL forward insert (`EcalEndcapPInsertHits`) was removed from the ePIC
> geometry, so the former `gamone/gamtwo_EcalEndcapPInsertHits` columns no longer
> exist. The HCAL forward insert (`HcalEndcapPInsertHits`) is unchanged.

Full header ordering:

```yaml
evt,lam_is_first,lam_decay,
lam_index,…,lam_n_parents, prot_index,…,prot_n_parents, pimin_index,…,pimin_n_parents,
neut_index,…,neut_n_parents, pizero_index,…,pizero_n_parents, gamone_index,…,gamone_n_parents, gamtwo_index,…,gamtwo_n_parents,
neut_HcalFarForwardZDCHits, neut_HcalEndcapPInsertHits, neut_LFHCALHits,
gamone_EcalFarForwardZDCHits, gamtwo_EcalFarForwardZDCHits,
gamone_B0ECalHits,             gamtwo_B0ECalHits,
gamone_EcalEndcapPHits,        gamtwo_EcalEndcapPHits
```

Notes:

- Detection flags are `0` for all non-n+π⁰ decays (nothing is looked up for those rows).
- `has hit` means the MCParticle appears in at least one
  `SimCalorimeterHit::getContributions()` of the collection.


### acceptance_ppim

- Files: `*.acceptance_ppim.csv`
- Conversion script: [csv_convert/csv_edm4hep_acceptance_ppim.cxx](https://github.com/JeffersonLab/meson-structure/blob/main/csv_convert/csv_edm4hep_acceptance_ppim.cxx)

Per-event acceptance flags for the Λ → p π⁻ channel. **Only events whose first-reachable Λ
is a p π⁻ decay produce a row.** `lam_decay` is therefore always `1` in this file (it is
kept for schema consistency with the other two Λ CSVs).

Each particle (`prot`, `pimin`) gets a per-collection `0/1` flag for **every** EDM4hep
tracker and calorimeter collection. Column names use the **full EDM4hep collection name**:
`<particle>_<CollectionName>`.

Tracker collections (17) checked for both `prot` and `pimin`:

```
B0TrackerHits, BackwardMPGDEndcapHits, DIRCBarHits, DRICHHits,
ForwardMPGDEndcapHits, ForwardOffMTrackerHits, ForwardRomanPotHits,
LumiSpecTrackerHits, MPGDBarrelHits, OuterMPGDBarrelHits,
RICHEndcapNHits, SiBarrelHits, TOFBarrelHits, TOFEndcapHits,
TaggerTrackerHits, TrackerEndcapHits, VertexBarrelHits
```

Calorimeter collections (6) checked for both `prot` and `pimin`:

```
EcalFarForwardZDCHits, B0ECalHits, EcalEndcapPHits,
HcalFarForwardZDCHits, HcalEndcapPInsertHits, LFHCALHits
```

> The ECAL forward insert (`EcalEndcapPInsertHits`) was removed from the ePIC
> geometry, so the former `prot_/pimin_EcalEndcapPInsertHits` columns no longer
> exist. The HCAL forward insert (`HcalEndcapPInsertHits`) is retained.

Flag rule: `1` if the particle has at least one hit (tracker:
`SimTrackerHit::getParticle()` matches; calo: any contribution matches), else `0`.

Full header ordering:

```yaml
evt,lam_is_first,lam_decay,
lam_index,…,lam_n_parents, prot_index,…,prot_n_parents, pimin_index,…,pimin_n_parents,
prot_<tracker-1>,…,prot_<tracker-17>,
prot_<calo-1>,…,prot_<calo-7>,
pimin_<tracker-1>,…,pimin_<tracker-17>,
pimin_<calo-1>,…,pimin_<calo-7>
```

#### Companion hit-detail CSVs

The ppim script additionally writes two **long-format** per-hit CSVs, one row per hit:

- `*.acceptance_ppim_prot_hits.csv` — detailed hits belonging to the proton candidate
- `*.acceptance_ppim_pimin_hits.csv` — detailed hits belonging to the π⁻ candidate

Columns (identical for both):

| Column       | Description                                                             |
|--------------|-------------------------------------------------------------------------|
| `evt`      | Event number (join key to the main ppim CSV).                           |
| `lam_index`     | MCParticle index of the parent Λ (join key to `lam_index` in main CSV).    |
| `hit_collection`   | EDM4hep collection name (`B0TrackerHits`, `HcalFarForwardZDCHits`, …).  |
| `hit_index`     | `SimHit::getObjectID().index`.                                          |
| `hit_pos_x`, `hit_pos_y`, `hit_pos_z` | Hit position [mm].                                     |
| `hit_edep`       | Energy deposit [GeV] (tracker: `getEDep()`, calo: `getEnergy()`).       |
| `hit_time`       | Hit time [ns]. For calo hits taken from the first matching contribution.|
| `hit_path_length` | Tracker `getPathLength()`. **Always `0` for calorimeter rows.**         |

Join pattern:

```python
import pandas as pd
main = pd.read_csv("run.acceptance_ppim.csv")
prot_hits = pd.read_csv("run.acceptance_ppim_prot_hits.csv")
merged = prot_hits.merge(main, on=["evt"], suffixes=("_hit", ""))
```


### reco_ff_lambdas

- Files: `*.reco_ff_lambda.csv`
- Conversion script: [csv_convert/csv_reco_ff_lambda.cxx](https://github.com/JeffersonLab/meson-structure/blob/main/csv_convert/csv_reco_ff_lambda.cxx)

Reconstructed Lambda particles and their decay products from the far-forward reconstruction, specifically for the decay channel Λ → n + π⁰ → n + γ + γ. This table uses the `ReconstructedLambdas` collection from EDM4EIC (renamed from `ReconstructedFarForwardZDCLambdas` in the 2026-07 reco) and flattens the decay hierarchy similar to `mcpart_lambda`.

The columns are grouped by particles in the decay chain:

Prefixes (each has the same parameters after):

1. `lam` - Λ (Lambda baryon)
2. `neut` - Neutron from Λ decay
3. `gamone` - First γ from π⁰ decay
4. `gamtwo` - Second γ from π⁰ decay

For each particle prefix, the following columns are saved:

1.  `{0}_index`              - id - particle index in ReconstructedParticles collection
2.  `{0}_pdg`             - pdg - particle PDG code
3.  `{0}_charge`          - charge - electric charge
4.  `{0}_energy`          - energy - total energy [GeV]
5.  `{0}_mass`            - mass - invariant mass [GeV/c²]
6.  `{0}_mom_x`              - px - momentum x-component [GeV/c]
7.  `{0}_mom_y`              - py - momentum y-component [GeV/c]
8.  `{0}_mom_z`              - pz - momentum z-component [GeV/c]
9.  `{0}_ref_pos_x`           - ref_x - reference point x-coordinate
10. `{0}_ref_pos_y`           - ref_y - reference point y-coordinate
11. `{0}_ref_pos_z`           - ref_z - reference point z-coordinate
12. `{0}_pid_goodness`    - pid_goodness - particle ID quality metric
13. `{0}_type`            - type - reconstruction type flag
14. `{0}_n_clusters`      - n_clusters - number of associated clusters
15. `{0}_n_tracks`        - n_tracks - number of associated tracks
16. `{0}_n_particles`     - n_particles - number of daughter particles
17. `{0}_n_particle_ids`  - n_particle_ids - number of particle ID objects
18. `{0}_cov_xx`          - cov_xx - covariance matrix element
19. `{0}_cov_xy`          - cov_xy - covariance matrix element
20. `{0}_cov_xz`          - cov_xz - covariance matrix element
21. `{0}_cov_yy`          - cov_yy - covariance matrix element
22. `{0}_cov_yz`          - cov_yz - covariance matrix element
23. `{0}_cov_zz`          - cov_zz - covariance matrix element
24. `{0}_cov_xt`          - cov_xt - covariance matrix element
25. `{0}_cov_yt`          - cov_yt - covariance matrix element
26. `{0}_cov_zt`          - cov_zt - covariance matrix element
27. `{0}_cov_tt`          - cov_tt - covariance matrix element

The complete column list is:

```yaml
evt,
lam_index,lam_pdg,lam_charge,lam_energy,lam_mass,lam_mom_x,lam_mom_y,lam_mom_z,lam_ref_pos_x,lam_ref_pos_y,lam_ref_pos_z,lam_pid_goodness,lam_type,lam_n_clusters,lam_n_tracks,lam_n_particles,lam_n_particle_ids,lam_cov_xx,lam_cov_xy,lam_cov_xz,lam_cov_yy,lam_cov_yz,lam_cov_zz,lam_cov_xt,lam_cov_yt,lam_cov_zt,lam_cov_tt,
neut_index,neut_pdg,neut_charge,neut_energy,neut_mass,neut_mom_x,neut_mom_y,neut_mom_z,neut_ref_pos_x,neut_ref_pos_y,neut_ref_pos_z,neut_pid_goodness,neut_type,neut_n_clusters,neut_n_tracks,neut_n_particles,neut_n_particle_ids,neut_cov_xx,neut_cov_xy,neut_cov_xz,neut_cov_yy,neut_cov_yz,neut_cov_zz,neut_cov_xt,neut_cov_yt,neut_cov_zt,neut_cov_tt,
gamone_index,gamone_pdg,gamone_charge,gamone_energy,gamone_mass,gamone_mom_x,gamone_mom_y,gamone_mom_z,gamone_ref_pos_x,gamone_ref_pos_y,gamone_ref_pos_z,gamone_pid_goodness,gamone_type,gamone_n_clusters,gamone_n_tracks,gamone_n_particles,gamone_n_particle_ids,gamone_cov_xx,gamone_cov_xy,gamone_cov_xz,gamone_cov_yy,gamone_cov_yz,gamone_cov_zz,gamone_cov_xt,gamone_cov_yt,gamone_cov_zt,gamone_cov_tt,
gamtwo_index,gamtwo_pdg,gamtwo_charge,gamtwo_energy,gamtwo_mass,gamtwo_mom_x,gamtwo_mom_y,gamtwo_mom_z,gamtwo_ref_pos_x,gamtwo_ref_pos_y,gamtwo_ref_pos_z,gamtwo_pid_goodness,gamtwo_type,gamtwo_n_clusters,gamtwo_n_tracks,gamtwo_n_particles,gamtwo_n_particle_ids,gamtwo_cov_xx,gamtwo_cov_xy,gamtwo_cov_xz,gamtwo_cov_yy,gamtwo_cov_yz,gamtwo_cov_zz,gamtwo_cov_xt,gamtwo_cov_yt,gamtwo_cov_zt,gamtwo_cov_tt
```

Notes:

- ZDC reconstructed lambdas look only Lambda decays (Λ → n + π⁰ → n + γ + γ channel)
- If a particle is not reconstructed or missing, its columns will contain null values
- The `rec_n_particles` field for the Lambda indicates the number of reconstructed daughter particles

### reco_particles

- Files: `*.reco_particles.csv`
- Conversion script: [csv_convert/csv_reco_particles.cxx](https://github.com/JeffersonLab/meson-structure/blob/main/csv_convert/csv_reco_particles.cxx)

**All** final reconstructed particles from the `ReconstructedParticles` EDM4EIC collection,
**one particle per row** (unlike the Λ tables, this is a flat dump of every particle — no
decay-chain grouping). Each row carries the particle kinematics plus the multiplicities of the
objects it is related to (clusters, tracks) and, going one level deeper through those relations,
the number of underlying calorimeter and tracker hits.

> The converter takes an optional collection argument, so it can also flatten other
> `ReconstructedParticle` collections without recompiling, e.g.
> `root -x -l -b -q 'csv_reco_particles.cxx("f.root","out.csv",-1,"ReconstructedChargedParticles")'`
> (CLI: `-c ReconstructedChargedParticles`). By default it reads `ReconstructedParticles`.

Columns:

1.  `evt`                 — event number (primary key). Multiple rows per event.
2.  `rec_index`                    — particle index in the collection
3.  `rec_pdg`                   — particle PDG code
4.  `rec_charge`                — electric charge
5.  `rec_energy`                — total energy [GeV]
6.  `rec_mass`                  — mass [GeV/c²]
7.  `rec_mom_x`                    — momentum x-component [GeV/c]
8.  `rec_mom_y`                    — momentum y-component [GeV/c]
9.  `rec_mom_z`                    — momentum z-component [GeV/c]
10. `rec_ref_pos_x`                 — reference point x-coordinate [mm]
11. `rec_ref_pos_y`                 — reference point y-coordinate [mm]
12. `rec_ref_pos_z`                 — reference point z-coordinate [mm]
13. `rec_pid_goodness`          — particle ID quality metric
14. `rec_type`                  — reconstruction type flag
15. `rec_n_clusters`            — number of associated clusters
16. `rec_n_tracks`              — number of associated tracks
17. `rec_n_particles`           — number of daughter (sub-)particles
18. `rec_n_particle_ids`        — number of particle ID objects
19. `rec_n_cluster_hits`        — total calorimeter hits across all associated clusters (Σ `Cluster::getHits()`)
20. `rec_n_track_measurements`  — total `Measurement2D` objects across all associated tracks
21. `rec_n_tracker_hits`        — total tracker hits behind those measurements (Σ `Measurement2D::getHits()`)

The complete column list is:

```
evt,id,pdg,charge,energy,mass,px,py,pz,ref_x,ref_y,ref_z,pid_goodness,type,
n_clusters,n_tracks,n_particles,n_particle_ids,
n_cluster_hits,n_track_measurements,n_tracker_hits
```

Notes:

- The last three columns (`rec_n_cluster_hits`, `rec_n_track_measurements`, `rec_n_tracker_hits`) follow the
  relation graph `ReconstructedParticle → Cluster → CalorimeterHit` and
  `ReconstructedParticle → Track → Measurement2D → TrackerHit` and, for now, report only the
  **counts** of those connected objects rather than their contents.
- A neutral (calorimeter-only) particle typically has `n_tracks == 0` and non-zero
  `rec_n_cluster_hits`; a charged track particle typically has `n_clusters == 0` and non-zero
  `rec_n_tracker_hits`.

### ppim_combinatorics

- Files: `*.combinatorics_ppm.csv`
- Conversion script: [csv_convert/csv_edm4hep_combinatorics_ppim.cxx](https://github.com/JeffersonLab/meson-structure/blob/main/csv_convert/csv_edm4hep_combinatorics_ppim.cxx)

Combinatoric proton + π⁻ candidate pairs for Λ → p + π⁻ searches using far-forward detectors.
**Each row is one (proton candidate, pion candidate) pair** found in an event — events with zero
candidates produce no rows.

> The CSV header is always written, so a file with no candidate pairs is a valid
> **header-only** CSV (not an empty file). This is common at low energy — e.g. at
> 5x41 the proton rarely reaches the Roman Pots, so a file can legitimately have
> the header and zero data rows.

**Candidate selection (MC-truth level):**

| Candidate | Detector collection | Min hits |
|-----------|---------------------|----------|
| Proton | `ForwardRomanPotHits` | ≥ 2 |
| Pion (π⁻) | `B0TrackerHits` | ≥ 3 |

Pion candidates are additionally checked against `B0ECalHits` contributions; a flag records
whether any calorimeter energy was deposited.

**Truth matching:**
The script locates the primary Λ in each event and stores its true daughter particle IDs in
`true_prot_index` / `true_pimin_index` (both are `-1` when no primary Λ decay is found). The
`is_true_lam` flag is `1` when the row's candidate pair exactly matches those true daughters.

#### Columns

Event / truth metadata:

1. `evt`           — event number
2. `is_true_lam`   — 1 if this pair is the true p + π⁻ from the primary Λ, else 0
3. `true_prot_index`  — MCParticle index of the true Lambda daughter proton (−1 if none)
4. `true_pimin_index`    — MCParticle index of the true Lambda daughter π⁻ (−1 if none)

Pion candidate — MCParticle info (same 16-field schema as other tables, prefix `pimin`):

5–20. `pimin_index, pimin_pdg, pimin_gen_status, pimin_sim_status, pimin_mom_x, pimin_mom_y, pimin_mom_z, pimin_vtx_pos_x, pimin_vtx_pos_y, pimin_vtx_pos_z, pimin_end_pos_x, pimin_end_pos_y, pimin_end_pos_z, pimin_vtx_time, pimin_n_daughters, pi_np`

Pion candidate — B0 tracker hit info:

21. `pimin_n_hits_b0`             — number of B0TrackerHits for this candidate
22. `pimin_first_b0_pos_x`           — x of first registered B0TrackerHit [mm]
23. `pimin_first_b0_pos_y`           — y of first registered B0TrackerHit [mm]
24. `pimin_first_b0_pos_z`           — z of first registered B0TrackerHit [mm]

Pion candidate — B0 ECal contribution:

25. `pimin_ecal_contrib`         — 1 if candidate left ≥1 hit contribution in B0ECalHits, else 0
26. `pimin_first_ecal_pos_x`         — x of first B0ECal cell with contribution [mm] (0 if none)
27. `pimin_first_ecal_pos_y`         — y of first B0ECal cell with contribution [mm] (0 if none)
28. `pimin_first_ecal_pos_z`         — z of first B0ECal cell with contribution [mm] (0 if none)

Proton candidate — MCParticle info (prefix `prot`):

29–44. `prot_index, prot_pdg, prot_gen_status, prot_sim_status, prot_mom_x, prot_mom_y, prot_mom_z, prot_vtx_pos_x, prot_vtx_pos_y, prot_vtx_pos_z, prot_end_pos_x, prot_end_pos_y, prot_end_pos_z, prot_vtx_time, prot_n_daughters, prot_np`

Proton candidate — Roman Pot hit info:

45. `prot_n_hits_rp`           — number of ForwardRomanPotHits for this candidate
46. `prot_first_rp_pos_x`         — x of first registered ForwardRomanPotHit [mm]
47. `prot_first_rp_pos_y`         — y of first registered ForwardRomanPotHit [mm]
48. `prot_first_rp_pos_z`         — z of first registered ForwardRomanPotHit [mm]

Complete column list:

```
evt,
is_true_lam,true_prot_index,true_pimin_index,
pimin_index,pimin_pdg,pimin_gen_status,pimin_sim_status,pimin_mom_x,pimin_mom_y,pimin_mom_z,pimin_vtx_pos_x,pimin_vtx_pos_y,pimin_vtx_pos_z,pimin_end_pos_x,pimin_end_pos_y,pimin_end_pos_z,pimin_vtx_time,pimin_n_daughters,pimin_n_parents,
pimin_n_hits_b0,pimin_first_b0_pos_x,pimin_first_b0_pos_y,pimin_first_b0_pos_z,
pimin_ecal_contrib,pimin_first_ecal_pos_x,pimin_first_ecal_pos_y,pimin_first_ecal_pos_z,
prot_index,prot_pdg,prot_gen_status,prot_sim_status,prot_mom_x,prot_mom_y,prot_mom_z,prot_vtx_pos_x,prot_vtx_pos_y,prot_vtx_pos_z,prot_end_pos_x,prot_end_pos_y,prot_end_pos_z,prot_vtx_time,prot_n_daughters,prot_n_parents,
prot_n_hits_rp,prot_first_rp_pos_x,prot_first_rp_pos_y,prot_first_rp_pos_z
```

Notes:

- Data rows are only written when at least one proton **and** one pion candidate exist. When an
  event has zero candidates it contributes no rows; a file where **no** event has candidates is a
  valid header-only CSV (see note above).
- Columns `true_prot_index` / `true_pimin_index` can be joined against `pimin_index` / `prot_index` to identify
  **reversed assignments** — cases where the true proton reached B0 and the true pion reached the
  Roman Pots.
- When combining multiple files, offset `evt` the same way as `evt` in other tables
  (see [Combine Multiple Files](#combine-multiple-files) below).


## Combine Multiple Files

When we have multiple CSV files from different runs or datasets, 
each file starts its event numbering from 0:

```
File 1: evt = [0, 1, 2, 3, 4, ...]
File 2: evt = [0, 1, 2, 3, 4, ...]  ← ID Collision!
File 3: evt = [0, 1, 2, 3, 4, ...]  ← ID Collision!
```

**Problem**: Event 0 from File 1 is completely different from Event 0 from File 2, 
but they have the same ID if read in pandas directly!

Use functions like this to read multiple files in one DF

```python
import pandas as pd
import glob

def concat_csvs_with_unique_events(files):
    """Load and concatenate CSV files with globally unique event IDs"""
    dfs = []
    offset = 0
    
    for file in files:
        df = pd.read_csv(file)
        df['evt'] = df['evt'] + offset  # Make IDs globally unique
        offset = df['evt'].max() + 1    # Set offset for next file
        dfs.append(df)
    
    return pd.concat(dfs, ignore_index=True)

# Load both tables with unique event IDs
lambda_df = concat_csvs_with_unique_events(sorted(glob.glob("mcpart_lambda*.csv")))
dis_df = concat_csvs_with_unique_events(sorted(glob.glob("dis_parameters*.csv")))
```

**Result**: Now we have globally unique event IDs:
```
File 1: evt = [0, 1, 2, 3, 4]
File 2: evt = [5, 6, 7, 8, 9]     ← No collision!  
File 3: evt = [10, 11, 12, 13, 14] ← No collision!
```
