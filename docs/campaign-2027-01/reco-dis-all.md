<script setup>
const sources = {
  '5×41 GeV': '/analysis/campaign-2027-01/reco-dis-all/5x41/',
  '9×100 GeV': '/analysis/campaign-2027-01/reco-dis-all/9x100/',
  '9×130 GeV': '/analysis/campaign-2027-01/reco-dis-all/9x130/',
  '9×275 GeV': '/analysis/campaign-2027-01/reco-dis-all/9x275/',
}
</script>

# Reconstructed DIS table, every column

Campaign [2027-01](./campaign-2027-01.md), signal sample (tagged Λ, no background), 100 000 events per beam energy.

One histogram per column of the `reco_dis` CSV table: the DIS variables of each reconstruction method, the scattered electron, the far-forward Λ and the truth columns. Script: `analysis/csv_reco_dis_analysis/reco_dis_all.py`.

> The plots count events. The generator weights are not applied: with them the mean Q² at 9×100 GeV is 6.2 instead of 7.6 GeV².

The selector switches the beam energy or shows two energies side by side.

<PlotCompareViewer :sources="sources" default-mode="9×130 GeV">

## Columns

<VerticalComparePlot
  plot-name="01/da_x.png"
  title="da x"
/>

<VerticalComparePlot
  plot-name="01/da_q2.png"
  title="da q2"
/>

<VerticalComparePlot
  plot-name="01/da_y.png"
  title="da y"
/>

<VerticalComparePlot
  plot-name="01/da_nu.png"
  title="da nu"
/>

<VerticalComparePlot
  plot-name="01/da_w.png"
  title="da w"
/>

<VerticalComparePlot
  plot-name="01/esigma_x.png"
  title="esigma x"
/>

<VerticalComparePlot
  plot-name="01/esigma_q2.png"
  title="esigma q2"
/>

<VerticalComparePlot
  plot-name="01/esigma_y.png"
  title="esigma y"
/>

<VerticalComparePlot
  plot-name="01/esigma_nu.png"
  title="esigma nu"
/>

<VerticalComparePlot
  plot-name="01/esigma_w.png"
  title="esigma w"
/>

<VerticalComparePlot
  plot-name="01/electron_x.png"
  title="electron x"
/>

<VerticalComparePlot
  plot-name="01/electron_q2.png"
  title="electron q2"
/>

<VerticalComparePlot
  plot-name="01/electron_y.png"
  title="electron y"
/>

<VerticalComparePlot
  plot-name="01/electron_nu.png"
  title="electron nu"
/>

<VerticalComparePlot
  plot-name="01/electron_w.png"
  title="electron w"
/>

<VerticalComparePlot
  plot-name="01/jb_x.png"
  title="jb x"
/>

<VerticalComparePlot
  plot-name="01/jb_q2.png"
  title="jb q2"
/>

<VerticalComparePlot
  plot-name="01/jb_y.png"
  title="jb y"
/>

<VerticalComparePlot
  plot-name="01/jb_nu.png"
  title="jb nu"
/>

<VerticalComparePlot
  plot-name="01/jb_w.png"
  title="jb w"
/>

<VerticalComparePlot
  plot-name="01/ml_x.png"
  title="ml x"
/>

<VerticalComparePlot
  plot-name="01/ml_q2.png"
  title="ml q2"
/>

<VerticalComparePlot
  plot-name="01/ml_y.png"
  title="ml y"
/>

<VerticalComparePlot
  plot-name="01/ml_nu.png"
  title="ml nu"
/>

<VerticalComparePlot
  plot-name="01/ml_w.png"
  title="ml w"
/>

<VerticalComparePlot
  plot-name="01/sigma_x.png"
  title="sigma x"
/>

<VerticalComparePlot
  plot-name="01/sigma_q2.png"
  title="sigma q2"
/>

<VerticalComparePlot
  plot-name="01/sigma_y.png"
  title="sigma y"
/>

<VerticalComparePlot
  plot-name="01/sigma_nu.png"
  title="sigma nu"
/>

<VerticalComparePlot
  plot-name="01/sigma_w.png"
  title="sigma w"
/>

<VerticalComparePlot
  plot-name="01/truth_x.png"
  title="truth x"
/>

<VerticalComparePlot
  plot-name="01/truth_q2.png"
  title="truth q2"
/>

<VerticalComparePlot
  plot-name="01/truth_y.png"
  title="truth y"
/>

<VerticalComparePlot
  plot-name="01/truth_nu.png"
  title="truth nu"
/>

<VerticalComparePlot
  plot-name="01/truth_w.png"
  title="truth w"
/>

<VerticalComparePlot
  plot-name="01/mc_x.png"
  title="mc x"
/>

<VerticalComparePlot
  plot-name="01/mc_q2.png"
  title="mc q2"
/>

<VerticalComparePlot
  plot-name="01/mc_y.png"
  title="mc y"
/>

<VerticalComparePlot
  plot-name="01/mc_nu.png"
  title="mc nu"
/>

<VerticalComparePlot
  plot-name="01/mc_w.png"
  title="mc w"
/>

<VerticalComparePlot
  plot-name="01/mc_true_t.png"
  title="mc true t"
/>

<VerticalComparePlot
  plot-name="01/mc_lam_tb_t.png"
  title="mc lam tb t"
/>

<VerticalComparePlot
  plot-name="01/mc_lam_exp_t.png"
  title="mc lam exp t"
/>

<VerticalComparePlot
  plot-name="01/ff_lam_tb_t.png"
  title="ff lam tb t"
/>

<VerticalComparePlot
  plot-name="01/ff_lam_exp_t.png"
  title="ff lam exp t"
/>

<VerticalComparePlot
  plot-name="01/elec_index.png"
  title="elec index"
/>

<VerticalComparePlot
  plot-name="01/elec_energy.png"
  title="elec energy"
/>

<VerticalComparePlot
  plot-name="01/elec_mom_x.png"
  title="elec mom x"
/>

<VerticalComparePlot
  plot-name="01/elec_mom_y.png"
  title="elec mom y"
/>

<VerticalComparePlot
  plot-name="01/elec_mom_z.png"
  title="elec mom z"
/>

<VerticalComparePlot
  plot-name="01/elec_ref_pos_x.png"
  title="elec ref pos x"
/>

<VerticalComparePlot
  plot-name="01/elec_ref_pos_y.png"
  title="elec ref pos y"
/>

<VerticalComparePlot
  plot-name="01/elec_ref_pos_z.png"
  title="elec ref pos z"
/>

<VerticalComparePlot
  plot-name="01/elec_pid_goodness.png"
  title="elec pid goodness"
/>

<VerticalComparePlot
  plot-name="01/elec_type.png"
  title="elec type"
/>

<VerticalComparePlot
  plot-name="01/elec_n_clusters.png"
  title="elec n clusters"
/>

<VerticalComparePlot
  plot-name="01/elec_n_tracks.png"
  title="elec n tracks"
/>

<VerticalComparePlot
  plot-name="01/elec_n_particles.png"
  title="elec n particles"
/>

<VerticalComparePlot
  plot-name="01/elec_n_particle_ids.png"
  title="elec n particle ids"
/>

<VerticalComparePlot
  plot-name="01/mc_elec_mom_x.png"
  title="mc elec mom x"
/>

<VerticalComparePlot
  plot-name="01/mc_elec_mom_y.png"
  title="mc elec mom y"
/>

<VerticalComparePlot
  plot-name="01/mc_elec_mom_z.png"
  title="mc elec mom z"
/>

<VerticalComparePlot
  plot-name="01/mc_lam_mom_x.png"
  title="mc lam mom x"
/>

<VerticalComparePlot
  plot-name="01/mc_lam_mom_y.png"
  title="mc lam mom y"
/>

<VerticalComparePlot
  plot-name="01/mc_lam_mom_z.png"
  title="mc lam mom z"
/>

<VerticalComparePlot
  plot-name="01/ff_lam_mom_x.png"
  title="ff lam mom x"
/>

<VerticalComparePlot
  plot-name="01/ff_lam_mom_y.png"
  title="ff lam mom y"
/>

<VerticalComparePlot
  plot-name="01/ff_lam_mom_z.png"
  title="ff lam mom z"
/>

<VerticalComparePlot
  plot-name="01/mc_beam_prot_mom_x.png"
  title="mc beam prot mom x"
/>

<VerticalComparePlot
  plot-name="01/mc_beam_prot_mom_y.png"
  title="mc beam prot mom y"
/>

<VerticalComparePlot
  plot-name="01/mc_beam_prot_mom_z.png"
  title="mc beam prot mom z"
/>

<VerticalComparePlot
  plot-name="01/mc_beam_elec_mom_x.png"
  title="mc beam elec mom x"
/>

<VerticalComparePlot
  plot-name="01/mc_beam_elec_mom_y.png"
  title="mc beam elec mom y"
/>

<VerticalComparePlot
  plot-name="01/mc_beam_elec_mom_z.png"
  title="mc beam elec mom z"
/>

<VerticalComparePlot
  plot-name="01/mc_elec_index.png"
  title="mc elec index"
/>

<VerticalComparePlot
  plot-name="01/mc_lam_index.png"
  title="mc lam index"
/>

<VerticalComparePlot
  plot-name="01/mc_lam_decay.png"
  title="mc lam decay"
/>

<VerticalComparePlot
  plot-name="01/mc_lam_end_pos_x.png"
  title="mc lam end pos x"
/>

<VerticalComparePlot
  plot-name="01/mc_lam_end_pos_y.png"
  title="mc lam end pos y"
/>

<VerticalComparePlot
  plot-name="01/mc_lam_end_pos_z.png"
  title="mc lam end pos z"
/>

<VerticalComparePlot
  plot-name="01/mc_vtx_pos_x.png"
  title="mc vtx pos x"
/>

<VerticalComparePlot
  plot-name="01/mc_vtx_pos_y.png"
  title="mc vtx pos y"
/>

<VerticalComparePlot
  plot-name="01/mc_vtx_pos_z.png"
  title="mc vtx pos z"
/>

<VerticalComparePlot
  plot-name="01/mc_vtx_time.png"
  title="mc vtx time"
/>

<VerticalComparePlot
  plot-name="01/elec_epz_n_candidates.png"
  title="elec epz n candidates"
/>

<VerticalComparePlot
  plot-name="01/elec_epz_index.png"
  title="elec epz index"
/>

<VerticalComparePlot
  plot-name="01/elec_epz_energy.png"
  title="elec epz energy"
/>

<VerticalComparePlot
  plot-name="01/elec_epz_mom_x.png"
  title="elec epz mom x"
/>

<VerticalComparePlot
  plot-name="01/elec_epz_mom_y.png"
  title="elec epz mom y"
/>

<VerticalComparePlot
  plot-name="01/elec_epz_mom_z.png"
  title="elec epz mom z"
/>

<VerticalComparePlot
  plot-name="01/elec_epz_ref_pos_x.png"
  title="elec epz ref pos x"
/>

<VerticalComparePlot
  plot-name="01/elec_epz_ref_pos_y.png"
  title="elec epz ref pos y"
/>

<VerticalComparePlot
  plot-name="01/elec_epz_ref_pos_z.png"
  title="elec epz ref pos z"
/>

<VerticalComparePlot
  plot-name="01/elec_epz_pid_goodness.png"
  title="elec epz pid goodness"
/>

<VerticalComparePlot
  plot-name="01/elec_epz_type.png"
  title="elec epz type"
/>

<VerticalComparePlot
  plot-name="01/elec_epz_n_clusters.png"
  title="elec epz n clusters"
/>

<VerticalComparePlot
  plot-name="01/elec_epz_n_tracks.png"
  title="elec epz n tracks"
/>

<VerticalComparePlot
  plot-name="01/elec_epz_n_particles.png"
  title="elec epz n particles"
/>

<VerticalComparePlot
  plot-name="01/elec_epz_n_particle_ids.png"
  title="elec epz n particle ids"
/>

</PlotCompareViewer>
