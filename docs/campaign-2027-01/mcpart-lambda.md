<script setup>
const sources = {
  '5×41 GeV': '/analysis/campaign-2027-01/mcpart-lambda/5x41/',
  '9×100 GeV': '/analysis/campaign-2027-01/mcpart-lambda/9x100/',
  '9×130 GeV': '/analysis/campaign-2027-01/mcpart-lambda/9x130/',
  '9×275 GeV': '/analysis/campaign-2027-01/mcpart-lambda/9x275/',
}
</script>

# Λ decays in the simulation

Campaign [2027-01](./campaign-2027-01.md), signal sample (tagged Λ, no background), 100 000 events per beam energy.

Λ kinematics, decay channels and decay points from the Geant4 particle record (`mcpart_lambda` CSV table). Every Λ of the record is plotted: the generated one of each event (`lam_is_first` = 1) and the secondary Λ made in the detector material, most of them below 10 GeV. Script: `analysis/csv_mcpart_lambda`.

> The plots count events. The generator weights are not applied: with them the mean Q² at 9×100 GeV is 6.2 instead of 7.6 GeV².

The selector switches the beam energy or shows two energies side by side.

<PlotCompareViewer :sources="sources" default-mode="9×130 GeV">

## Distributions

<VerticalComparePlot
  plot-name="01/decay_channels.png"
  title="decay channels"
/>

<VerticalComparePlot
  plot-name="01/hist_lam_decay_r.png"
  title="lam decay r"
/>

<VerticalComparePlot
  plot-name="01/hist_lam_decay_rz_2d.png"
  title="lam decay rz 2d"
/>

<VerticalComparePlot
  plot-name="01/hist_lam_decay_z.png"
  title="lam decay z"
/>

<VerticalComparePlot
  plot-name="01/hist_lam_eta.png"
  title="lam eta"
/>

<VerticalComparePlot
  plot-name="01/hist_lam_p.png"
  title="lam p"
/>

<VerticalComparePlot
  plot-name="01/hist_lam_pt.png"
  title="lam pt"
/>

<VerticalComparePlot
  plot-name="01/hist_lam_pz.png"
  title="lam pz"
/>

<VerticalComparePlot
  plot-name="01/hist_pimin_p.png"
  title="pimin p"
/>

<VerticalComparePlot
  plot-name="01/hist_prot_p.png"
  title="prot p"
/>

</PlotCompareViewer>
