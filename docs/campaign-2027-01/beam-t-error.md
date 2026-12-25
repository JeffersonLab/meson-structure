<script setup>
const sources = {
  '5×41 GeV': '/analysis/campaign-2027-01/beam-t-error/5x41/',
  '9×100 GeV': '/analysis/campaign-2027-01/beam-t-error/9x100/',
  '9×130 GeV': '/analysis/campaign-2027-01/beam-t-error/9x130/',
  '9×275 GeV': '/analysis/campaign-2027-01/beam-t-error/9x275/',
}
</script>

# Beam direction and the −t error

Campaign [2027-01](./campaign-2027-01.md), signal sample (tagged Λ, no background), 100 000 events per beam energy.

How the event-by-event beam proton direction changes −t. Script: `analysis/csv_reco_dis_analysis/beam_t_error.py`.

> The plots count events. The generator weights are not applied: with them the mean Q² at 9×100 GeV is 6.2 instead of 7.6 GeV².

The selector switches the beam energy or shows two energies side by side.

<PlotCompareViewer :sources="sources" default-mode="9×130 GeV">

## Summary

<VerticalComparePlot
  plot-name="01/angle_comparison.png"
  title="angle comparison"
/>

<VerticalComparePlot
  plot-name="01/beam_rotation_sensitivity.png"
  title="beam rotation sensitivity"
/>

## 1D

<VerticalComparePlot
  plot-name="02/beam_lambda_angle.png"
  title="beam lambda angle"
/>

<VerticalComparePlot
  plot-name="02/beam_z_angle.png"
  title="beam z angle"
/>

<VerticalComparePlot
  plot-name="02/beam_z_angle_corrected.png"
  title="beam z angle corrected"
/>

<VerticalComparePlot
  plot-name="02/lambda_pt.png"
  title="lambda pt"
/>

<VerticalComparePlot
  plot-name="02/lambda_pz.png"
  title="lambda pz"
/>

<VerticalComparePlot
  plot-name="02/lambda_z_angle.png"
  title="lambda z angle"
/>

## 2D

<VerticalComparePlot
  plot-name="03/lambda_angle_vs_beam_angle.png"
  title="lambda angle vs beam angle"
/>

<VerticalComparePlot
  plot-name="03/t_diff_vs_lambda_angle.png"
  title="t diff vs lambda angle"
/>

<VerticalComparePlot
  plot-name="03/t_error_vs_beam_error.png"
  title="t error vs beam error"
/>

</PlotCompareViewer>
