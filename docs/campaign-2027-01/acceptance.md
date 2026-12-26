<script setup>
const sources = {
  '5×41 GeV': '/analysis/campaign-2027-01/acceptance/5x41/',
  '9×100 GeV': '/analysis/campaign-2027-01/acceptance/9x100/',
  '9×130 GeV': '/analysis/campaign-2027-01/acceptance/9x130/',
  '9×275 GeV': '/analysis/campaign-2027-01/acceptance/9x275/',
}
</script>

# Acceptance of the Λ decay products

Campaign [2027-01](./campaign-2027-01.md), signal sample (tagged Λ, no background), 100 000 events per beam energy.

Where the proton and the π⁻ of Λ → p π⁻ leave hits, from the `acceptance_ppim*` CSV tables. The decays of secondary Λ made in the detector material are included (`lam_is_first` = 0 in `acceptance_ppim`). Script: `analysis/acceptance`.

> The plots count events. The generator weights are not applied: with them the mean Q² at 9×100 GeV is 6.2 instead of 7.6 GeV².

The selector switches the beam energy or shows two energies side by side.

<PlotCompareViewer :sources="sources" default-mode="9×130 GeV">

## Hits per detector

<VerticalComparePlot
  plot-name="01/calorimeter_hits_column.png"
  title="calorimeter hits column"
/>

<VerticalComparePlot
  plot-name="01/pion_calorimeter_pie.png"
  title="pion calorimeter pie"
/>

<VerticalComparePlot
  plot-name="01/proton_calorimeter_pie.png"
  title="proton calorimeter pie"
/>

<VerticalComparePlot
  plot-name="01/tracker_hits_column.png"
  title="tracker hits column"
/>

<VerticalComparePlot
  plot-name="01/tracker_hits_pie.png"
  title="tracker hits pie"
/>

## Proton hit positions

<VerticalComparePlot
  plot-name="02/proton_hits_2d.png"
  title="proton hits 2d"
/>

## π⁻ hit positions

<VerticalComparePlot
  plot-name="03/pion_hits_2d.png"
  title="pion hits 2d"
/>

</PlotCompareViewer>
