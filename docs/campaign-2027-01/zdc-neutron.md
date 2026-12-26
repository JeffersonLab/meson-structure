<script setup>
const sources = {
  '9×100 GeV': '/analysis/campaign-2027-01/zdc-neutron/9x100/',
  '9×130 GeV': '/analysis/campaign-2027-01/zdc-neutron/9x130/',
  '9×275 GeV': '/analysis/campaign-2027-01/zdc-neutron/9x275/',
}
</script>

# Neutron in the zero-degree calorimeter

Campaign [2027-01](./campaign-2027-01.md), signal sample (tagged neutron) and the same events in 200 ns frames with machine background, 20 000 events per beam energy.

EICrecon neutron candidates of the zero-degree calorimeter, in the signal sample and in the 200 ns frames with machine background. Script: `analysis/pion-neutron/run_reconstruction.py`.

The selector switches the beam energy or shows two energies side by side.

<PlotCompareViewer :sources="sources" default-mode="9×130 GeV">

## Yield and purity after each cut

<VerticalComparePlot
  plot-name="01/purity_mixed.png"
  title="purity mixed"
/>

<VerticalComparePlot
  plot-name="01/truth_cutflow_mixed.png"
  title="truth cutflow mixed"
/>

## Candidates

<VerticalComparePlot
  plot-name="02/E.png"
  title="E"
/>

<VerticalComparePlot
  plot-name="02/E_vs_theta_beam_mrad.png"
  title="E vs theta beam mrad"
/>

<VerticalComparePlot
  plot-name="02/E_vs_xL.png"
  title="E vs xL"
/>

<VerticalComparePlot
  plot-name="02/W.png"
  title="W"
/>

<VerticalComparePlot
  plot-name="02/eta.png"
  title="eta"
/>

<VerticalComparePlot
  plot-name="02/minus_t.png"
  title="minus t"
/>

<VerticalComparePlot
  plot-name="02/pt_beam.png"
  title="pt beam"
/>

<VerticalComparePlot
  plot-name="02/theta_mrad.png"
  title="theta mrad"
/>

<VerticalComparePlot
  plot-name="02/xL.png"
  title="xL"
/>

<VerticalComparePlot
  plot-name="02/xL_vs_minus_t.png"
  title="xL vs minus t"
/>

<VerticalComparePlot
  plot-name="02/xL_vs_pt_beam.png"
  title="xL vs pt beam"
/>

## Candidates after all cuts

<VerticalComparePlot
  plot-name="03/E_mixed.png"
  title="E mixed"
/>

<VerticalComparePlot
  plot-name="03/W_mixed.png"
  title="W mixed"
/>

<VerticalComparePlot
  plot-name="03/eta_mixed.png"
  title="eta mixed"
/>

<VerticalComparePlot
  plot-name="03/minus_t_mixed.png"
  title="minus t mixed"
/>

<VerticalComparePlot
  plot-name="03/pt_beam_mixed.png"
  title="pt beam mixed"
/>

<VerticalComparePlot
  plot-name="03/theta_mrad_mixed.png"
  title="theta mrad mixed"
/>

<VerticalComparePlot
  plot-name="03/xL_mixed.png"
  title="xL mixed"
/>

## Events with a neutron found

<VerticalComparePlot
  plot-name="04/neutron_event_presence_xb_q2.png"
  title="neutron event presence xb q2"
/>

## Generated neutron

<VerticalComparePlot
  plot-name="05/E.png"
  title="E"
/>

<VerticalComparePlot
  plot-name="05/E_vs_theta_beam_mrad.png"
  title="E vs theta beam mrad"
/>

<VerticalComparePlot
  plot-name="05/E_vs_xL.png"
  title="E vs xL"
/>

<VerticalComparePlot
  plot-name="05/W.png"
  title="W"
/>

<VerticalComparePlot
  plot-name="05/eta.png"
  title="eta"
/>

<VerticalComparePlot
  plot-name="05/minus_t.png"
  title="minus t"
/>

<VerticalComparePlot
  plot-name="05/pt_beam.png"
  title="pt beam"
/>

<VerticalComparePlot
  plot-name="05/theta_mrad.png"
  title="theta mrad"
/>

<VerticalComparePlot
  plot-name="05/xL.png"
  title="xL"
/>

<VerticalComparePlot
  plot-name="05/xL_vs_minus_t.png"
  title="xL vs minus t"
/>

<VerticalComparePlot
  plot-name="05/xL_vs_pt_beam.png"
  title="xL vs pt beam"
/>

## Background particles by source

<VerticalComparePlot
  plot-name="06/E_by_source.png"
  title="E by source"
/>

<VerticalComparePlot
  plot-name="06/pt_by_source.png"
  title="pt by source"
/>

<VerticalComparePlot
  plot-name="06/theta_mrad_by_source.png"
  title="theta mrad by source"
/>

</PlotCompareViewer>
