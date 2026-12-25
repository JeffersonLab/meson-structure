# Kaon structure function from tagged Λ

Simulation study with campaign 2027-01, clean signal without machine background. Draft of 2026-12-25.

> The results on this page use one million simulated events per beam energy. The remaining nine million generated events per energy are being simulated, those with x<sub>L</sub> > 0.7 first.

## Abstract

We study the measurement of the kaon structure function F<sub>2</sub><sup>K</sup>(x<sub>K</sub>, Q²) at the Electron-Ion Collider with the ePIC detector in
deep inelastic scattering with a leading Λ, e p → e′ Λ X. Events of the one-kaon-exchange process are generated at 5×41, 9×100, 9×130 and 9×275 GeV and passed
through the full detector simulation and the standard reconstruction. The Λ is reconstructed in p π⁻ and in n π⁰. With the JAM 2025 kaon distributions and a kaon flux
fitted to pp → Λ X, 0.22–0.31 nb are produced with x<sub>L</sub> > 0.5, and 1.2–2.9 % of this cross section is reconstructed. For 10 fb<sup>−1</sup> this is
35 000–79 000 events per beam energy, a median statistical error of 2 % in a bin of F<sub>2</sub><sup>K</sup>. The 28 bins that can be used cover 0.001 < x<sub>K</sub> < 0.6 and 3 < Q² < 100 GeV².
The kaon flux is the largest uncertainty: +50 / −27 % from the cutoff of the form used here, and about +70 % with an exponential form. The correction for the detector depends on the flux model by 7–31 % (median per beam energy).

## Introduction

The kaon differs from the pion by its strange quark. Comparing the two shows how the quark mass and the emergence of hadron mass share the momentum between valence quarks and
gluons. Data on the kaon are scarce: the global fits rest on a few kaon-induced Drell-Yan points and on lattice results, and they are reliable for x > 0.1 only [1]. At the
Electron-Ion Collider the proton provides virtual kaons through its fluctuation p → Λ K⁺, and the Λ close to the beam direction marks the event [2–5]. The
process is semi-inclusive: the Λ is measured, the rest of the hadronic state X is summed over.

The Λ is harder to measure than the neutron of the pion channel. It decays after metres of flight, inside the beam-line magnets, and all decay products must be found.

## Formalism

With the beam momenta k (electron) and P (proton), the scattered electron k′, the Λ momentum P<sub>Λ</sub> and q = k − k′:

<div class="formula">
Q² = −q², &nbsp; x = Q² / (2 P·q), &nbsp; y = P·q / P·k, &nbsp; x<sub>L</sub> = P<sub>Λ</sub>·k / P·k, &nbsp; t = (P − P<sub>Λ</sub>)², &nbsp; x<sub>K</sub> = Q² / (2 (P − P<sub>Λ</sub>)·q)
</div>

The tagged structure function F<sub>2</sub><sup>LΛ(3)</sup> is defined by

<div class="formula">
d³σ / (dx dQ² dx<sub>L</sub>) = (4πα² / (x Q⁴)) (1 − y + y²/2) F<sub>2</sub><sup>LΛ(3)</sup>(x, Q², x<sub>L</sub>)
</div>

with the longitudinal structure function set to zero, as in the generator. In one-kaon exchange

<div class="formula">
F<sub>2</sub><sup>LΛ(3)</sup> = ∫ f<sub>K</sub>(x<sub>L</sub>, t) F<sub>2</sub><sup>K</sup>(x<sub>K</sub>, Q²) d|t|,
</div>
<div class="formula">
f<sub>K</sub>(x<sub>L</sub>, t) = (g²/4π) (1/4π) (1 − x<sub>L</sub>) [ |t| + (m<sub>Λ</sub> − m<sub>p</sub>)² ] / ( |t| + m<sub>K</sub>² )² · |F(x<sub>L</sub>, t)|²
</div>

with the coupling g of p Λ K and the form factor F of the vertex. The smallest possible |t| is (1 − x<sub>L</sub>)(m<sub>Λ</sub>² − x<sub>L</sub> m<sub>p</sub>²)/x<sub>L</sub>: 0.27 GeV²
at x<sub>L</sub> = 0.7 and 0.05 GeV² at 0.9. The kaon pole lies at t = m<sub>K</sub>² = 0.24 GeV², so the exchanged kaon is far from its mass shell over most of the range.

## Simulation

| Item | Value |
|---|---|
| Generator | EIC_mesonsf_generator v2.0.0, p → Λ K⁺, 10 million events per beam energy |
| Simulated events | the first 1 million per beam energy |
| Beam effects | 25 mrad crossing angle, momentum spread, divergence and vertex spread of the EIC afterburner |
| Detector | full ePIC geometry in Geant4, which also decays the Λ |
| Reconstruction | EICrecon 1.44 with updated far-forward transfer maps |
| Not included | machine background, QED radiation, Σ⁰ → Λγ, Λ from fragmentation, hadronisation of X |

## Theory input

**Kaon structure function.** The generator uses 0.361 F<sub>2</sub><sup>p</sup>(x<sub>K</sub>, Q²), 1.5–2 times below the kaon fit for x<sub>K</sub> ≤ 0.3, 4 times at 0.5 and 14 times at 0.7. We
use the JAM 2025 kaon distributions [1], with u, d and s at next-to-leading order and charm with its mass, as for the [pion](./pion-neutron.md#theory-input). The continuum Schwinger set CoSMAO22 [6] and the JAM 2025 pion are the alternatives.

![Kaon structure function in the fits and in the generator at Q² = 10 GeV²](/analysis/structure-functions/k_lambda_f2_inputs.png)

*Figure 1. Structure function of the kaon at Q² = 10 GeV². The JAM 2025 set is stated to be reliable for x > 0.1; the pale band is its extrapolation.*

**Kaon flux.** No leading-Λ data exist in deep inelastic scattering. The flux is fixed by pp → Λ X at large x<sub>L</sub>. We use the nonlocal chiral effective theory
with a t-dependent dipole, F = [(Λ<sub>c</sub>² − m<sub>K</sub>²)/(Λ<sub>c</sub>² − t)]² and Λ<sub>c</sub> = 1.1 ± 0.1 GeV [7], and the coupling
g²/4π = 14.0 from SU(3). The change of Λ<sub>c</sub> by ± 0.1 GeV is the flux uncertainty. The alternatives are the Pauli-Villars form with 0.545 GeV [8] and an exponential in the invariant mass
s of the Λ K system, exp[2 (m<sub>p</sub>² − s)/Λ²], with Λ = 1.532 GeV from the JAM parameter script.

![Kaon flux against x_L for four models](/analysis/structure-functions/k_lambda_flux.png)

*Figure 2. Number of K⁺ per proton and unit x<sub>L</sub>, for |t| < 0.9 GeV².*

The flux in the generator, a dipole in the invariant mass with 1.003 GeV, has the x<sub>L</sub> shape of the exponential in s and is about three times lower. Compared with the forms in t it is 2.6 times lower
at x<sub>L</sub> = 0.7, 5.5 times at 0.8 and 25 times at 0.9. Few generated events therefore lie at the large x<sub>L</sub> that the
measurement needs, and those few get large weights. One million events at 9×100 GeV count as 1760 events of equal weight in the bins of F<sub>2</sub><sup>K</sup>.

Every simulated event gets one weight per model, the ratio of model to generator at the true (x<sub>L</sub>, t, x<sub>K</sub>, Q²).

## Reconstruction

**Electron.** The scattered electron is the negative track with the largest E − p<sub>z</sub>. This choice uses no simulation truth. It finds an electron in 95 % of the events at 5×41 GeV
and 98 % at the other energies.

**Λ → p π⁻.** Protons are measured in the B0 tracker, the off-momentum detectors and the Roman Pots, pions mainly in the B0 tracker. We take the EICrecon candidate closest to the Λ mass, within 20 MeV.

**Λ → n π⁰.** The neutron and two photons are measured in the Zero Degree Calorimeter, photons also in the B0 calorimeter. The Λ decay point is not measured. It is found on the line of
flight, where the opening angle of the photons gives the π⁰ mass. The standard algorithm searches up to the Zero Degree Calorimeter at 35.8 m also when a photon was measured in the B0
calorimeter at about 7 m. The search then passes the cluster and fails. We limit the search to the first photon cluster. This finds 2.7 times as many Λ → n π⁰ at 9×100 GeV, 1.8 times as many at 9×130 GeV and 12 % more at 9×275 GeV.

<!--@include: ./tables/k_lambda-candidates.md-->

*Table 1. Λ candidates in the first 100 000 events per beam energy. Percentages refer to the true decays of the same mode.*

The two decay modes cover different energies. Λ → p π⁻ works from 41 to 130 GeV. At 275 GeV the proton and the pion are almost never both measured, and Λ → n π⁰ takes over. Its efficiency of 3.8 % is
limited by the separation of the neutron and photon showers: a study of the Zero Degree Calorimeter with a neural network [9] finds 43–70 % of the Λ inside the
geometric acceptance, which is 35 % at 250 GeV.

![Resolution of the kinematic variables](/analysis/structure-functions/k_lambda_resolution.png)

*Figure 3. Reconstructed against true x<sub>L</sub>, −t, x, Q² and x<sub>K</sub> for the decay mode that dominates at each energy. All distributions are normalised to unit area.*

| 68 % half-width | 5×41 GeV, p π⁻ | 9×100 GeV, p π⁻ | 9×130 GeV, p π⁻ | 9×275 GeV, n π⁰ |
|---|---|---|---|---|
| x<sub>L</sub> | 0.012 | 0.014 | 0.017 | 0.048 |
| −t (GeV²) | 0.026 | 0.051 | 0.060 | 0.113 |
| x, relative | 6.1 % | 9.8 % | 10 % | 9.8 % |
| Q², relative | 1.2 % | 1.8 % | 1.8 % | 1.8 % |
| x<sub>K</sub>, relative | 9.3 % | 14 % | 15 % | 21 % |

The p π⁻ mode measures x<sub>L</sub> three to four times better than a calorimeter, and with it x<sub>K</sub>.

## Event selection and acceptance

| Selection | Value |
|---|---|
| Inelasticity | 0.05 < y < 0.95 |
| Momentum transfer to the Λ | −t < 0.9 GeV² |
| Photon virtuality | 3 < Q² < 300 GeV² |
| Λ mass | ± 20 MeV (p π⁻), ± 80 MeV (n π⁰) |
| Tagged structure function | x<sub>L</sub> > 0.5 |
| Kaon structure function | x<sub>L</sub> > 0.7 |
| Bins that are used | purity ≥ 0.3 and at least 30 effective simulated events |

![Fraction of events with electron and Λ found](/analysis/structure-functions/k_lambda_acceptance.png)

*Figure 4. Fraction of generated events with a reconstructed electron and Λ, both decay modes, against true x<sub>L</sub> and −t.*

At 9×100 GeV the fraction rises from 1 % at −t = 0.4 GeV² to 9 % at 0.9 GeV². The average over −t therefore depends on the slope of the flux in t.

<!--@include: ./tables/k_lambda-yields.md-->

*Table 2. Cross sections in the range x<sub>L</sub> > 0.5 for the JAM kaon and the pp → Λ X flux, expected events and median errors of the bins of F<sub>2</sub><sup>K</sup>.*

## Extraction

The correction is made bin by bin: C = reconstructed / generated events of the same bin. The corrected cross section divided by the cross
section for F<sub>2</sub><sup>K</sup> = 1 with the chosen flux is F<sub>2</sub><sup>K</sup>, averaged over the bin. One half of the sample gives the corrections, the other half serves as data. The first test uses the generator's own physics for both, the second
the JAM input for both. In the third the corrections come from the generator model while the data follow JAM.

![Purity of the bins](/analysis/structure-functions/k_lambda_purity.png)

*Figure 5. Purity: the fraction of events reconstructed in a bin that were generated in it. Bins with less than 0.3 are not used.*

<!--@include: ./tables/k_lambda-closure.md-->

*Table 3. Weighted mean over the bins of extracted / input. In brackets: χ² against 1 and number of bins.*

![Closure test in each bin](/analysis/structure-functions/k_lambda_closure.png)

*Figure 6. Extracted / input F<sub>2</sub><sup>K</sup> in each used bin, ordered by x<sub>K</sub> and Q², for the second and third test of Table 3. Errors are those of the simulated sample.*

With the correction from the same model, the mean over all bins of F<sub>2</sub><sup>K</sup> is 1.06 ± 0.03 for the generator and 1.07 ± 0.03 for JAM. With the two halves exchanged it is 0.97 ± 0.03 and 0.96 ± 0.03.
The deviation changes sign, so it is a fluctuation between the halves; the ratio of two small samples adds about 1.5 %. Taken as one bin, x<sub>L</sub> > 0.5, the test with the generator gives 1.05 ± 0.04, 0.98 ± 0.03, 1.07 ± 0.04 and
1.00 ± 0.05 for the four beam energies, on average 1.02 ± 0.02, and with the JAM input 1.03 ± 0.05, 0.99 ± 0.04, 1.08 ± 0.05 and 1.00 ± 0.06, on average 1.01 ± 0.02.

The third test shows the dependence on the model: at 9×100 GeV the correction from the generator gives a result 16 ± 5 % too high. The change of the correction with each flux, as the median over the bins, is:

| Beams (GeV) | cutoff 1.0 / 1.2 GeV | Pauli-Villars | exponential in s |
|---|---|---|---|
| 5×41 | +1 / −1 % | −7 % | +3 % |
| 9×100 | −7 / +6 % | +27 % | −15 % |
| 9×130 | −2 / +2 % | +9 % | +9 % |
| 9×275 | −1 / +1 % | +2 % | +31 % |

*Table 4. Change of the detector correction with the flux model. The kaon structure function (JAM or continuum Schwinger) changes it by 1 % or less in the median.*

Two effects cause this. At 9×100 GeV the efficiency depends strongly on −t, and the models differ in their t slope. At 9×275 GeV the x<sub>L</sub> resolution of the calorimeter
brings events from lower x<sub>L</sub> above the cut at 0.7: 15 % of the selected events with the flux used here, 31 % with the exponential in s. The efficiency itself changes by 2 % or less there. More simulated events do not reduce either effect. A correction in bins of −t, and a flux adjusted to the measured x<sub>L</sub> and t distributions, will reduce them; both need the larger sample.

## Uncertainties

| Source | Size | Origin |
|---|---|---|
| Statistical, 10 fb<sup>−1</sup> | 0.8–4 % per bin, median 2 % | this analysis |
| Correction, dependence on the model | median 7 % at 5×41, 27 % at 9×100, 13 % at 9×130, 31 % at 9×275 GeV | this analysis: largest change among four fluxes and two F<sub>2</sub><sup>K</sup> |
| Acceptance | 8 % | EicC study [5] |
| Luminosity | 3 % | EicC study [5] |
| Method | 2 % | EicC study [5] |
| Λ from Σ⁰ → Λγ | 5 % | EicC study [5] |
| Kaon flux | +50 / −27 % | cutoff 1.1 ± 0.1 GeV |
| Kaon flux, Pauli-Villars form | −14 % | this analysis |
| Kaon flux, exponential in s | about +70 % | this analysis |
| Absorption, not included | 20–30 % near Q² = 5 GeV² | estimate from [10] |

The spread between the forms of the flux depends on x<sub>L</sub>. Relative to the form used here, the fluxes integrated over |t| < 0.9 GeV² are:

| x<sub>L</sub> | cutoff 1.0 / 1.2 GeV | Pauli-Villars | exponential in s | generator |
|---|---|---|---|---|
| 0.6 | 0.61 / 1.47 | 1.51 | 2.03 | 0.67 |
| 0.7 | 0.64 / 1.41 | 1.28 | 1.18 | 0.39 |
| 0.8 | 0.67 / 1.36 | 1.14 | 0.53 | 0.18 |
| 0.9 | 0.69 / 1.33 | 1.07 | 0.09 | 0.04 |

*Table 5. Kaon fluxes relative to the t-dependent dipole with 1.1 GeV.*

The forms in t agree within their cutoff errors. The exponential in s falls ten times below them at x<sub>L</sub> = 0.9. The x<sub>L</sub> distribution of the measured Λ separates these
forms, so the flux should be fitted together with F<sub>2</sub><sup>K</sup>, as JAM does for the pion. The flux error is common to all points at the same x<sub>L</sub>. The ratio F<sub>2</sub><sup>K</sup>(x<sub>K</sub>, Q²) between bins, and the comparison of beam energies, are
affected less. A measurement of leading Λ over the full x<sub>L</sub> and t range at ePIC would itself fix the flux.

## Results

![Projected kaon structure function](/analysis/structure-functions/k_lambda_f2_meson.png)

*Figure 7. Projected F<sub>2</sub><sup>K</sup> for 10 fb<sup>−1</sup> per beam energy. The points are placed on the JAM 2025 input at the bin centre; the errors are statistical, model
dependence, acceptance, luminosity, method and Σ⁰ in quadrature. The flux error is not included. Points of different energies are shifted sideways for visibility.*

The 9×275 GeV data go down to x<sub>K</sub> = 0.001, the 5×41 GeV data up to 0.6. The 5×41 GeV data have the smallest errors, 12–15 % per bin.
For x<sub>K</sub> > 0.01 JAM and the continuum Schwinger prediction differ by at most 16 %, about the size of the smallest projected errors. At x<sub>K</sub> = 0.005 the continuum Schwinger prediction is 1.5 times JAM; the projected error of the 9×130 GeV point is 13 %. The flux error comes on top of these numbers.

![Projected tagged structure function](/analysis/structure-functions/k_lambda_f2_tagged.png)

*Figure 8. Projected F<sub>2</sub><sup>LΛ(3)</sup> against x<sub>L</sub> in the (x, Q²) bins with most x<sub>L</sub> points at each energy. The points are placed on the model,
flux times F<sub>2</sub><sup>K</sup>, at the bin centre in x and Q²; the errors are those of Figure 7. The measurement of this quantity needs no flux model.*

All bins with values and errors: <a href="/meson-structure/analysis/structure-functions/k_lambda_f2.csv" target="_self" download>k_lambda_f2.csv</a>.

## Limits of this study

- One million simulated events per energy leave 490–1760 effective events in the F<sub>2</sub><sup>K</sup> bins. The reach at Q² > 30 GeV² and x<sub>K</sub> > 0.6 is limited by the simulated sample; the expected data reach further.
- The correction for the detector is averaged over −t. Its dependence on the flux model, up to 50 % in one bin at 9×275 GeV, is the largest experimental uncertainty.
- The flux of the generator is lower than the fitted ones at large x<sub>L</sub>. Reweighting corrects the mean and increases the statistical error of the simulation.
- The sample contains p → Λ K⁺ only. Λ from Σ⁰ decay, from fragmentation and from K* exchange must be subtracted or fitted in data.
- Machine background is not included. It will be studied with the time-frame samples of the same campaign.
- QED radiation and the longitudinal structure function are not in the generator.
- The acceptance, luminosity, method and Σ⁰ errors are taken from the EicC study, not derived for ePIC.

## Reproduction

Code: `analysis/structure-functions`, written with ROOT 6.40 RDataFrame. One pass over the events fills all models.

```bash
python analysis/run.py run-all -c analysis/analysis-2027-01-k-lambda.yaml --mode slurm --only structure-functions
```

```bash
python analysis/structure-functions/runner.py --summary --channel k_lambda --outdir OUTPUT/structure-functions
```

## References

1. JAM Collaboration, pion and kaon parton distributions, Phys. Rev. D 114, 014057 (2026), [arXiv:2510.11979](https://arxiv.org/abs/2510.11979).
2. J. D. Sullivan, Phys. Rev. D 5, 1732 (1972).
3. Pion and kaon structure at the Electron-Ion Collider, Eur. Phys. J. A 55, 190 (2019), [arXiv:1907.08218](https://arxiv.org/abs/1907.08218).
4. Pion and kaon structure at the EIC, [arXiv:2102.11788](https://arxiv.org/abs/2102.11788); EIC Yellow Report, [arXiv:2103.05419](https://arxiv.org/abs/2103.05419).
5. EicC projection of the pion and kaon structure functions, Phys. Rev. D 113, 114002 (2026), [arXiv:2512.01720](https://arxiv.org/abs/2512.01720).
6. CoSMAO22 kaon parton distributions, continuum Schwinger function methods, LHAPDF set `CoSMAO22Kaon`.
7. Nonlocal chiral effective theory, cutoffs from pp → Λ X, Phys. Rev. D 100, 094026 (2019), [arXiv:1907.08551](https://arxiv.org/abs/1907.08551).
8. Pauli-Villars regularisation, Phys. Rev. D 94, 094035 (2016), [arXiv:1610.03333](https://arxiv.org/abs/1610.03333).
9. Λ → n π⁰ in the ePIC Zero Degree Calorimeter, Phys. Rev. D 111, 092013 (2025), [arXiv:2412.12346](https://arxiv.org/abs/2412.12346).
10. Absorption at the EIC, [arXiv:2306.09813](https://arxiv.org/abs/2306.09813).

<style>
.vp-doc .formula {
  margin: 1rem 0;
  padding-left: 1.5rem;
  overflow-x: auto;
  font-family: Georgia, 'Times New Roman', serif;
  line-height: 1.8;
}
</style>
