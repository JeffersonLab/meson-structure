<script setup>
const sources = {
  '5×41 GeV': '/analysis/campaign-2027-01/reco-dis-2d/5x41/',
  '9×100 GeV': '/analysis/campaign-2027-01/reco-dis-2d/9x100/',
  '9×130 GeV': '/analysis/campaign-2027-01/reco-dis-2d/9x130/',
  '9×275 GeV': '/analysis/campaign-2027-01/reco-dis-2d/9x275/',
}
</script>

# Reconstructed against true, 2D

Campaign [2027-01](./campaign-2027-01.md), signal sample (tagged Λ, no background), 100 000 events per beam energy.

Reconstructed quantity against its true value. Script: `analysis/csv_reco_dis_analysis/csv_reco_dis_analysis.py`.

> The plots count events. The generator weights are not applied: with them the mean Q² at 9×100 GeV is 6.2 instead of 7.6 GeV².

The selector switches the beam energy or shows two energies side by side.

<PlotCompareViewer :sources="sources" default-mode="9×130 GeV">

## Correlations

<VerticalComparePlot
  plot-name="01/elec_mom_x_vs_mc_elec_mom_x.png"
  title="elec mom x vs mc elec mom x"
/>

<VerticalComparePlot
  plot-name="01/elec_mom_y_vs_mc_elec_mom_y.png"
  title="elec mom y vs mc elec mom y"
/>

<VerticalComparePlot
  plot-name="01/elec_mom_z_vs_mc_elec_mom_z.png"
  title="elec mom z vs mc elec mom z"
/>

<VerticalComparePlot
  plot-name="01/mc_lam_exp_t_vs_ff_lam_exp_t.png"
  title="mc lam exp t vs ff lam exp t"
/>

<VerticalComparePlot
  plot-name="01/mc_lam_mom_x_vs_ff_lam_mom_x.png"
  title="mc lam mom x vs ff lam mom x"
/>

<VerticalComparePlot
  plot-name="01/mc_lam_mom_y_vs_ff_lam_mom_y.png"
  title="mc lam mom y vs ff lam mom y"
/>

<VerticalComparePlot
  plot-name="01/mc_lam_mom_z_vs_ff_lam_mom_z.png"
  title="mc lam mom z vs ff lam mom z"
/>

<VerticalComparePlot
  plot-name="01/mc_lam_tb_t_vs_ff_lam_tb_t.png"
  title="mc lam tb t vs ff lam tb t"
/>

<VerticalComparePlot
  plot-name="01/mc_q2_vs_da_q2.png"
  title="mc q2 vs da q2"
/>

<VerticalComparePlot
  plot-name="01/mc_q2_vs_electron_q2.png"
  title="mc q2 vs electron q2"
/>

<VerticalComparePlot
  plot-name="01/mc_q2_vs_jb_q2.png"
  title="mc q2 vs jb q2"
/>

<VerticalComparePlot
  plot-name="01/mc_w_vs_da_w.png"
  title="mc w vs da w"
/>

<VerticalComparePlot
  plot-name="01/mc_x_vs_da_x.png"
  title="mc x vs da x"
/>

<VerticalComparePlot
  plot-name="01/mc_x_vs_electron_x.png"
  title="mc x vs electron x"
/>

<VerticalComparePlot
  plot-name="01/mc_y_vs_da_y.png"
  title="mc y vs da y"
/>

<VerticalComparePlot
  plot-name="01/mc_y_vs_electron_y.png"
  title="mc y vs electron y"
/>

</PlotCompareViewer>
