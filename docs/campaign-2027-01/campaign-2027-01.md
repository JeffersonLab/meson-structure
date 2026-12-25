# Campaign 2027-01

Tagged deep inelastic scattering on the meson cloud of the proton, two channels: a leading Λ (kaon) and a leading neutron (pion).

> Production of the 100 000-event samples is complete (2026-12-24). The K-Λ signal sample without background has 1 million events per energy, and in the measured region x<sub>L</sub> > 0.5 all 10 million generated events are simulated (2026-12-25), see [Larger K-Λ sample](#larger-k-λ-sample).

## Overview

New in this campaign:

- **Generator v2.0.0** (EIC_mesonsf_generator, A. Singh) with corrected weights: the sum of the weights over the 10 million events of a file is the cross section in nb.
- **Pion channel:** e p → e′ n X next to e p → e′ Λ X. The scattering is inclusive on the meson; the hadronic state X is not generated.
- **Two more beam energies:** 10×100 and 18×275 GeV.
- **Charged Λ → p π⁻ at every beam energy:** EICrecon with off-momentum-detector transfer maps for 41, 100, 130 and 275 GeV protons. Campaign
  [2026-12](../campaign-2026-12/campaign-2026-12.md) had them at 130 GeV only.
- **Event weight in the CSV tables:** column `event_weight` of `event_index`.

| sample | directory suffix | content | energies |
| --- | --- | --- | --- |
| signal | (none) | signal events alone through Geant4, no background | 5×41, 9×100, 10×100, 9×130, 9×275, 18×275 |
| 200 ns frames | `-tfb200ns` | 20 bunch crossings, the signal in crossing 1, machine background | all but 5×41 |
| 2 µs frames | `-tfb2us` | the signal on a random filled crossing, same background pools | all but 5×41 |

Each sample has 100 000 events or frames per channel and energy, in 200 files of 500, taken through EICrecon and the CSV conversion.

## Event weights

The generator samples events broadly and puts the physics in the weight, so every distribution needs the weights.

- Weight in EDM4hep and EDM4eic: `EventHeader.weight`. In time frames it is 0 there; use the first entry of the frame parameter `EventWeights`.
- Weight in the CSV tables: `event_index.event_weight`.
- The 100 000 simulated events are the first 1 % of the generated ones. Cross section in nb = sum of the weights × 100.

The generator uses one meson structure function for pion and kaon, 0.361 F<sub>2</sub><sup>p</sup>. It is below current pion and kaon fits, most at large x; the
[structure-function analysis](../structure-functions/pion-neutron.md) reweights the events to those fits.

## Analyses

- Structure functions: [pion, tagged neutron](../structure-functions/pion-neutron.md) and [kaon, tagged Λ](../structure-functions/kaon-lambda.md)
- K-Λ: [generator kinematics](./eg-kinematics.md), [generator by beam energy](./eg-beams-compare.md), [generator DIS variables](./mc-dis.md),
  [Λ decays](./mcpart-lambda.md), [acceptance](./acceptance.md), [decay products by detector](./acceptance-detectors.md),
  [reconstructed DIS, every column](./reco-dis-all.md), [1D](./reco-dis-1d.md), [reconstructed against true](./reco-dis-2d.md),
  [scattered electron](./scattered-electron.md), [−t from the Λ](./t-analysis.md), [beam direction and −t](./beam-t-error.md)
- π-n: [generator DIS variables](./pi-n-mc-dis.md), [reconstructed DIS, every column](./pi-n-reco-dis-all.md), [1D](./pi-n-reco-dis-1d.md),
  [reconstructed against true](./pi-n-reco-dis-2d.md), [scattered electron](./pi-n-scattered-electron.md)

The plots of these pages, except the structure functions, count events without the generator weights.

## Larger K-Λ sample

Few of the K-Λ events pass the selection of the structure-function analysis, so more signal events without background are simulated at 5×41, 9×100, 9×130 and 9×275 GeV.

| step | events per energy | folder | state |
| --- | --- | --- | --- |
| complete sample | generated events 100 001 – 1 000 000 | `signal-ext` | complete |
| measured region, x<sub>L</sub> > 0.7 | selected from the generated events 1 000 001 – 10 000 000 | `signal-10m` | complete |
| measured region, 0.5 < x<sub>L</sub> < 0.7 | same | `signal-10m` | complete |
| all remaining events | same | `signal-10m` | not started |

The measured region is Q² > 3 GeV², 0.05 < y < 0.95 and −t < 0.9 GeV², simulated with a small margin around these cuts.

## Software

| component | version |
| --- | --- |
| simulation | image `eicdev/eic-full:2026-12`: epic 26.12.0, geometry `epic_craterlake_no_zdc_lyso_<beams>.xml`, TimeframeBuilder |
| reconstruction | image `eicdev/eic-full:2027-01`: EICrecon 1.44.0 with later changes of the main branch and the off-momentum-detector transfer maps |
| analysis | ROOT 6.40.04, in the same image |
| CSV converter | [eic2ai](https://github.com/sroai/eic2ai) with `event_weight` |

## Data (ifarm)

```bash
/work/eic3/users/romanov/meson-structure-2027-01
```

Folders are `<stage>/<channel>/<energy>`, with the channel `k_lambda` or `pi_n`:

- `afterburner`: all 10 million generated events, 1000 per file, with crossing angle and beam effects
- `dd4hep`, `dd4hep-tfb200ns`, `dd4hep-tfb2us`: Geant4 output
- `reco`, `reco-tfb200ns`, `reco-tfb2us`: EICrecon output (`*.edm4eic.root`)
- `csv-reco`, `csv-tfb200ns`, `csv-tfb2us`: CSV tables, `<stem>.<table>.csv.zip`
- `signal-ext`, `signal-10m`: the larger K-Λ sample

Number of a file `msf_<channel>_<energy>_1000evt_<file>.c000<part>`: `<file>` is the number of the 1000-event generator file, `<part>` its first or second half.
