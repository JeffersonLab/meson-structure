<script setup>
const sources = {
  '5×41 GeV': '/analysis/campaign-2026-12/multicalo-lambda/5x41/',
  '9×100 GeV': '/analysis/campaign-2026-12/multicalo-lambda/9x100/',
  '9×130 GeV': '/analysis/campaign-2026-12/multicalo-lambda/9x130/',
  '9×275 GeV': '/analysis/campaign-2026-12/multicalo-lambda/9x275/',
}
</script>

# Λ → n π⁰ in the ZDC

Campaign [2026-12](./campaign-2026-12.md), signal sample (K⁺Λ, no background), 100 000 events per beam energy.

Λ reconstructed from the neutral decay in the zero-degree calorimeter: spectra, efficiency, kinematic coverage and projected relative errors. Script: `analysis/multicalo-lambda` as it was before the refactoring into `analysis/kaon-lambda`, with the collection names of EICrecon 1.44.

The selector switches the beam energy or shows two energies side by side.

<PlotCompareViewer :sources="sources" default-mode="9×130 GeV">

## Plots

<VerticalComparePlot
  plot-name="01/angledistrib_lambda_cos_sinphi_testall_calocalib_verification.png"
  title="angledistrib lambda cos sinphi testall calocalib verification"
/>

<VerticalComparePlot
  plot-name="01/epsilon_vs_energy_testall_calocalib_verification.png"
  title="epsilon vs energy testall calocalib verification"
/>

<VerticalComparePlot
  plot-name="01/kinematics_xB_Q2_testall_calocalib_verification.png"
  title="kinematics xB Q2 testall calocalib verification"
/>

<VerticalComparePlot
  plot-name="01/kinematics_xK_Q2_testall_calocalib_verification.png"
  title="kinematics xK Q2 testall calocalib verification"
/>

<VerticalComparePlot
  plot-name="01/relerr_xB_Q2_testall_calocalib_verification_L1fb_linQ2.png"
  title="relerr xB Q2 testall calocalib verification L1fb linQ2"
/>

<VerticalComparePlot
  plot-name="01/relerr_xK_Q2_testall_calocalib_verification_L1fb_linQ2.png"
  title="relerr xK Q2 testall calocalib verification L1fb linQ2"
/>

<VerticalComparePlot
  plot-name="01/spectrum_testall_calocalib_verification.png"
  title="spectrum testall calocalib verification"
/>

</PlotCompareViewer>
