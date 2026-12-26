# Pion structure function from tagged neutrons

Simulation study with campaign 2027-01, clean signal without machine background. Draft of 2026-12-26.

## Abstract

We study the measurement of the pion structure function F<sub>2</sub><sup>π</sup>(x<sub>π</sub>, Q²) at the Electron-Ion Collider with the
ePIC detector in deep inelastic scattering with a leading neutron, e p → e′ n X. Events of the one-pion-exchange process are generated at
5×41, 9×100, 9×130 and 9×275 GeV, passed through the full detector simulation and reconstructed with the standard ePIC software. The scattered
electron gives x and Q², the neutron measured in the Zero Degree Calorimeter gives the momentum fraction x<sub>L</sub> and the momentum transfer t.
The physics input is replaced by current global fits: the JAM 2025 pion parton distributions and the JAM 2026 pion flux fitted to HERA neutron
data. The model agrees with the leading-neutron data of H1 at x<sub>L</sub> > 0.7. Averaged over the bins, the extraction returns the input F<sub>2</sub><sup>π</sup> within 2 % at every beam energy, also when the corrections come from a different physics model. For x<sub>π</sub> > 0.5 single bins depend on that model by 30–75 %. For 10 fb<sup>−1</sup> per
energy the statistical error is below 1.5 % in all 88 bins, for 0.001 < x<sub>π</sub> < 0.9 and 3 < Q² < 300 GeV². The total error is then set by the acceptance, about 8 %, and by
the pion flux, +17 / −12 %.

## Introduction

The pion is the lightest hadron and the Goldstone boson of chiral symmetry breaking. Its parton distributions are known mainly from pion-nucleus
Drell-Yan data at large x and from leading-neutron data of HERA at small x. No free pion target exists. The proton, however, fluctuates into a
neutron and a virtual π⁺, and an electron can scatter from this pion while the neutron continues close to the beam direction. This is the
Sullivan process [1]. It is semi-inclusive: the neutron is measured, the rest of the hadronic state X is summed over.

The Electron-Ion Collider covers the region between HERA and the fixed-target experiments. Earlier projections [2–4] used
parametrised detector responses. Here we use the full Geant4 model of ePIC, the standard reconstruction, and the 2025–2026 theory input, and we extract
F<sub>2</sub><sup>π</sup> as it would be done with data.

## Formalism

With the beam momenta k (electron) and P (proton), the scattered electron k′, the neutron P<sub>n</sub> and q = k − k′:

<div class="formula">
Q² = −q², &nbsp; x = Q² / (2 P·q), &nbsp; y = P·q / P·k, &nbsp; x<sub>L</sub> = P<sub>n</sub>·k / P·k, &nbsp; t = (P − P<sub>n</sub>)², &nbsp; x<sub>π</sub> = Q² / (2 (P − P<sub>n</sub>)·q)
</div>

All are Lorentz invariants, so the 25 mrad crossing angle needs no boost. For small t, x<sub>π</sub> = x / (1 − x<sub>L</sub>). The tagged structure
function F<sub>2</sub><sup>LN(3)</sup> is defined by

<div class="formula">
d³σ / (dx dQ² dx<sub>L</sub>) = (4πα² / (x Q⁴)) (1 − y + y²/2) F<sub>2</sub><sup>LN(3)</sup>(x, Q², x<sub>L</sub>)
</div>

with the longitudinal structure function set to zero, as in the generator. In one-pion exchange it is the product of a flux and the pion structure function,

<div class="formula">
F<sub>2</sub><sup>LN(3)</sup> = ∫ f<sub>π</sub>(x<sub>L</sub>, t) F<sub>2</sub><sup>π</sup>(x<sub>π</sub>, Q²) d|t|,
</div>
<div class="formula">
f<sub>π</sub>(x<sub>L</sub>, t) = 2 (g²/4π) (1/4π) (1 − x<sub>L</sub>) [ |t| + (m<sub>n</sub> − m<sub>p</sub>)² ] / ( |t| + m<sub>π</sub>² )² · |F(x<sub>L</sub>, t)|²
</div>

where 2 is the isospin factor of n π⁺, g the pion-nucleon coupling and F the form factor of the vertex.

## Simulation

| Item | Value |
|---|---|
| Generator | EIC_mesonsf_generator v2.0.0, p → n π⁺, 10 million events per beam energy |
| Simulated events | the first 1 million per beam energy, without any selection |
| Beam effects | 25 mrad crossing angle, momentum spread, divergence and vertex spread of the EIC afterburner |
| Detector | full ePIC geometry in Geant4 |
| Reconstruction | EICrecon 1.44 with updated far-forward transfer maps |
| Not included | machine background, QED radiation, neutrons from fragmentation, hadronisation of X |

The sum of the event weights over the 10 million generated events is the cross section. An independent calculation of flux, kernel and phase space
reproduces the generator cross section within 0.2 %, its statistical accuracy.

## Theory input

**Pion structure function.** The generator uses one shape for pion and kaon, 0.361 F<sub>2</sub><sup>p</sup>(x<sub>π</sub>, Q²). This is 1.4–1.8 times below the
current pion fit for x<sub>π</sub> ≤ 0.3, 4 times at 0.5 and 13 times at 0.7. We replace it by the JAM 2025 pion distributions [5]. F<sub>2</sub><sup>π</sup> is
calculated at next-to-leading order for u, d and s. Charm is produced in photon-gluon fusion with a mass of 1.28 GeV. The same calculation for the proton was compared with the combined HERA charm data [12]: the data are 1.30 times the calculation, and 0.73 times a calculation with massless charm.
Charm scaled to the HERA data would raise F<sub>2</sub><sup>π</sup> by up to 8 % at small x<sub>π</sub>, massless charm by up to 20 %. Above x<sub>π</sub> = 0.1 both change it by less than 5 %. The Fantômas 2025 fit [6] and the continuum Schwinger set CoSMAO22 [7] serve as alternatives.

![Pion structure function in the fits and in the generator at Q² = 10 GeV²](/analysis/structure-functions/pi_n_f2_inputs.png)

*Figure 1. Structure function of the pion at Q² = 10 GeV²: JAM 2025 with its one-standard-deviation band, Fantômas 2025, continuum Schwinger methods, and the generator.*

**Pion flux.** We use the JAM 2026 flux [8], |F|² = exp[2 (m<sub>p</sub>² − s)/Λ²], where s is the invariant mass squared of the n π system,
with Λ = 1.62 ± 0.16 GeV fitted to the HERA neutron data. The coupling is g²/4π = 13.06, from g<sub>A</sub> = 1.27 and f<sub>π</sub> = 93 MeV. The change of Λ by one standard deviation is the flux uncertainty. The light-cone exponential of H1 [9]
is the alternative form.

![Pion flux against x_L for four models](/analysis/structure-functions/pi_n_flux.png)

*Figure 2. Number of π⁺ per proton and unit x<sub>L</sub>, for |t| < 0.6 GeV². The generator lies inside the band of the JAM 2026 flux.*

**Comparison with H1 data.** The product of flux and F<sub>2</sub><sup>π</sup> was tested against the leading-neutron structure function measured by H1 [9], which is part of the data of the
flux fit. For the nine points with x<sub>L</sub> from 0.73 to 0.91 the ratio of the model to the data is 0.97–1.09, with χ² = 1.5. With charm scaled to HERA it is 1.01–1.14 with χ² = 6.2, and with massless charm 1.11–1.28 with χ² = 48; the 5 % normalisation error of H1 is not included.
This is a check of consistency and no independent proof: the JAM papers do not state how charm is treated, and their fits adjust the normalisation of the H1 data, by a factor 1.17 in the 2018 fit [13]. The generator gives 55–65 % of the data there. Below
x<sub>L</sub> ≈ 0.6 the data exceed one-pion exchange because neutrons from fragmentation and other exchanges enter. This is why
F<sub>2</sub><sup>π</sup> is extracted only for x<sub>L</sub> > 0.7.

![Leading-neutron structure function of H1 compared with the two models](/analysis/structure-functions/pi_n_h1.png)

*Figure 3. F<sub>2</sub><sup>LN(3)</sup> for neutrons with p<sub>T</sub> < 0.2 GeV: H1 data, the model used in this analysis, and the generator.*

Every simulated event gets one weight per model, the ratio of model to generator at the true (x<sub>L</sub>, t, x<sub>π</sub>, Q²). All models therefore use the same simulated events.

## Reconstruction

**Electron.** The scattered electron is the negative track with the largest E − p<sub>z</sub>. This choice uses no simulation truth. It finds an electron in 95 % of the events at 5×41 GeV
and 98 % at the other energies, and 99.7–99.96 % of the choices are the true scattered electron. EICrecon's identification with the calorimeter
(0.9 < E/p < 1.2) keeps 45 % of these electrons at 5×41 GeV and 80 % at the other energies. The kinematics of the EICrecon branch `InclusiveKinematicsElectron` use the
simulation truth to pick the electron and are not used here.

**Neutron.** The most energetic neutron candidate of the Zero Degree Calorimeter gives energy and direction. The reconstructed energy is 1–9 % too high. We
correct it with the mean response as a function of energy, measured in one half of the sample.

![Resolution of the kinematic variables](/analysis/structure-functions/pi_n_resolution.png)

*Figure 4. Reconstructed against true x<sub>L</sub>, −t, x, Q² and x<sub>π</sub>. All distributions are normalised to unit area.*

| 68 % half-width | 5×41 GeV | 9×100 GeV | 9×130 GeV | 9×275 GeV |
|---|---|---|---|---|
| x<sub>L</sub> | 0.095 | 0.064 | 0.058 | 0.043 |
| −t (GeV²) | 0.055 | 0.048 | 0.049 | 0.059 |
| x, relative | 6.0 % | 9.8 % | 9.8 % | 9.7 % |
| Q², relative | 1.2 % | 1.8 % | 1.8 % | 1.7 % |
| x<sub>π</sub>, relative | 43 % | 33 % | 29 % | 24 % |

The error of x<sub>π</sub> comes from the neutron energy: δx<sub>π</sub>/x<sub>π</sub> ≈ δx<sub>L</sub>/(1 − x<sub>L</sub>).

## Event selection and acceptance

| Selection | Value |
|---|---|
| Inelasticity | 0.05 < y < 0.95 |
| Momentum transfer to the neutron | −t < 0.6 GeV² |
| Photon virtuality | 3 < Q² < 300 GeV² |
| Tagged structure function | x<sub>L</sub> > 0.5 |
| Pion structure function | x<sub>L</sub> > 0.7 |
| Bins that are used | purity ≥ 0.3 and at least 30 effective simulated events |

![Fraction of events with electron and neutron found](/analysis/structure-functions/pi_n_acceptance.png)

*Figure 5. Fraction of generated events with a reconstructed electron and neutron, against true x<sub>L</sub> and −t.*

At 9×275 GeV about 97 % of the neutrons are found over the whole range. At lower proton energy the neutrons leave the 5.5 mrad opening of the magnets towards the Zero Degree Calorimeter, first at large −t.
At 5×41 GeV only −t below about 0.1 GeV² is seen.

<!--@include: ./tables/pi_n-yields.md-->

*Table 1. Cross sections in the range x<sub>L</sub> > 0.5 for the JAM input, expected events and median errors of the bins of F<sub>2</sub><sup>π</sup>. The reconstructed cross section
contains events that migrate into the range, so it can exceed the generated one.*

## Extraction

The correction is made bin by bin: C = reconstructed / generated events of the same bin. The corrected cross section divided by the cross
section for F<sub>2</sub><sup>π</sup> = 1 with the chosen flux is F<sub>2</sub><sup>π</sup>, averaged over the bin.

![Purity of the bins](/analysis/structure-functions/pi_n_purity.png)

*Figure 6. Purity: the fraction of events reconstructed in a bin that were generated in it. Bins with less than 0.3 are not used.*

**Closure test.** One half of the sample gives the corrections, the other half serves as data. The ratio of the extracted F<sub>2</sub> to the input must be 1. The first test uses the generator's own
physics for both. The second uses the JAM input for both. In the third the corrections come from the generator model, which differs from the JAM input by a factor 1.4 to 13, while the data follow JAM.

<!--@include: ./tables/pi_n-closure.md-->

*Table 2. Weighted mean over the bins of extracted / input. In brackets: χ² against 1 and number of bins.*

![Closure test in each bin](/analysis/structure-functions/pi_n_closure.png)

*Figure 7. Extracted / input F<sub>2</sub><sup>π</sup> in each used bin, ordered by x<sub>π</sub> and Q², for the second and third test of Table 2. Errors are those of the simulated sample.*

In the first two tests both halves follow the same model, so a deviation from 1 is a fluctuation between them. The largest is 2.3 standard deviations, for the tagged F<sub>2</sub> at 9×130 GeV. Averaged over the bins of F<sub>2</sub><sup>π</sup>, the correction from the generator model
agrees with 1 within 1.5 %. This average is dominated by the bins at small x<sub>π</sub>. Single bins depend more on the model as x<sub>π</sub> grows. Relative to the correction from the same model, the generator changes the result by:

| x<sub>π</sub> | bins | change of the result |
|---|---|---|
| below 0.35 | 73 | −6 to +5 % |
| 0.35–0.5 | 9 | −17 to −6 % |
| 0.5–0.7 | 5 | −44 to −29 % |
| 0.7–0.9 | 1 | −75 % |

*Table 3. Change of F<sub>2</sub><sup>π</sup> in single bins when the correction comes from the generator model.*

The F<sub>2</sub> of the generator falls much faster than JAM at large x<sub>π</sub>. With the finite neutron energy resolution, more of its events then come from lower x<sub>π</sub>. A measurement would repeat the correction with the extracted F<sub>2</sub><sup>π</sup>.

## Uncertainties

| Source | Size | Origin |
|---|---|---|
| Statistical, 10 fb<sup>−1</sup> | 0.2–0.6 % (median), 1.5 % in the worst bin | this analysis |
| Statistical, 100 fb<sup>−1</sup> | below 0.1 % (median) at 9 GeV electron energy | this analysis |
| Correction, dependence on the model | 3–8 % (median), 38 % in the bin at x<sub>π</sub> > 0.7 | this analysis: largest change among three fluxes and two F<sub>2</sub><sup>π</sup> |
| Simulated sample, not included | 0.7–17 % per bin, median 3–6 % | one million events per beam energy |
| Acceptance | 8 % | EicC study [4] |
| Luminosity | 3 % | EicC study [4] |
| Method | 2 % | EicC study [4] |
| Pion flux | +17 / −12 % | JAM 2026 cutoff ± 0.16 GeV |
| Pion flux, other form | +6 % | H1 light-cone exponential |
| Absorption, not included | 10 % at Q² ≈ 50 GeV², 20–30 % near 5 GeV² | estimate from [10, 11] |

The flux and absorption errors change the normalisation of all points at the same x<sub>L</sub> together. The shape in x<sub>π</sub> and Q² is known better than the normalisation.

## Results

![Projected pion structure function](/analysis/structure-functions/pi_n_f2_meson.png)

*Figure 8. Projected F<sub>2</sub><sup>π</sup> for 10 fb<sup>−1</sup> per beam energy. The points are placed on the JAM 2025 input at the bin centre; the
errors are statistical, model dependence, acceptance, luminosity and method in quadrature. The flux error is not included. Points of different energies are shifted sideways for visibility.*

The four beam energies overlap at 0.01 < x<sub>π</sub> < 0.3. The overlap tests the factorisation of flux and structure function: at fixed x<sub>π</sub> and Q²,
different energies use different y and different detector acceptance. The 5×41 GeV data reach x<sub>π</sub> = 0.35–0.7 at Q² of 12–50 GeV², the higher energies reach 0.7 at Q² above 50 GeV², and one bin at 9×130 GeV reaches 0.9 at Q² above 100 GeV². The 9×275 GeV data go
down to 0.001. The projected errors separate JAM from the continuum Schwinger prediction for x<sub>π</sub> < 0.01, where the two differ by a factor of 1.5 to 2.4.

![Projected tagged structure function](/analysis/structure-functions/pi_n_f2_tagged.png)

*Figure 9. Projected F<sub>2</sub><sup>LN(3)</sup> against x<sub>L</sub> in the three (x, Q²) bins with most x<sub>L</sub> points at each energy. The points are placed on the model,
flux times F<sub>2</sub><sup>π</sup>, at the bin centre in x and Q²; the errors are those of Figure 8. The measurement of this quantity needs no flux model.*

All bins with values and errors: <a href="/meson-structure/analysis/structure-functions/pi_n_f2.csv" target="_self" download>pi_n_f2.csv</a>.

## Limits of this study

- The sample contains one-pion exchange only. Neutrons from fragmentation, Δ and ρ exchange must be subtracted or fitted in data.
- Machine background is not included. It will be studied with the time-frame samples of the same campaign.
- QED radiation and the longitudinal structure function are not in the generator.
- Charm is calculated at the lowest order with its mass and is about 25 % below the HERA charm data for the proton. This changes the expected F<sub>2</sub><sup>π</sup> by up to 8 % and has little effect on the closure and the projected relative errors.
- Bins above x<sub>π</sub> = 0.35 have purities below 0.5, and those below 0.3 are not used. Unfolding or a better neutron energy resolution is needed there.
- The statistical error of the simulated sample is larger than that of the expected data and is not part of the projected errors. A measurement needs a larger simulation.
- The acceptance, luminosity and method errors are taken from the EicC study, not derived for ePIC.

## Reproduction

Code: `analysis/structure-functions`, written with ROOT 6.40 RDataFrame. One pass over the events fills all models.

```bash
python analysis/run.py run-all -c analysis/analysis-2027-01-pi-n.yaml --mode slurm --only structure-functions
```

```bash
python analysis/structure-functions/runner.py --summary --channel pi_n --outdir OUTPUT/structure-functions
```

## References

1. J. D. Sullivan, Phys. Rev. D 5, 1732 (1972).
2. Pion and kaon structure at the Electron-Ion Collider, Eur. Phys. J. A 55, 190 (2019), [arXiv:1907.08218](https://arxiv.org/abs/1907.08218).
3. Pion and kaon structure at the EIC, [arXiv:2102.11788](https://arxiv.org/abs/2102.11788); EIC Yellow Report, [arXiv:2103.05419](https://arxiv.org/abs/2103.05419).
4. EicC projection of the pion and kaon structure functions, Phys. Rev. D 113, 114002 (2026), [arXiv:2512.01720](https://arxiv.org/abs/2512.01720).
5. JAM Collaboration, pion and kaon parton distributions, Phys. Rev. D 114, 014057 (2026), [arXiv:2510.11979](https://arxiv.org/abs/2510.11979).
6. Fantômas pion parton distributions, Phys. Rev. D 112, L071502 (2025), [arXiv:2505.13594](https://arxiv.org/abs/2505.13594).
7. CoSMAO22 pion parton distributions, continuum Schwinger function methods, LHAPDF set `CoSMAO22Pion`.
8. JAM Collaboration, pion flux from leading neutrons, preprint (October 2026), [arXiv:2610.19415](https://arxiv.org/abs/2610.19415).
9. H1 Collaboration, Eur. Phys. J. C 68, 381 (2010).
10. Absorption in leading-neutron production, [arXiv:2011.09515](https://arxiv.org/abs/2011.09515).
11. Absorption at the EIC, [arXiv:2306.09813](https://arxiv.org/abs/2306.09813).
12. H1 and ZEUS Collaborations, combined charm and beauty data, Eur. Phys. J. C 78, 473 (2018), [arXiv:1804.01019](https://arxiv.org/abs/1804.01019).
13. JAM Collaboration, first Monte Carlo analysis of pion parton distributions, [arXiv:1804.01965](https://arxiv.org/abs/1804.01965).

<style>
.vp-doc .formula {
  margin: 1rem 0;
  padding-left: 1.5rem;
  overflow-x: auto;
  font-family: Georgia, 'Times New Roman', serif;
  line-height: 1.8;
}
</style>
