<script setup>
const sources = {
  '9×100 GeV': '/analysis/campaign-2027-01/zdc-lambda/9x100/',
  '9×130 GeV': '/analysis/campaign-2027-01/zdc-lambda/9x130/',
  '9×275 GeV': '/analysis/campaign-2027-01/zdc-lambda/9x275/',
}
</script>

# Λ → n π⁰ in the far-forward calorimeters

Campaign [2027-01](./campaign-2027-01.md), signal sample (tagged Λ) and the same events in 200 ns frames with machine background, 30 000 events per beam energy.

EICrecon Λ candidates from a neutron and two photons in the zero-degree and B0 calorimeters, in the signal sample and in the 200 ns frames with machine background. Script: `analysis/kaon-lambda/run_reconstruction.py`.

The selector switches the beam energy or shows two energies side by side.

<PlotCompareViewer :sources="sources" default-mode="9×130 GeV">

## Yield and purity after each cut, 9×275 GeV

The cuts were tuned at 9×275 GeV. With 30 000 events 0 candidates are left after all cuts at 9×100 GeV and 1 at 9×130 GeV, so the plots with cuts are shown for 9×275 GeV only.

### truth cutflow mixed

![truth cutflow mixed](/analysis/campaign-2027-01/zdc-lambda/9x275/01/truth_cutflow_mixed.png)

### truth cutflow signal

![truth cutflow signal](/analysis/campaign-2027-01/zdc-lambda/9x275/01/truth_cutflow_signal.png)

## Candidates

<VerticalComparePlot
  plot-name="02/E.png"
  title="E"
/>

<VerticalComparePlot
  plot-name="02/eta.png"
  title="eta"
/>

<VerticalComparePlot
  plot-name="02/lambda_mc_endpoint_flight_length_m.png"
  title="lambda mc endpoint flight length m"
/>

<VerticalComparePlot
  plot-name="02/lambda_mc_endpoint_r_m.png"
  title="lambda mc endpoint r m"
/>

<VerticalComparePlot
  plot-name="02/lambda_mc_endpoint_z_m.png"
  title="lambda mc endpoint z m"
/>

<VerticalComparePlot
  plot-name="02/mass.png"
  title="mass"
/>

<VerticalComparePlot
  plot-name="02/pi0_E.png"
  title="pi0 E"
/>

<VerticalComparePlot
  plot-name="02/pi0_all_gamma_pairs_mass.png"
  title="pi0 all gamma pairs mass"
/>

<VerticalComparePlot
  plot-name="02/pi0_eta.png"
  title="pi0 eta"
/>

<VerticalComparePlot
  plot-name="02/pi0_mass.png"
  title="pi0 mass"
/>

<VerticalComparePlot
  plot-name="02/pi0_pt.png"
  title="pi0 pt"
/>

<VerticalComparePlot
  plot-name="02/pi0_theta_mrad.png"
  title="pi0 theta mrad"
/>

<VerticalComparePlot
  plot-name="02/xL.png"
  title="xL"
/>

## Candidates after all cuts, 9×275 GeV

### E

![E](/analysis/campaign-2027-01/zdc-lambda/9x275/03/E.png)

### eta

![eta](/analysis/campaign-2027-01/zdc-lambda/9x275/03/eta.png)

### mass

![mass](/analysis/campaign-2027-01/zdc-lambda/9x275/03/mass.png)

### minus t

![minus t](/analysis/campaign-2027-01/zdc-lambda/9x275/03/minus_t.png)

### pi0 daughter mass GeV

![pi0 daughter mass GeV](/analysis/campaign-2027-01/zdc-lambda/9x275/03/pi0_daughter_mass_GeV.png)

### pt

![pt](/analysis/campaign-2027-01/zdc-lambda/9x275/03/pt.png)

### theta gg mrad

![theta gg mrad](/analysis/campaign-2027-01/zdc-lambda/9x275/03/theta_gg_mrad.png)

### theta lambda mrad

![theta lambda mrad](/analysis/campaign-2027-01/zdc-lambda/9x275/03/theta_lambda_mrad.png)

### xL

![xL](/analysis/campaign-2027-01/zdc-lambda/9x275/03/xL.png)

### z lambda reco m

![z lambda reco m](/analysis/campaign-2027-01/zdc-lambda/9x275/03/z_lambda_reco_m.png)

## Events with the decay products found

<VerticalComparePlot
  plot-name="04/g_multiplicity.png"
  title="g multiplicity"
/>

<VerticalComparePlot
  plot-name="04/lambda_candidate_xb_q2.png"
  title="lambda candidate xb q2"
/>

<VerticalComparePlot
  plot-name="04/n_multiplicity.png"
  title="n multiplicity"
/>

<VerticalComparePlot
  plot-name="04/neutron_plus_one_gamma_xb_q2.png"
  title="neutron plus one gamma xb q2"
/>

<VerticalComparePlot
  plot-name="04/neutron_plus_two_gamma_xb_q2.png"
  title="neutron plus two gamma xb q2"
/>

<VerticalComparePlot
  plot-name="04/one_gamma_xb_q2.png"
  title="one gamma xb q2"
/>

<VerticalComparePlot
  plot-name="04/one_neutron_xb_q2.png"
  title="one neutron xb q2"
/>

<VerticalComparePlot
  plot-name="04/pi0_best_pair_xb_q2.png"
  title="pi0 best pair xb q2"
/>

<VerticalComparePlot
  plot-name="04/pi0_mass_window_xb_q2.png"
  title="pi0 mass window xb q2"
/>

<VerticalComparePlot
  plot-name="04/triple_xb_q2.png"
  title="triple xb q2"
/>

<VerticalComparePlot
  plot-name="04/two_gamma_xb_q2.png"
  title="two gamma xb q2"
/>

## Generated Λ

<VerticalComparePlot
  plot-name="05/E.png"
  title="E"
/>

<VerticalComparePlot
  plot-name="05/E_vs_minus_t.png"
  title="E vs minus t"
/>

<VerticalComparePlot
  plot-name="05/E_vs_pt.png"
  title="E vs pt"
/>

<VerticalComparePlot
  plot-name="05/E_vs_theta_mrad.png"
  title="E vs theta mrad"
/>

<VerticalComparePlot
  plot-name="05/eta.png"
  title="eta"
/>

<VerticalComparePlot
  plot-name="05/lambda_mc_endpoint_flight_length_m.png"
  title="lambda mc endpoint flight length m"
/>

<VerticalComparePlot
  plot-name="05/lambda_mc_endpoint_r_m.png"
  title="lambda mc endpoint r m"
/>

<VerticalComparePlot
  plot-name="05/lambda_mc_endpoint_z_m.png"
  title="lambda mc endpoint z m"
/>

<VerticalComparePlot
  plot-name="05/lambda_mc_endpoint_z_vs_r.png"
  title="lambda mc endpoint z vs r"
/>

<VerticalComparePlot
  plot-name="05/minus_t.png"
  title="minus t"
/>

<VerticalComparePlot
  plot-name="05/pt.png"
  title="pt"
/>

<VerticalComparePlot
  plot-name="05/theta_mrad.png"
  title="theta mrad"
/>

<VerticalComparePlot
  plot-name="05/xL.png"
  title="xL"
/>

<VerticalComparePlot
  plot-name="05/xL_vs_minus_t.png"
  title="xL vs minus t"
/>

## Background particles by source

<VerticalComparePlot
  plot-name="06/energy_by_source.png"
  title="energy by source"
/>

<VerticalComparePlot
  plot-name="06/eta_by_source.png"
  title="eta by source"
/>

<VerticalComparePlot
  plot-name="06/pdg_composition_2000.png"
  title="particle types, synchrotron radiation"
/>

<VerticalComparePlot
  plot-name="06/pdg_composition_3000.png"
  title="particle types, electron beam-gas"
/>

<VerticalComparePlot
  plot-name="06/pdg_composition_4000.png"
  title="particle types, electron Coulomb scattering"
/>

<VerticalComparePlot
  plot-name="06/pdg_composition_5000.png"
  title="particle types, electron Touschek scattering"
/>

<VerticalComparePlot
  plot-name="06/pdg_composition_6000.png"
  title="particle types, proton beam-gas"
/>

<VerticalComparePlot
  plot-name="06/phi_by_source.png"
  title="phi by source"
/>

<VerticalComparePlot
  plot-name="06/pt_by_source.png"
  title="pt by source"
/>

<VerticalComparePlot
  plot-name="06/r_by_source.png"
  title="r by source"
/>

<VerticalComparePlot
  plot-name="06/theta_by_source.png"
  title="theta by source"
/>

<VerticalComparePlot
  plot-name="06/vz_by_source.png"
  title="vz by source"
/>

</PlotCompareViewer>
