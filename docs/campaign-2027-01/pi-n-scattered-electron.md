<script setup>
const sources = {
  '5×41 GeV': '/analysis/campaign-2027-01/pi-n-scattered-electron/5x41/',
  '9×100 GeV': '/analysis/campaign-2027-01/pi-n-scattered-electron/9x100/',
  '9×130 GeV': '/analysis/campaign-2027-01/pi-n-scattered-electron/9x130/',
  '9×275 GeV': '/analysis/campaign-2027-01/pi-n-scattered-electron/9x275/',
}
</script>

# Scattered electron (tagged neutron)

Campaign [2027-01](./campaign-2027-01.md), signal sample (tagged neutron, no background), 100 000 events per beam energy.

Reconstructed scattered electron against the generated one. Script: `analysis/csv_reco_dis_analysis/scattered_electron.py`.

> The plots count events. The generator weights are not applied: with them the mean Q² at 9×100 GeV is 6.1 instead of 7.4 GeV². The Λ columns of the table are left out: in this sample they hold secondary Λ from the detector material.

The selector switches the beam energy or shows two energies side by side.

<PlotCompareViewer :sources="sources" default-mode="9×130 GeV">

## Plots

<VerticalComparePlot
  plot-name="01/dpx.png"
  title="dpx"
/>

<VerticalComparePlot
  plot-name="01/dpy.png"
  title="dpy"
/>

<VerticalComparePlot
  plot-name="01/dpz.png"
  title="dpz"
/>

<VerticalComparePlot
  plot-name="01/event_counts.png"
  title="event counts"
/>

<VerticalComparePlot
  plot-name="01/mc_eta.png"
  title="mc eta"
/>

<VerticalComparePlot
  plot-name="01/mc_p.png"
  title="mc p"
/>

<VerticalComparePlot
  plot-name="01/mc_pt.png"
  title="mc pt"
/>

<VerticalComparePlot
  plot-name="01/mc_px.png"
  title="mc px"
/>

<VerticalComparePlot
  plot-name="01/mc_py.png"
  title="mc py"
/>

<VerticalComparePlot
  plot-name="01/mc_pz.png"
  title="mc pz"
/>

<VerticalComparePlot
  plot-name="01/overlay_mc_eta_vs_reco_eta.png"
  title="overlay mc eta vs reco eta"
/>

<VerticalComparePlot
  plot-name="01/overlay_mc_p_vs_reco_p.png"
  title="overlay mc p vs reco p"
/>

<VerticalComparePlot
  plot-name="01/overlay_mc_pt_vs_reco_pt.png"
  title="overlay mc pt vs reco pt"
/>

<VerticalComparePlot
  plot-name="01/overlay_mc_px_vs_reco_px.png"
  title="overlay mc px vs reco px"
/>

<VerticalComparePlot
  plot-name="01/overlay_mc_py_vs_reco_py.png"
  title="overlay mc py vs reco py"
/>

<VerticalComparePlot
  plot-name="01/overlay_mc_pz_vs_reco_pz.png"
  title="overlay mc pz vs reco pz"
/>

<VerticalComparePlot
  plot-name="01/reco_eta.png"
  title="reco eta"
/>

<VerticalComparePlot
  plot-name="01/reco_p.png"
  title="reco p"
/>

<VerticalComparePlot
  plot-name="01/reco_pt.png"
  title="reco pt"
/>

<VerticalComparePlot
  plot-name="01/reco_px.png"
  title="reco px"
/>

<VerticalComparePlot
  plot-name="01/reco_py.png"
  title="reco py"
/>

<VerticalComparePlot
  plot-name="01/reco_pz.png"
  title="reco pz"
/>

</PlotCompareViewer>
