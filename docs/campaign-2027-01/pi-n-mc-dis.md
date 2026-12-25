<script setup>
const sources = {
  '5×41 GeV': '/analysis/campaign-2027-01/pi-n-mc-dis/5x41/',
  '9×100 GeV': '/analysis/campaign-2027-01/pi-n-mc-dis/9x100/',
  '9×130 GeV': '/analysis/campaign-2027-01/pi-n-mc-dis/9x130/',
  '9×275 GeV': '/analysis/campaign-2027-01/pi-n-mc-dis/9x275/',
}
</script>

# Generator DIS variables (tagged neutron)

Campaign [2027-01](./campaign-2027-01.md), signal sample (tagged neutron, no background), 100 000 events per beam energy.

DIS and spectator variables stored by the event generator, read from the `mc_dis` CSV table. Script: `analysis/csv_mc_dis_analysis`.

> The plots count events. The generator weights are not applied: with them the mean Q² at 9×100 GeV is 6.1 instead of 7.4 GeV². The Λ columns of the table are left out: in this sample they hold secondary Λ from the detector material.

The selector switches the beam energy or shows two energies side by side.

<PlotCompareViewer :sources="sources" default-mode="9×130 GeV">

## Distributions

<VerticalComparePlot
  plot-name="01/alphas.png"
  title="alphas"
/>

<VerticalComparePlot
  plot-name="01/mx2.png"
  title="mx2"
/>

<VerticalComparePlot
  plot-name="01/nu.png"
  title="nu"
/>

<VerticalComparePlot
  plot-name="01/pperps.png"
  title="pperps"
/>

<VerticalComparePlot
  plot-name="01/q2.png"
  title="q2"
/>

<VerticalComparePlot
  plot-name="01/s_e.png"
  title="s e"
/>

<VerticalComparePlot
  plot-name="01/s_q.png"
  title="s q"
/>

<VerticalComparePlot
  plot-name="01/tprime.png"
  title="tprime"
/>

<VerticalComparePlot
  plot-name="01/tspectator.png"
  title="tspectator"
/>

<VerticalComparePlot
  plot-name="01/twopdotk.png"
  title="twopdotk"
/>

<VerticalComparePlot
  plot-name="01/twopdotq.png"
  title="twopdotq"
/>

<VerticalComparePlot
  plot-name="01/w.png"
  title="w"
/>

<VerticalComparePlot
  plot-name="01/x_d.png"
  title="x d"
/>

<VerticalComparePlot
  plot-name="01/xbj.png"
  title="xbj"
/>

<VerticalComparePlot
  plot-name="01/y_d.png"
  title="y d"
/>

<VerticalComparePlot
  plot-name="01/yplus.png"
  title="yplus"
/>

</PlotCompareViewer>
