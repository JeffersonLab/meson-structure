# Kaon structure function from tagged Λ

Simulation study with campaign 2027-01, clean signal without machine background. Draft of 2026-12-26.

## Abstract

We study the measurement of the kaon structure function F<sub>2</sub><sup>K</sup>(x<sub>K</sub>, Q²) at the Electron-Ion Collider with the ePIC detector in
deep inelastic scattering with a leading Λ, e p → e′ Λ X. Events of the one-kaon-exchange process are generated at 5×41, 9×100, 9×130 and 9×275 GeV and passed
through the full detector simulation and the standard reconstruction. The Λ is reconstructed in p π⁻ and in n π⁰. With the JAM 2025 kaon distributions and a kaon flux
fitted to pp → Λ X, 0.22–0.31 nb are produced with x<sub>L</sub> > 0.5, and 1.2–2.9 % of this cross section is reconstructed. For 10 fb<sup>−1</sup> this is
35 000–79 000 events per beam energy, a median statistical error of 1.8 % in a bin of F<sub>2</sub><sup>K</sup>. The 28 bins that can be used with one million simulated events per beam energy cover 0.001 < x<sub>K</sub> < 0.6 and 3 < Q² < 100 GeV².
The kaon flux is the largest uncertainty: +50 / −27 % from the cutoff of the form used here, and about +70 % with an exponential form. The correction for the detector depends on the flux model by 7–31 % (median per beam energy). When the flux in the simulation is adjusted to the measured x<sub>L</sub> and t distributions, 2–3 % remain. At 9×275 GeV this adjustment needs a larger simulated sample than the present one.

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
| Simulated events | the first 1 million per beam energy, without any selection |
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
measurement needs, and those few get large weights. The reconstructed events in the bins of F<sub>2</sub><sup>K</sup> count as 490 (9×275 GeV) to 1760 (9×100 GeV) events of equal weight.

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

*Figure 3. Reconstructed against true x<sub>L</sub>, −t, x, Q² and x<sub>K</sub> for the decay mode that dominates at each energy. All distributions have the weights of the JAM kaon and the chiral flux and are normalised to unit area.*

| 68 % half-width | 5×41 GeV, p π⁻ | 9×100 GeV, p π⁻ | 9×130 GeV, p π⁻ | 9×275 GeV, n π⁰ |
|---|---|---|---|---|
| x<sub>L</sub> | 0.013 | 0.016 | 0.019 | 0.058 |
| −t (GeV²) | 0.023 | 0.048 | 0.058 | 0.090 |
| x, relative | 6.4 % | 11 % | 11 % | 11 % |
| Q², relative | 1.2 % | 1.8 % | 1.9 % | 1.9 % |
| x<sub>K</sub>, relative | 12 % | 16 % | 17 % | 30 % |

At the same beam energy the p π⁻ mode measures x<sub>L</sub> three to five times better than the n π⁰ mode, and with it x<sub>K</sub>.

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
Both halves follow the same model, so the difference between them is statistical; the ratio of two small samples adds about 1.5 % to both numbers. The errors are those of the simulated sample, 9–35 % per bin, and many bins have fewer than 100 effective events. At 9×275 GeV
one bin of 36 effective events is 2.2 ± 0.35 and makes most of the χ². Taken as one bin, x<sub>L</sub> > 0.5, the test with the JAM input gives 1.03 ± 0.05, 0.99 ± 0.04, 1.08 ± 0.05 and 1.00 ± 0.06 for the four beam energies.

The third test shows the dependence on the model. Compared with the second test, the correction from the generator raises the mean by 15 % at 9×100 GeV and lowers it by 22 % at 9×275 GeV. Two effects cause this.
At 9×100 GeV the efficiency depends strongly on −t, and the models differ in their t slope. At 9×275 GeV the x<sub>L</sub> resolution of the calorimeter brings events from lower x<sub>L</sub> above the
cut at 0.7: 15 % of the selected events with the flux used here, 31 % with the exponential in s.

### Adjustment of the flux in the simulation

The measured distribution of x<sub>L</sub> and −t contains the information that the correction needs. The weights of the simulated events are multiplied by

<div class="formula">
exp( c<sub>0</sub> + c<sub>1</sub> u + c<sub>2</sub> v + c<sub>3</sub> u² + c<sub>4</sub> v² + c<sub>5</sub> u v ), &nbsp; u = (x<sub>L</sub> − 0.8) / 0.1, &nbsp; v = (−t − 0.4 GeV²) / (0.2 GeV²)
</div>

with the true x<sub>L</sub> and t of the event. The six coefficients are fitted to the reconstructed distribution in 10 × 10 bins, 0.5 < x<sub>L</sub> < 1 and −0.1 < −t < 0.9 GeV². The correction is then calculated
with these weights. The normalisation of the flux does not enter the correction. It stays an uncertainty of F<sub>2</sub><sup>K</sup>.

To test the method, pseudo-data are made with each flux and each F<sub>2</sub><sup>K</sup>, while the simulation starts from the nominal flux. The difference between the adjusted correction and the one of the pseudo-data's own model
is what remains of the model dependence:

| Beams (GeV) | Pauli-Villars | exponential in s | largest of all models, median | same, worst bin |
|---|---|---|---|---|
| 5×41 | −7 → 0 % | +3 → −2 % | 7 → 2 % | 10 → 3 % |
| 9×100 | +27 → 0 % | −15 → +2 % | 27 → 3 % | 36 → 6 % |
| 9×130 | +9 → 0 % | +9 → −2 % | 13 → 2 % | 30 → 3 % |
| 9×275 | +2 → 0 % | +31 → 0 % | 31 → 2 % | 50 → 7 % |

*Table 4. Change of the correction with the model, before → after the adjustment. The first two columns are medians over the bins. The models are four fluxes, the continuum Schwinger kaon and the JAM pion.*

![Model dependence of the correction before and after the adjustment](/analysis/structure-functions/k_lambda_model_dependence.png)

*Figure 7. Largest change of the correction among the models of Table 4, for each used bin of F<sub>2</sub><sup>K</sup>, on a logarithmic scale.*

The largest remaining changes, 6–7 %, come from the shape of F<sub>2</sub><sup>K</sup>, which the fit does not change.
The statistical error of the fit for 10 fb<sup>−1</sup> changes the correction by about 1 % or less.

In this test the pseudo-data and the simulation share their events, so that no fluctuation hides a bias. The second test uses independent halves of the sample:

<!--@include: ./tables/k_lambda-adjusted.md-->

*Table 5. Corrected pseudo-data / input, weighted mean over the bins of F<sub>2</sub><sup>K</sup>, before → after the adjustment. The columns are the models of the pseudo-data. The two numbers are the two assignments of the halves.
The error is the statistical one of a single number, without the fit.*

At 9×100 GeV the adjustment removes the shift of 27 % for the Pauli-Villars flux and of 12–15 % for the two models with the exponential shape. At 5×41, 9×100 and 9×130 GeV the adjusted results agree with 1 within about two standard deviations, 5–7 % each.
At 9×275 GeV they do not: with the same model in both halves the results are 1.52 and 0.77, further from 1 than without the adjustment. The two halves also move apart at 9×100 GeV, from 1.01 / 1.01 to 0.92 / 1.07. The likely cause is the size of the halves: each has few reconstructed events at large x<sub>L</sub>, and the fit can follow their fluctuations.
The model dependence of 2 % quoted for 9×275 GeV is what the method reaches without these fluctuations. It assumes a simulated sample several times larger.

## Uncertainties

| Source | Size | Origin |
|---|---|---|
| Statistical, 10 fb<sup>−1</sup> | 0.8–4 % per bin, median 1.8 % | this analysis |
| Correction, dependence on the model | median 2–3 % at each beam energy, up to 7 % in one bin; at 9×275 GeV only with a larger simulated sample | this analysis, flux adjusted to the data; largest change among four fluxes and two F<sub>2</sub><sup>K</sup> |
| Correction, fit of the flux | 1 % or less | this analysis, for the data of 10 fb<sup>−1</sup> |
| Simulated sample, not included | 4–17 % per bin | one million events per beam energy |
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

*Table 6. Kaon fluxes relative to the t-dependent dipole with 1.1 GeV.*

The forms in t agree within their cutoff errors. The exponential in s falls ten times below them at x<sub>L</sub> = 0.9. The x<sub>L</sub> distribution of the measured Λ separates these
forms, so the flux should be fitted together with F<sub>2</sub><sup>K</sup>, as JAM does for the pion. The flux error is common to all points at the same x<sub>L</sub>. The ratio F<sub>2</sub><sup>K</sup>(x<sub>K</sub>, Q²) between bins, and the comparison of beam energies, are
affected less. A measurement of leading Λ over the full x<sub>L</sub> and t range at ePIC would itself fix the flux.

## Results

![Projected kaon structure function](/analysis/structure-functions/k_lambda_f2_meson.png)

*Figure 8. Projected F<sub>2</sub><sup>K</sup> for 10 fb<sup>−1</sup> per beam energy. The points are placed on the JAM 2025 input at the bin centre; the errors are statistical, model
dependence after the adjustment, its fit error, acceptance, luminosity, method and Σ⁰ in quadrature. The flux error is not included. Points of different energies are shifted sideways for visibility. At 9×275 GeV the model dependence assumes a larger simulated sample, see Table 5.*

The 9×275 GeV data go down to x<sub>K</sub> = 0.001, the 5×41 and 9×100 GeV data up to 0.6. The projected error is 10–12 % per bin, of which 10 % are the acceptance, luminosity, method and Σ⁰ errors taken from the EicC study.
For x<sub>K</sub> > 0.01 JAM and the continuum Schwinger prediction differ by at most 16 %, up to one and a half projected errors. At x<sub>K</sub> = 0.005 the continuum Schwinger prediction is 1.5 times JAM, about four projected errors. The flux error comes on top of these numbers.

![Projected tagged structure function](/analysis/structure-functions/k_lambda_f2_tagged.png)

*Figure 9. Projected F<sub>2</sub><sup>LΛ(3)</sup> against x<sub>L</sub> in the (x, Q²) bins with most x<sub>L</sub> points at each energy. The points are placed on the model,
flux times F<sub>2</sub><sup>K</sup>, at the bin centre in x and Q²; the errors are those of Figure 8. The measurement of this quantity needs no flux model.*

The error at x<sub>L</sub> > 0.9 is large because the exponential in s has ten times fewer events there, and most of the reconstructed ones then come from lower x<sub>L</sub>.

All bins with values and errors: <a href="/meson-structure/analysis/structure-functions/k_lambda_f2.csv" target="_self" download>k_lambda_f2.csv</a>.

## Limits of this study

- One million simulated events per beam energy limit the reach. No bin at Q² > 100 GeV² or x<sub>K</sub> > 0.6 passes the selection of bins, most of them because they have fewer than 30 effective events. The expected data reach further.
- The statistical error of the simulated sample, 4–17 % per bin, is not part of the projected errors. A measurement needs a simulation several times larger than the data.
- At 9×275 GeV the adjustment of the flux is not stable with the present sample.
- The adjustment of the flux was tested with six models. A flux with a structure in x<sub>L</sub> or t that a second-order polynomial cannot follow would leave a larger error.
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

```bash
python analysis/structure-functions/flux_adjustment.py EXTRACT_DIR RESULTS_DIR SKIM_DIR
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
