<script setup>
const sources = {
  '5×41 GeV': '/analysis/campaign-2027-01/eg-kinematics/5x41/',
  '9×100 GeV': '/analysis/campaign-2027-01/eg-kinematics/9x100/',
  '9×130 GeV': '/analysis/campaign-2027-01/eg-kinematics/9x130/',
  '9×275 GeV': '/analysis/campaign-2027-01/eg-kinematics/9x275/',
}
</script>

# Generator kinematics

Campaign [2027-01](./campaign-2027-01.md), event-generator files, 10 000 000 events per beam energy (the campaign simulates the first 100 000).

Momenta and angles of the beam particles, the scattered electron, the kaon and the Λ in the event-generator files (before the afterburner). Script: `analysis/eg-kinematics`.

> The plots count events. The generator weights are not applied: with them the mean Q² at 9×100 GeV is 6.2 instead of 7.6 GeV².

The selector switches the beam energy or shows two energies side by side.

<PlotCompareViewer :sources="sources" default-mode="9×130 GeV">

## Beam electron

<VerticalComparePlot
  plot-name="01/inc_e_angle_z_mrad.png"
  title="inc e angle z mrad"
/>

<VerticalComparePlot
  plot-name="01/inc_e_p.png"
  title="inc e p"
/>

<VerticalComparePlot
  plot-name="01/inc_e_pt.png"
  title="inc e pt"
/>

<VerticalComparePlot
  plot-name="01/inc_e_px.png"
  title="inc e px"
/>

<VerticalComparePlot
  plot-name="01/inc_e_py.png"
  title="inc e py"
/>

<VerticalComparePlot
  plot-name="01/inc_e_pz.png"
  title="inc e pz"
/>

## Beam proton

<VerticalComparePlot
  plot-name="02/inc_p_angle_z_mrad.png"
  title="inc p angle z mrad"
/>

<VerticalComparePlot
  plot-name="02/inc_p_p.png"
  title="inc p p"
/>

<VerticalComparePlot
  plot-name="02/inc_p_pt.png"
  title="inc p pt"
/>

<VerticalComparePlot
  plot-name="02/inc_p_px.png"
  title="inc p px"
/>

<VerticalComparePlot
  plot-name="02/inc_p_py.png"
  title="inc p py"
/>

<VerticalComparePlot
  plot-name="02/inc_p_pz.png"
  title="inc p pz"
/>

## Scattered electron

<VerticalComparePlot
  plot-name="03/scat_e_eta.png"
  title="scat e eta"
/>

<VerticalComparePlot
  plot-name="03/scat_e_p.png"
  title="scat e p"
/>

<VerticalComparePlot
  plot-name="03/scat_e_phi.png"
  title="scat e phi"
/>

<VerticalComparePlot
  plot-name="03/scat_e_pt.png"
  title="scat e pt"
/>

<VerticalComparePlot
  plot-name="03/scat_e_pz.png"
  title="scat e pz"
/>

<VerticalComparePlot
  plot-name="03/scat_e_theta.png"
  title="scat e theta"
/>

## Kaon

<VerticalComparePlot
  plot-name="04/kaon_eta.png"
  title="kaon eta"
/>

<VerticalComparePlot
  plot-name="04/kaon_p.png"
  title="kaon p"
/>

<VerticalComparePlot
  plot-name="04/kaon_phi.png"
  title="kaon phi"
/>

<VerticalComparePlot
  plot-name="04/kaon_pt.png"
  title="kaon pt"
/>

<VerticalComparePlot
  plot-name="04/kaon_pz.png"
  title="kaon pz"
/>

<VerticalComparePlot
  plot-name="04/kaon_theta.png"
  title="kaon theta"
/>

## Λ

<VerticalComparePlot
  plot-name="05/lambda_angle_z_mrad.png"
  title="lambda angle z mrad"
/>

<VerticalComparePlot
  plot-name="05/lambda_p.png"
  title="lambda p"
/>

<VerticalComparePlot
  plot-name="05/lambda_pt.png"
  title="lambda pt"
/>

<VerticalComparePlot
  plot-name="05/lambda_px.png"
  title="lambda px"
/>

<VerticalComparePlot
  plot-name="05/lambda_py.png"
  title="lambda py"
/>

<VerticalComparePlot
  plot-name="05/lambda_pz.png"
  title="lambda pz"
/>

</PlotCompareViewer>
