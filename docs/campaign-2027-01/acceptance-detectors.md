<script setup>
const sources = {
  '5×41 GeV': '/analysis/campaign-2027-01/acceptance-detectors/5x41/',
  '9×100 GeV': '/analysis/campaign-2027-01/acceptance-detectors/9x100/',
  '9×130 GeV': '/analysis/campaign-2027-01/acceptance-detectors/9x130/',
  '9×275 GeV': '/analysis/campaign-2027-01/acceptance-detectors/9x275/',
}
</script>

# Decay products by detector

Campaign [2027-01](./campaign-2027-01.md), signal sample (tagged Λ, no background), 100 000 events per beam energy.

Proton and π⁻ kinematics for the decay products seen in B0, the Roman Pots and LFHCAL, the decay vertex position, and reconstructed against true DIS variables. The decays of secondary Λ made in the detector material are included (`lam_is_first` = 0 in `acceptance_ppim`). Script: `analysis/antonio_scripts`.

> The plots count events. The generator weights are not applied: with them the mean Q² at 9×100 GeV is 6.2 instead of 7.6 GeV².

The selector switches the beam energy or shows two energies side by side.

<PlotCompareViewer :sources="sources" default-mode="9×130 GeV">

## Proton

<VerticalComparePlot
  plot-name="01/prot_B0.png"
  title="prot B0"
/>

<VerticalComparePlot
  plot-name="01/prot_LFHCAL.png"
  title="prot LFHCAL"
/>

<VerticalComparePlot
  plot-name="01/prot_RP.png"
  title="prot RP"
/>

## π⁻

<VerticalComparePlot
  plot-name="02/LFHCAL.png"
  title="LFHCAL"
/>

<VerticalComparePlot
  plot-name="02/pi_min_B0.png"
  title="pi min B0"
/>

<VerticalComparePlot
  plot-name="02/pi_min_RP.png"
  title="pi min RP"
/>

## Decay vertex

<VerticalComparePlot
  plot-name="03/pimin_p_vs_z.png"
  title="pimin p vs z"
/>

<VerticalComparePlot
  plot-name="03/pimin_theta_vs_z.png"
  title="pimin theta vs z"
/>

<VerticalComparePlot
  plot-name="03/prot_p_vs_z.png"
  title="prot p vs z"
/>

<VerticalComparePlot
  plot-name="03/prot_theta_vs_z.png"
  title="prot theta vs z"
/>

## Reconstructed against true DIS variables

<VerticalComparePlot
  plot-name="04/reco_dis_reco_vs_true.png"
  title="reco dis reco vs true"
/>

</PlotCompareViewer>
