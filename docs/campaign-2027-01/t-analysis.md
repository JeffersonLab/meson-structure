<script setup>
const sources = {
  '5×41 GeV': '/analysis/campaign-2027-01/t-analysis/5x41/',
  '9×100 GeV': '/analysis/campaign-2027-01/t-analysis/9x100/',
  '9×130 GeV': '/analysis/campaign-2027-01/t-analysis/9x130/',
  '9×275 GeV': '/analysis/campaign-2027-01/t-analysis/9x275/',
}
</script>

# −t from the Λ

Campaign [2027-01](./campaign-2027-01.md), signal sample (tagged Λ, no background), 100 000 events per beam energy.

−t computed from the generated and from the reconstructed far-forward Λ, against the true value. Script: `analysis/csv_reco_dis_analysis` (t analysis).

> The plots count events. The generator weights are not applied: with them the mean Q² at 9×100 GeV is 6.2 instead of 7.6 GeV².

The selector switches the beam energy or shows two energies side by side.

<PlotCompareViewer :sources="sources" default-mode="9×130 GeV">

## 2D

<VerticalComparePlot
  plot-name="01/plot_01_mc_x_vs_mc_q2.png"
  title="01 mc x vs mc q2"
/>

<VerticalComparePlot
  plot-name="01/plot_02_mc_true_t_vs_mc_x.png"
  title="02 mc true t vs mc x"
/>

<VerticalComparePlot
  plot-name="01/plot_03_mc_true_t_vs_mc_q2.png"
  title="03 mc true t vs mc q2"
/>

<VerticalComparePlot
  plot-name="01/plot_04_mc_lam_tb_t_vs_mc_true_t.png"
  title="04 mc lam tb t vs mc true t"
/>

<VerticalComparePlot
  plot-name="01/plot_05_mc_lam_exp_t_vs_mc_true_t.png"
  title="05 mc lam exp t vs mc true t"
/>

<VerticalComparePlot
  plot-name="01/plot_06_ff_lam_tb_t_vs_mc_true_t.png"
  title="06 ff lam tb t vs mc true t"
/>

<VerticalComparePlot
  plot-name="01/plot_07_ff_lam_exp_t_vs_mc_true_t.png"
  title="07 ff lam exp t vs mc true t"
/>

<VerticalComparePlot
  plot-name="01/plot_08_t_comparison_(MC_Lambda).png"
  title="08 t comparison (MC Lambda)"
/>

<VerticalComparePlot
  plot-name="01/plot_09_t_comparison_(FF_Lambda).png"
  title="09 t comparison (FF Lambda)"
/>

<VerticalComparePlot
  plot-name="01/plot_10_t_comparison_(All).png"
  title="10 t comparison (All)"
/>

## 1D

<VerticalComparePlot
  plot-name="02/hist_1d_ff_lam_exp_t.png"
  title="ff lam exp t"
/>

<VerticalComparePlot
  plot-name="02/hist_1d_ff_lam_tb_t.png"
  title="ff lam tb t"
/>

<VerticalComparePlot
  plot-name="02/hist_1d_mc_lam_exp_t.png"
  title="mc lam exp t"
/>

<VerticalComparePlot
  plot-name="02/hist_1d_mc_lam_tb_t.png"
  title="mc lam tb t"
/>

<VerticalComparePlot
  plot-name="02/hist_1d_mc_q2.png"
  title="mc q2"
/>

<VerticalComparePlot
  plot-name="02/hist_1d_mc_true_t.png"
  title="mc true t"
/>

<VerticalComparePlot
  plot-name="02/hist_1d_mc_x.png"
  title="mc x"
/>

</PlotCompareViewer>
