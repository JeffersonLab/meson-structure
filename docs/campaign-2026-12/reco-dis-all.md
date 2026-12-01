<script setup>
const sources = {
  '5×41 GeV': '/analysis/campaign-2026-12/reco-dis-all/5x41/',
  '9×100 GeV': '/analysis/campaign-2026-12/reco-dis-all/9x100/',
  '9×130 GeV': '/analysis/campaign-2026-12/reco-dis-all/9x130/',
  '9×275 GeV': '/analysis/campaign-2026-12/reco-dis-all/9x275/',
}
</script>

# Reconstructed DIS table, every column

Campaign [2026-12](./campaign-2026-12.md), signal sample (K⁺Λ, no background), 100 000 events per beam energy.

One histogram per column of the `reco_dis` CSV table: the DIS variables of each reconstruction method, the scattered electron, the far-forward Λ and the truth columns. Script: `analysis/csv_reco_dis_analysis/reco_dis_all.py`.

The selector switches the beam energy or shows two energies side by side.

<PlotCompareViewer :sources="sources" default-mode="9×130 GeV">

## Columns

<VerticalComparePlot
  plot-name="01/01_da_x.png"
  title="01 da x"
/>

<VerticalComparePlot
  plot-name="01/02_da_q2.png"
  title="02 da q2"
/>

<VerticalComparePlot
  plot-name="01/03_da_y.png"
  title="03 da y"
/>

<VerticalComparePlot
  plot-name="01/04_da_nu.png"
  title="04 da nu"
/>

<VerticalComparePlot
  plot-name="01/05_da_w.png"
  title="05 da w"
/>

<VerticalComparePlot
  plot-name="01/06_esigma_x.png"
  title="06 esigma x"
/>

<VerticalComparePlot
  plot-name="01/07_esigma_q2.png"
  title="07 esigma q2"
/>

<VerticalComparePlot
  plot-name="01/08_esigma_y.png"
  title="08 esigma y"
/>

<VerticalComparePlot
  plot-name="01/09_esigma_nu.png"
  title="09 esigma nu"
/>

<VerticalComparePlot
  plot-name="01/10_esigma_w.png"
  title="10 esigma w"
/>

<VerticalComparePlot
  plot-name="01/11_electron_x.png"
  title="11 electron x"
/>

<VerticalComparePlot
  plot-name="01/12_electron_q2.png"
  title="12 electron q2"
/>

<VerticalComparePlot
  plot-name="01/13_electron_y.png"
  title="13 electron y"
/>

<VerticalComparePlot
  plot-name="01/14_electron_nu.png"
  title="14 electron nu"
/>

<VerticalComparePlot
  plot-name="01/15_electron_w.png"
  title="15 electron w"
/>

<VerticalComparePlot
  plot-name="01/16_jb_x.png"
  title="16 jb x"
/>

<VerticalComparePlot
  plot-name="01/17_jb_q2.png"
  title="17 jb q2"
/>

<VerticalComparePlot
  plot-name="01/18_jb_y.png"
  title="18 jb y"
/>

<VerticalComparePlot
  plot-name="01/19_jb_nu.png"
  title="19 jb nu"
/>

<VerticalComparePlot
  plot-name="01/20_jb_w.png"
  title="20 jb w"
/>

<VerticalComparePlot
  plot-name="01/21_ml_x.png"
  title="21 ml x"
/>

<VerticalComparePlot
  plot-name="01/22_ml_q2.png"
  title="22 ml q2"
/>

<VerticalComparePlot
  plot-name="01/23_ml_y.png"
  title="23 ml y"
/>

<VerticalComparePlot
  plot-name="01/24_ml_nu.png"
  title="24 ml nu"
/>

<VerticalComparePlot
  plot-name="01/25_ml_w.png"
  title="25 ml w"
/>

<VerticalComparePlot
  plot-name="01/26_sigma_x.png"
  title="26 sigma x"
/>

<VerticalComparePlot
  plot-name="01/27_sigma_q2.png"
  title="27 sigma q2"
/>

<VerticalComparePlot
  plot-name="01/28_sigma_y.png"
  title="28 sigma y"
/>

<VerticalComparePlot
  plot-name="01/29_sigma_nu.png"
  title="29 sigma nu"
/>

<VerticalComparePlot
  plot-name="01/30_sigma_w.png"
  title="30 sigma w"
/>

<VerticalComparePlot
  plot-name="01/31_truth_x.png"
  title="31 truth x"
/>

<VerticalComparePlot
  plot-name="01/32_truth_q2.png"
  title="32 truth q2"
/>

<VerticalComparePlot
  plot-name="01/33_truth_y.png"
  title="33 truth y"
/>

<VerticalComparePlot
  plot-name="01/34_truth_nu.png"
  title="34 truth nu"
/>

<VerticalComparePlot
  plot-name="01/35_truth_w.png"
  title="35 truth w"
/>

<VerticalComparePlot
  plot-name="01/36_mc_x.png"
  title="36 mc x"
/>

<VerticalComparePlot
  plot-name="01/37_mc_q2.png"
  title="37 mc q2"
/>

<VerticalComparePlot
  plot-name="01/38_mc_y.png"
  title="38 mc y"
/>

<VerticalComparePlot
  plot-name="01/39_mc_nu.png"
  title="39 mc nu"
/>

<VerticalComparePlot
  plot-name="01/40_mc_w.png"
  title="40 mc w"
/>

<VerticalComparePlot
  plot-name="01/41_mc_true_t.png"
  title="41 mc true t"
/>

<VerticalComparePlot
  plot-name="01/42_mc_lam_tb_t.png"
  title="42 mc lam tb t"
/>

<VerticalComparePlot
  plot-name="01/43_mc_lam_exp_t.png"
  title="43 mc lam exp t"
/>

<VerticalComparePlot
  plot-name="01/44_ff_lam_tb_t.png"
  title="44 ff lam tb t"
/>

<VerticalComparePlot
  plot-name="01/45_ff_lam_exp_t.png"
  title="45 ff lam exp t"
/>

<VerticalComparePlot
  plot-name="01/46_elec_index.png"
  title="46 elec index"
/>

<VerticalComparePlot
  plot-name="01/47_elec_energy.png"
  title="47 elec energy"
/>

<VerticalComparePlot
  plot-name="01/48_elec_mom_x.png"
  title="48 elec mom x"
/>

<VerticalComparePlot
  plot-name="01/49_elec_mom_y.png"
  title="49 elec mom y"
/>

<VerticalComparePlot
  plot-name="01/50_elec_mom_z.png"
  title="50 elec mom z"
/>

<VerticalComparePlot
  plot-name="01/51_elec_ref_pos_x.png"
  title="51 elec ref pos x"
/>

<VerticalComparePlot
  plot-name="01/52_elec_ref_pos_y.png"
  title="52 elec ref pos y"
/>

<VerticalComparePlot
  plot-name="01/53_elec_ref_pos_z.png"
  title="53 elec ref pos z"
/>

<VerticalComparePlot
  plot-name="01/54_elec_pid_goodness.png"
  title="54 elec pid goodness"
/>

<VerticalComparePlot
  plot-name="01/55_elec_type.png"
  title="55 elec type"
/>

<VerticalComparePlot
  plot-name="01/56_elec_n_clusters.png"
  title="56 elec n clusters"
/>

<VerticalComparePlot
  plot-name="01/57_elec_n_tracks.png"
  title="57 elec n tracks"
/>

<VerticalComparePlot
  plot-name="01/58_elec_n_particles.png"
  title="58 elec n particles"
/>

<VerticalComparePlot
  plot-name="01/59_elec_n_particle_ids.png"
  title="59 elec n particle ids"
/>

<VerticalComparePlot
  plot-name="01/60_mc_elec_mom_x.png"
  title="60 mc elec mom x"
/>

<VerticalComparePlot
  plot-name="01/61_mc_elec_mom_y.png"
  title="61 mc elec mom y"
/>

<VerticalComparePlot
  plot-name="01/62_mc_elec_mom_z.png"
  title="62 mc elec mom z"
/>

<VerticalComparePlot
  plot-name="01/63_mc_lam_mom_x.png"
  title="63 mc lam mom x"
/>

<VerticalComparePlot
  plot-name="01/64_mc_lam_mom_y.png"
  title="64 mc lam mom y"
/>

<VerticalComparePlot
  plot-name="01/65_mc_lam_mom_z.png"
  title="65 mc lam mom z"
/>

<VerticalComparePlot
  plot-name="01/66_ff_lam_mom_x.png"
  title="66 ff lam mom x"
/>

<VerticalComparePlot
  plot-name="01/67_ff_lam_mom_y.png"
  title="67 ff lam mom y"
/>

<VerticalComparePlot
  plot-name="01/68_ff_lam_mom_z.png"
  title="68 ff lam mom z"
/>

<VerticalComparePlot
  plot-name="01/69_mc_beam_prot_mom_x.png"
  title="69 mc beam prot mom x"
/>

<VerticalComparePlot
  plot-name="01/70_mc_beam_prot_mom_y.png"
  title="70 mc beam prot mom y"
/>

<VerticalComparePlot
  plot-name="01/71_mc_beam_prot_mom_z.png"
  title="71 mc beam prot mom z"
/>

<VerticalComparePlot
  plot-name="01/72_mc_beam_elec_mom_x.png"
  title="72 mc beam elec mom x"
/>

<VerticalComparePlot
  plot-name="01/73_mc_beam_elec_mom_y.png"
  title="73 mc beam elec mom y"
/>

<VerticalComparePlot
  plot-name="01/74_mc_beam_elec_mom_z.png"
  title="74 mc beam elec mom z"
/>

<VerticalComparePlot
  plot-name="01/75_mc_elec_index.png"
  title="75 mc elec index"
/>

<VerticalComparePlot
  plot-name="01/76_mc_lam_index.png"
  title="76 mc lam index"
/>

<VerticalComparePlot
  plot-name="01/77_mc_lam_decay.png"
  title="77 mc lam decay"
/>

<VerticalComparePlot
  plot-name="01/78_mc_lam_end_pos_x.png"
  title="78 mc lam end pos x"
/>

<VerticalComparePlot
  plot-name="01/79_mc_lam_end_pos_y.png"
  title="79 mc lam end pos y"
/>

<VerticalComparePlot
  plot-name="01/80_mc_lam_end_pos_z.png"
  title="80 mc lam end pos z"
/>

<VerticalComparePlot
  plot-name="01/81_mc_vtx_pos_x.png"
  title="81 mc vtx pos x"
/>

<VerticalComparePlot
  plot-name="01/82_mc_vtx_pos_y.png"
  title="82 mc vtx pos y"
/>

<VerticalComparePlot
  plot-name="01/83_mc_vtx_pos_z.png"
  title="83 mc vtx pos z"
/>

<VerticalComparePlot
  plot-name="01/84_mc_vtx_time.png"
  title="84 mc vtx time"
/>

<VerticalComparePlot
  plot-name="01/85_elec_epz_n_candidates.png"
  title="85 elec epz n candidates"
/>

<VerticalComparePlot
  plot-name="01/86_elec_epz_index.png"
  title="86 elec epz index"
/>

<VerticalComparePlot
  plot-name="01/87_elec_epz_energy.png"
  title="87 elec epz energy"
/>

<VerticalComparePlot
  plot-name="01/88_elec_epz_mom_x.png"
  title="88 elec epz mom x"
/>

<VerticalComparePlot
  plot-name="01/89_elec_epz_mom_y.png"
  title="89 elec epz mom y"
/>

<VerticalComparePlot
  plot-name="01/90_elec_epz_mom_z.png"
  title="90 elec epz mom z"
/>

<VerticalComparePlot
  plot-name="01/91_elec_epz_ref_pos_x.png"
  title="91 elec epz ref pos x"
/>

<VerticalComparePlot
  plot-name="01/92_elec_epz_ref_pos_y.png"
  title="92 elec epz ref pos y"
/>

<VerticalComparePlot
  plot-name="01/93_elec_epz_ref_pos_z.png"
  title="93 elec epz ref pos z"
/>

<VerticalComparePlot
  plot-name="01/94_elec_epz_pid_goodness.png"
  title="94 elec epz pid goodness"
/>

<VerticalComparePlot
  plot-name="01/95_elec_epz_type.png"
  title="95 elec epz type"
/>

<VerticalComparePlot
  plot-name="01/96_elec_epz_n_clusters.png"
  title="96 elec epz n clusters"
/>

<VerticalComparePlot
  plot-name="01/97_elec_epz_n_tracks.png"
  title="97 elec epz n tracks"
/>

<VerticalComparePlot
  plot-name="01/98_elec_epz_n_particles.png"
  title="98 elec epz n particles"
/>

<VerticalComparePlot
  plot-name="01/99_elec_epz_n_particle_ids.png"
  title="99 elec epz n particle ids"
/>

</PlotCompareViewer>
