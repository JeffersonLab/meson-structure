// One row per generated event from EICrecon output: true and reconstructed kinematics of tagged DIS.
//   skim <k_lambda|pi_n> <energy> <output.root> <threads> <input files or globs...>
// Nothing is selected: events without a scattered electron or a baryon stay, with flags, because the efficiency
// needs them. Event rows of the generator record are fixed: MCParticles 0 e beam, 1 p beam, 2 e', 3 baryon, 4 X.
#include "sullivan.hxx"
#include <ROOT/RDFHelpers.hxx>
#include <ROOT/RDataFrame.hxx>
#include <TROOT.h>
#include <iostream>
#include <regex>
using namespace sullivan;
using Vf = Vec<float>;
using Vd = Vec<double>;
using Vi = Vec<int>;

int main(int argc, char **argv) {
  if (argc < 6) {
    std::cerr << "usage: skim <k_lambda|pi_n> <energy> <output.root> <threads> <files...>\n";
    return 2;
  }
  const std::string channel = argv[1], energy = argv[2], output = argv[3];
  const bool kaon = channel == "k_lambda";
  const int threads = std::stoi(argv[4]);
  const std::vector<std::string> files(argv + 5, argv + argc);
  if (threads > 1)
    ROOT::EnableImplicitMT(threads);
  const Beams nominal = nominalBeams(energy);
  const int baryonPdg = kaon ? 3122 : 2112;

  ROOT::RDataFrame source("events", files);
  ROOT::RDF::Experimental::AddProgressBar(source);
  // File number: identifies the generated events, used to split samples and to resample them.
  auto fileNumber = [](unsigned, const ROOT::RDF::RSampleInfo &id) {
    std::smatch m;
    const std::string name = id.AsString();
    if (!std::regex_search(name, m, std::regex("_1000evt_(\\d+)\\.c(\\d+)")))
      throw std::runtime_error("no file number in " + name);
    return 10 * std::stoi(m[1]) + std::stoi(m[2]);
  };

  auto df = ROOT::RDF::RNode(source)
    .DefinePerSample("file", fileNumber)
    .Define("event", [](const Vec<unsigned long> &n) { return int(n.at(0)); }, {"EventHeader.eventNumber"})
    .Define("w", [](const Vd &w) { return w.at(0); }, {"EventHeader.weight"})
    .Define("truthOk", [=](const Vi &pdg, const Vi &status) {
        return pdg.size() > 3 && pdg[0] == 11 && status[0] == 4 && pdg[1] == 2212 && status[1] == 4 && pdg[2] == 11 &&
               status[2] == 1 && pdg[3] == baryonPdg && status[3] == 1;
      }, {"MCParticles.PDG", "MCParticles.generatorStatus"})
    .Define("trueP4", [=](const Vd &px, const Vd &py, const Vd &pz) {
        // the generator's Lambda mass, 1.1156 GeV: with 1.115683 the true -t moves by 0.02 %
        const double mass[4] = {kElectron, kProton, kElectron, kaon ? 1.1156 : kNeutron};
        Vec<P4> out;
        for (int i = 0; i < 4; ++i)
          out.push_back(withMass(px[i], py[i], pz[i], mass[i]));
        return out;
      }, {"MCParticles.momentum.x", "MCParticles.momentum.y", "MCParticles.momentum.z"})
    .Define("tru", [](const Vec<P4> &p) { return kinematics({p[0], p[1]}, p[2], p[3]); }, {"trueP4"})
    .Define("tru_eta_e", [](const Vec<P4> &p) { return p[2].Eta(); }, {"trueP4"})
    .Define("tru_E_e", [](const Vec<P4> &p) { return p[2].E(); }, {"trueP4"})
    .Define("tru_E_b", [](const Vec<P4> &p) { return p[3].E(); }, {"trueP4"})
    // polar angle of the baryon about the event's own proton beam
    .Define("tru_theta_b", [](const Vec<P4> &p) {
        return std::acos(std::min(1., p[3].Vect().Dot(p[1].Vect()) / (p[3].P() * p[1].P())));
      }, {"trueP4"})
    .Define("tru_vz_b", [](const Vd &z) { return z.at(3); }, {"MCParticles.endpoint.z"})
    // Scattered electron: the negative track with the largest E - pz. For the scattered electron E - pz = 2 E_e (1 - y);
    // for the forward decay pion it is close to 0. No Monte Carlo truth is used. EICrecon's InclusiveKinematicsElectron
    // takes its electron from ScatteredElectronsTruth, so it serves for comparison only.
    .Define("e_index", [](const Vf &q, const Vf &px, const Vf &py, const Vf &pz) {
        int best = -1;
        double bestValue = 0;
        for (size_t i = 0; i < q.size(); ++i) {
          const double value = std::sqrt(double(px[i]) * px[i] + double(py[i]) * py[i] + double(pz[i]) * pz[i]) - pz[i];
          if (q[i] < 0 && value > bestValue) {
            bestValue = value;
            best = i;
          }
        }
        return best;
      }, {"ReconstructedParticles.charge", "ReconstructedParticles.momentum.x", "ReconstructedParticles.momentum.y",
          "ReconstructedParticles.momentum.z"})
    .Define("e_p4", [](int i, const Vf &px, const Vf &py, const Vf &pz) {
        return i >= 0 ? withMass(px[i], py[i], pz[i], kElectron) : P4(0, 0, 0, 0);
      }, {"e_index", "ReconstructedParticles.momentum.x", "ReconstructedParticles.momentum.y",
          "ReconstructedParticles.momentum.z"})
    // e_id: also accepted by EICrecon's calorimeter identification, 0.9 < E/p < 1.2 and isolated
    .Define("e_id", [](int i, const Vi &index) { return i >= 0 && ROOT::VecOps::Any(index == i); },
            {"e_index", "ScatteredElectronsEMinusPz_objIdx.index"})
    .Define("e_true", [](int i, const Vi &index) { return i >= 0 && ROOT::VecOps::Any(index == i); },
            {"e_index", "ScatteredElectronsTruth_objIdx.index"})
    .Define("ek_x", [](const Vf &v) { return v.empty() ? -1.f : v[0]; }, {"InclusiveKinematicsElectron.x"})
    .Define("ek_Q2", [](const Vf &v) { return v.empty() ? -1.f : v[0]; }, {"InclusiveKinematicsElectron.Q2"});

  if (kaon) {
    df = df.Define("charged", chargedLambda, {"ReconstructedChargedLambdas.energy", "ReconstructedChargedLambdas.mass",
              "ReconstructedChargedLambdas.momentum.x", "ReconstructedChargedLambdas.momentum.y",
              "ReconstructedChargedLambdas.momentum.z", "ReconstructedChargedLambdas.referencePoint.z"});
    const std::vector<std::string> neutral = {"ReconstructedHcalFarForwardZDCNeutrals", "ReconstructedB0EcalNeutrals",
                                              "ReconstructedEcalEndcapPNeutrals", "ReconstructedLFHCALNeutrals"};
    std::vector<std::string> columns;
    for (const auto &c : neutral)
      for (const char *v : {".PDG", ".energy", ".referencePoint.x", ".referencePoint.y", ".referencePoint.z"})
        columns.push_back(c + v);
    // Photons: ZDC, B0 and forward endcap calorimeters. Neutrons: ZDC and LFHCAL. As in EICrecon.
    df = df.Define("neutral", [](const Vi &p1, const Vf &e1, const Vf &x1, const Vf &y1, const Vf &z1, const Vi &p2,
                                 const Vf &e2, const Vf &x2, const Vf &y2, const Vf &z2, const Vi &p3, const Vf &e3,
                                 const Vf &x3, const Vf &y3, const Vf &z3, const Vi &p4, const Vf &e4, const Vf &x4,
                                 const Vf &y4, const Vf &z4) {
          std::vector<Neutral> neutrons, photons;
          addNeutrals(neutrons, 2112, true, p1, e1, x1, y1, z1);
          addNeutrals(neutrons, 2112, false, p4, e4, x4, y4, z4);
          addNeutrals(photons, 22, true, p1, e1, x1, y1, z1);
          addNeutrals(photons, 22, false, p2, e2, x2, y2, z2);
          addNeutrals(photons, 22, false, p3, e3, x3, y3, z3);
          return neutralLambda(neutrons, photons);
        }, columns)
       // EICrecon's own candidate, for the comparison
       .Define("eicrecon_mass", [](const Vf &m) { return m.empty() ? -1.f : m[0]; }, {"ReconstructedLambdaCandidates.mass"})
       .Define("eicrecon_pz", [](const Vf &m) { return m.empty() ? 0.f : m[0]; }, {"ReconstructedLambdaCandidates.momentum.z"})
       .Define("eicrecon_vz", [](const Vf &m) { return m.empty() ? 0.f : m[0]; }, {"ReconstructedLambdaCandidates.referencePoint.z"})
       // true decay: number of daughters is not needed, only the mode (first proton or neutron made by the Lambda)
       .Define("mode", [](const Vi &pdg, const Vd &vx, const Vd &vy, const Vd &vz, const Vd &ex, const Vd &ey, const Vd &ez) {
          bool p = false, pim = false, n = false, pi0 = false;
          for (size_t i = 4; i < pdg.size(); ++i) {
            if (std::abs(vz[i] - ez[3]) > 1e-3 || std::abs(vx[i] - ex[3]) > 1e-3 || std::abs(vy[i] - ey[3]) > 1e-3)
              continue;
            p |= pdg[i] == 2212; pim |= pdg[i] == -211; n |= pdg[i] == 2112; pi0 |= pdg[i] == 111;
          }
          return p && pim ? 1 : n && pi0 ? 2 : 0;   // 0: interacted, or rare decay
        }, {"MCParticles.PDG", "MCParticles.vertex.x", "MCParticles.vertex.y", "MCParticles.vertex.z",
            "MCParticles.endpoint.x", "MCParticles.endpoint.y", "MCParticles.endpoint.z"});
  } else {
    const std::string z = "ReconstructedHcalFarForwardZDCNeutrals.";
    df = df.Define("neutral", zdcNeutron, {z + "PDG", z + "energy", z + "momentum.x", z + "momentum.y", z + "momentum.z"});
  }

  std::vector<std::string> columns = {"file", "event", "w", "truthOk", "tru_eta_e", "tru_E_e", "tru_E_b", "tru_theta_b",
                                      "tru_vz_b", "e_index", "e_id", "e_true", "ek_x", "ek_Q2"};
  // Momenta in double and no energy: a float energy moves t by 0.01 GeV2 at 275 GeV. E follows from p and the mass.
  auto flat = [&](const std::string &prefix, const std::string &from) {
    df = df.Define(prefix + "_px", [](const P4 &p) { return p.Px(); }, {from})
           .Define(prefix + "_py", [](const P4 &p) { return p.Py(); }, {from})
           .Define(prefix + "_pz", [](const P4 &p) { return p.Pz(); }, {from});
    for (const char *v : {"_px", "_py", "_pz"})
      columns.push_back(prefix + v);
  };
  flat("e", "e_p4");
#define TRUTH(name) df = df.Define("tru_" #name, [](const Kinematics &k) { return k.name; }, {"tru"}); columns.push_back("tru_" #name);
  TRUTH(xB) TRUTH(Q2) TRUTH(y) TRUTH(xL) TRUTH(mt) TRUTH(xM) TRUTH(MX2)
  for (const std::string &kind : kaon ? std::vector<std::string>{"charged", "neutral"} : std::vector<std::string>{"neutral"}) {
    df = df.Define(kind + "_p4", [](const Baryon &b) { return b.p; }, {kind})
           .Define(kind + "_mass", [](const Baryon &b) { return b.mass; }, {kind})
           .Define(kind + "_vz", [](const Baryon &b) { return b.vertexZ; }, {kind})
           .Define(kind + "_n", [](const Baryon &b) { return b.candidates; }, {kind});
    flat(kind, kind + "_p4");
    df = df.Define(kind + "_kin", [nominal](const P4 &e, const Baryon &b) {
        Kinematics k;
        if (e.E() > 0) {
          if (b.found())
            k = kinematics(nominal, e, b.p);
          else
            setElectron(k, nominal, e);
        }
        return k;
      }, {"e_p4", kind});
#define RECO(name) df = df.Define(kind + "_" #name, [](const Kinematics &k) { return k.name; }, {kind + "_kin"}); columns.push_back(kind + "_" #name);
    RECO(xB) RECO(Q2) RECO(y) RECO(xL) RECO(mt) RECO(xM) RECO(MX2)
    for (const char *v : {"_mass", "_vz", "_n"})
      columns.push_back(kind + v);
  }
  if (kaon)
    columns.insert(columns.end(), {"eicrecon_mass", "eicrecon_pz", "eicrecon_vz", "mode"});

  auto rows = df.Count();
  auto bad = df.Filter("!truthOk").Count();
  auto sum = df.Sum<double>("w");
  ROOT::RDF::RSnapshotOptions options;
  options.fLazy = true;
  auto snapshot = df.Snapshot("events", output, columns, options);
  snapshot.GetValue();
  std::cout << "\nSKIM " << channel << " " << energy << ": " << *rows << " events, sum of weights " << *sum
            << " nb, events with an unexpected record " << *bad << std::endl;
  return *bad ? 1 : 0;
}
