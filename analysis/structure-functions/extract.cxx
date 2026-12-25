// Tagged structure functions from the skims: yields, efficiency, migration, for every physics model in one event loop.
//   extract <k_lambda|pi_n> <energy> <F2 table directory> <output.root> <threads> <skim files...>
//
// Two halves of the sample (even and odd generator files) stay separate: corrections come from one, pseudo-data from the other.
// Physics models enter as variations of the event weight (RDataFrame Vary), so all of them share the same events.
#include "strata.hxx"
#include "models.hxx"
#include "sullivan.hxx"
#include <ROOT/RDFHelpers.hxx>
#include <ROOT/RDataFrame.hxx>
#include <TFile.h>
#include <TGraph.h>
#include <TParameter.h>
#include <TProfile.h>
#include <TROOT.h>
#include <TVectorD.h>
#include <iostream>
#include <memory>
#include <set>
using namespace sullivan;
using Vd = Vec<double>;

// Bin edges: fine for the neutron, coarse for the Lambda (about 5 % efficiency). Set once in main.
struct Edges { std::vector<double> Q2, X, XL, XM; };
const Edges pionEdges = {{3, 6, 12, 25, 50, 100, 300},
                         {1e-4, 2e-4, 5e-4, 1e-3, 2e-3, 5e-3, 1e-2, 2e-2, 5e-2, 0.1, 0.2, 0.5},
                         {0.5, 0.6, 0.7, 0.8, 0.9, 1.0},
                         {1e-3, 3e-3, 1e-2, 3e-2, 0.1, 0.2, 0.35, 0.5, 0.7, 0.9}};
const Edges kaonEdges = {{3, 10, 30, 100, 300},
                         {1e-4, 3e-4, 1e-3, 3e-3, 1e-2, 3e-2, 0.1, 0.5},
                         {0.5, 0.6, 0.7, 0.8, 0.9, 1.0},
                         {1e-3, 3e-3, 1e-2, 3e-2, 0.1, 0.3, 0.6, 0.9}};
constexpr double yLow = 0.05, yHigh = 0.95;

inline int find(const std::vector<double> &edges, double v) {
  if (!(v >= edges.front() && v < edges.back()))
    return -1;
  return std::upper_bound(edges.begin(), edges.end(), v) - edges.begin() - 1;
}
struct Bins {
  Edges edges;
  double tMax, xLowOPE;   // |t| limit; x_L above which one-meson exchange is used for F2 of the meson
  bool fiducial(const Kinematics &k) const { return k.y > yLow && k.y < yHigh && k.mt < tMax; }
  // tagged structure function: x_B, Q2, x_L
  int tagged(const Kinematics &k) const {
    const int q = find(edges.Q2, k.Q2), x = find(edges.X, k.xB), l = find(edges.XL, k.xL);
    return fiducial(k) && q >= 0 && x >= 0 && l >= 0 ? (l * int(edges.X.size() - 1) + x) * int(edges.Q2.size() - 1) + q : -1;
  }
  // meson structure function: x_M, Q2
  int meson(const Kinematics &k) const {
    const int q = find(edges.Q2, k.Q2), x = find(edges.XM, k.xM);
    return fiducial(k) && k.xL > xLowOPE && k.xL < 1 && q >= 0 && x >= 0 ? x * int(edges.Q2.size() - 1) + q : -1;
  }
};

struct Selected {
  Kinematics k;
  int kind = 0;   // 0 none, 1 n or Lambda -> n pi0, 2 Lambda -> p pi-
};

int main(int argc, char **argv) {
  if (argc < 7) {
    std::cerr << "usage: extract <k_lambda|pi_n> <energy> <tables> <output.root> <threads> <skims...>\n";
    return 2;
  }
  const bool kaon = std::string(argv[1]) == "k_lambda";
  const std::string energy = argv[2], tables = argv[3], output = argv[4];
  if (std::stoi(argv[5]) > 1)
    ROOT::EnableImplicitMT(std::stoi(argv[5]));
  const std::vector<std::string> files(argv + 6, argv + argc);
  const Beams beams = nominalBeams(energy);
  const Edges &edges = kaon ? kaonEdges : pionEdges;
  const int nQ2 = edges.Q2.size() - 1, nTagged = nQ2 * (edges.X.size() - 1) * (edges.XL.size() - 1), nMeson = nQ2 * (edges.XM.size() - 1);
  const Bins bins{edges, kaon ? 0.9 : 0.6, 0.7};
  const double mass = kaon ? kLambda : kNeutron;

  // ---- physics models: name, flux, F2 table ("" = 1)
  struct Model { std::string name, flux, f2; };
  const std::string main_ = kaon ? "JAM25kaon" : "JAM25pion";
  std::vector<Model> list = {
      {"nominal", "nominal", main_},                 {"fluxLow", "low", main_},
      {"fluxHigh", "high", main_},                   {"fluxAlternative", "alternative", main_},
      {"fluxGenerator", "generator", main_},         {"f2Generator", "nominal", "generator"},
      {"f2CSM", "nominal", kaon ? "CSMkaon" : "CSMpion"}, {"f2Other", "nominal", kaon ? "JAM25pion" : "FANTO10pion"},
      {"unitNominal", "nominal", ""},                {"unitLow", "low", ""},
      {"unitHigh", "high", ""},                      {"unitAlternative", "alternative", ""},
      {"unitGenerator", "generator", ""}};
  if (kaon) {      // form factor in the invariant mass: much lower at x_L > 0.8 than the forms in t
    list.push_back({"fluxSExponential", "sExponential", main_});
    list.push_back({"unitSExponential", "sExponential", ""});
  }
  const auto fluxes = models::fluxes(kaon);
  std::map<std::string, std::shared_ptr<models::F2Table>> f2;
  for (const std::string &name : {std::string("generator"), main_, list[6].f2, list[7].f2})
    f2[name] = std::make_shared<models::F2Table>(tables + "/" + name + ".txt");
  std::vector<std::string> tags;
  std::vector<std::pair<models::Flux, std::shared_ptr<models::F2Table>>> model;
  for (const auto &m : list) {
    tags.push_back(m.name);
    model.push_back({fluxes.at(m.flux), m.f2.empty() ? nullptr : f2.at(m.f2)});
  }
  const auto generatorFlux = fluxes.at("generator");
  const auto generatorF2 = f2.at("generator");

  ROOT::RDataFrame source("events", files);
  const double nEvents = *source.Count();
  // Event weights add up to the cross section over the 10M generated events. Each region of strata.hxx has its own
  // number of covered events; with complete source files only, all three are the number of rows.
  auto uniform = source.Filter([](int file) { return strata::regionOfFile(file / 10) == 0; }, {"file"}).Count();
  auto rows = source.Histo1D<int>({"files", "", 700000, -0.5, 699999.5}, "file");      // 10 * file number + part
  std::set<int> parts;
  for (int b = 1; b <= rows->GetNbinsX(); ++b)
    if (rows->GetBinContent(b) > 0) parts.insert(b - 1);
  if (!kaon && *uniform != nEvents) throw std::runtime_error("selected files exist for k_lambda only");
  const auto covered = strata::covered(energy, *uniform, parts);
  auto toNb = [covered](int file, const Kinematics &t) {
    const int own = strata::regionOfFile(file / 10);
    return 1e7 / covered.at(own ? own : strata::region(t));
  };

  auto truth = [](double x, double q, double y, double z, double t, double m) {
    Kinematics k;
    k.xB = x; k.Q2 = q; k.y = y; k.xL = z; k.mt = t; k.xM = m;
    return k;
  };
  auto base = ROOT::RDF::RNode(source)
    .Define("half", [](int file) { return (file / 10) % 2; }, {"file"})
    .Define("T", truth, {"tru_xB", "tru_Q2", "tru_y", "tru_xL", "tru_mt", "tru_xM"})
    .Define("nb", [toNb](double w, int file, const Kinematics &t) { return w * toNb(file, t); }, {"w", "file", "T"});

  // ---- energy response of the calorimetric candidates from half 0: mean E_reco/E_true against E_true
  const double eTop = std::stod(energy.substr(energy.find('x') + 1)) * 1.05;
  auto energyOf = [mass](double x, double y, double z) { return std::sqrt(x * x + y * y + z * z + mass * mass); };
  auto response = base.Filter([kaon](int half, float m) { return half == 0 && m > 0 && (!kaon || std::abs(m - kLambda) < 0.08); }, {"half", "neutral_mass"})
    .Define("Er", energyOf, {"neutral_px", "neutral_py", "neutral_pz"})
    .Define("ratio", [](double e, double t) { return e / t; }, {"Er", "tru_E_b"})
    .Filter([](double r) { return r > 0.5 && r < 1.6; }, {"ratio"})
    .Profile1D<double, double>({"response", ";E true (GeV);E reco / E true", 10, 0.3 * eTop, eTop, "s"}, "tru_E_b", "ratio");
  auto curve = std::make_shared<TGraph>();
  for (int b = 1; b <= response->GetNbinsX(); ++b)
    if (response->GetBinEffectiveEntries(b) >= 20)
      curve->AddPoint(response->GetBinCenter(b), response->GetBinContent(b));
  // at least a constant; Eval outside the points keeps the end value
  auto scale = [curve](double e) {
    if (curve->GetN() == 0) return 1.0;
    const double low = curve->GetPointX(0), high = curve->GetPointX(curve->GetN() - 1);
    double eTrue = e;
    for (int i = 0; i < 4; ++i)      // the response is known against the true energy
      eTrue = e / curve->Eval(std::clamp(eTrue, low, high));
    return eTrue / e;
  };

  auto calibrated = [=](double px, double py, double pz) {
    const double e = std::sqrt(px * px + py * py + pz * pz + mass * mass);
    const double eNew = std::max(e * scale(e), mass * 1.0001), p = std::sqrt(px * px + py * py + pz * pz);
    const double s = std::sqrt(eNew * eNew - mass * mass) / p;
    return P4(px * s, py * s, pz * s, eNew);
  };
  auto electron = [](double x, double y, double z) { return withMass(x, y, z, kElectron); };
  ROOT::RDF::RNode reco = base.Define("e4", electron, {"e_px", "e_py", "e_pz"});
  if (kaon) {
    // p pi- first (better resolution), then n pi0
    reco = reco.Define("R", [=](int e, const P4 &e4, float mc, double cx, double cy, double cz, float mn, double nx, double ny, double nz) {
        Selected s;
        if (e < 0) return s;
        if (std::abs(mc - kLambda) < 0.02) { s.kind = 2; s.k = kinematics(beams, e4, withMass(cx, cy, cz, kLambda)); }
        else if (std::abs(mn - kLambda) < 0.08) { s.kind = 1; s.k = kinematics(beams, e4, calibrated(nx, ny, nz)); }
        return s;
      }, {"e_index", "e4", "charged_mass", "charged_px", "charged_py", "charged_pz", "neutral_mass", "neutral_px", "neutral_py", "neutral_pz"});
  } else {
    reco = reco.Define("R", [=](int e, const P4 &e4, float mn, double nx, double ny, double nz) {
        Selected s;
        if (e >= 0 && mn > 0) { s.kind = 1; s.k = kinematics(beams, e4, calibrated(nx, ny, nz)); }
        return s;
      }, {"e_index", "e4", "neutral_mass", "neutral_px", "neutral_py", "neutral_pz"});
  }

  auto df = reco
    .Define("weight", [](double w) { return w; }, {"nb"})
    .Vary("weight", [=](double w, const Kinematics &t) {
        ROOT::RVecD out(model.size());
        const double g = generatorFlux(t.xL, t.mt) * (*generatorF2)(t.xM, t.Q2);
        for (size_t i = 0; i < model.size(); ++i)
          out[i] = g > 0 && t.xM < 0.95 ? w * model[i].first(t.xL, t.mt) * (model[i].second ? (*model[i].second)(t.xM, t.Q2) : 1.) / g : 0.;
        return out;
      }, {"nb", "T"}, tags, "model")
    .Define("kind", [](const Selected &s) { return s.kind; }, {"R"})
    .Define("tagged_true", [bins](const Kinematics &t) { return bins.tagged(t); }, {"T"})
    .Define("meson_true", [bins](const Kinematics &t) { return bins.meson(t); }, {"T"})
    .Define("tagged_reco", [bins](const Selected &s) { return s.kind ? bins.tagged(s.k) : -1; }, {"R"})
    .Define("meson_reco", [bins](const Selected &s) { return s.kind ? bins.meson(s.k) : -1; }, {"R"});

  // ---- histograms; bin 0 of an index axis is "outside"
  std::vector<ROOT::RDF::RResultPtr<TH2D>> two;
  std::vector<ROOT::RDF::RResultPtr<TH3D>> three;
  for (const auto &[name, n] : {std::pair<std::string, int>{"tagged", nTagged}, {"meson", nMeson}}) {
    two.push_back(df.Histo2D<int, int, double>({(name + "_gen").c_str(), "", n + 1, -1.5, n - 0.5, 2, -0.5, 1.5}, name + "_true", "half", "weight"));
    two.push_back(df.Histo2D<int, int, double>({(name + "_rec").c_str(), "", n + 1, -1.5, n - 0.5, 2, -0.5, 1.5}, name + "_reco", "half", "weight"));
    // reconstructed and generated in the same bin: purity and stability
    two.push_back(df.Filter([](int a, int b) { return a >= 0 && a == b; }, {name + "_true", name + "_reco"})
                    .Histo2D<int, int, double>({(name + "_same").c_str(), "", n + 1, -1.5, n - 0.5, 2, -0.5, 1.5}, name + "_reco", "half", "weight"));
    two.push_back(df.Filter([](bool id) { return id; }, {"e_id"}).Histo2D<int, int, double>({(name + "_rec_calorimeterID").c_str(), "", n + 1, -1.5, n - 0.5, 2, -0.5, 1.5}, name + "_reco", "half", "weight"));
  }
  three.push_back(df.Histo3D<int, int, int, double>({"meson_response", ";true;reco;half", nMeson + 1, -1.5, nMeson - 0.5, nMeson + 1, -1.5, nMeson - 0.5, 2, -0.5, 1.5},
                                                    "meson_true", "meson_reco", "half", "weight"));
  // one-dimensional pictures, all of the sample; variations follow for each
  auto inside = df.Filter([bins](const Kinematics &t) { return bins.fiducial(t) && t.Q2 > 3 && t.Q2 < 300; }, {"T"})
                  .Define("zt", [](const Kinematics &t) { return t.xL; }, {"T"}).Define("tt", [](const Kinematics &t) { return t.mt; }, {"T"});
  auto seen = df.Filter([bins](const Selected &s) { return s.kind && bins.fiducial(s.k) && s.k.Q2 > 3 && s.k.Q2 < 300; }, {"R"})
                  .Define("zr", [](const Selected &s) { return s.k.xL; }, {"R"}).Define("tr", [](const Selected &s) { return s.k.mt; }, {"R"});
  std::vector<ROOT::RDF::RResultPtr<TH1D>> one;
  one.push_back(inside.Histo1D<double, double>({"xL_gen", ";x_{L}", 50, 0, 1}, "zt", "weight"));
  one.push_back(inside.Filter([](int k) { return k > 0; }, {"kind"}).Histo1D<double, double>({"xL_gen_found", ";x_{L}", 50, 0, 1}, "zt", "weight"));
  one.push_back(seen.Histo1D<double, double>({"xL_rec", ";x_{L}", 60, 0, 1.2}, "zr", "weight"));
  one.push_back(inside.Histo1D<double, double>({"t_gen", ";-t (GeV^{2})", 45, 0, 0.9}, "tt", "weight"));
  one.push_back(inside.Filter([](int k) { return k > 0; }, {"kind"}).Histo1D<double, double>({"t_gen_found", ";-t (GeV^{2})", 45, 0, 0.9}, "tt", "weight"));
  one.push_back(seen.Histo1D<double, double>({"t_rec", ";-t (GeV^{2})", 50, -0.1, 0.9}, "tr", "weight"));

  // resolution of matched candidates by candidate kind; kaon: weight of the nominal model, because the sample has more
  // events of some regions (strata.hxx); pion: unweighted
  auto resolutionWeight = [=](double w, const Kinematics &t) {
    if (!kaon) return 1.;
    const double g = generatorFlux(t.xL, t.mt) * (*generatorF2)(t.xM, t.Q2);
    return g > 0 && t.xM < 0.95 ? w * model[0].first(t.xL, t.mt) * (*model[0].second)(t.xM, t.Q2) / g : 0.;
  };
  std::vector<ROOT::RDF::RResultPtr<TH2D>> resolution;
  auto matched = df.Define("resolutionWeight", resolutionWeight, {"nb", "T"}).Filter([](const Selected &s, const Kinematics &t) { return s.kind > 0 && t.Q2 > 3 && t.y > yLow && t.y < yHigh; }, {"R", "T"})
    .Define("dxL", [](const Selected &s, const Kinematics &t) { return s.k.xL - t.xL; }, {"R", "T"})
    .Define("dt", [](const Selected &s, const Kinematics &t) { return s.k.mt - t.mt; }, {"R", "T"})
    .Define("rx", [](const Selected &s, const Kinematics &t) { return s.k.xB / t.xB; }, {"R", "T"})
    .Define("rQ2", [](const Selected &s, const Kinematics &t) { return s.k.Q2 / t.Q2; }, {"R", "T"})
    .Define("rxM", [](const Selected &s, const Kinematics &t) { return s.k.xM / t.xM; }, {"R", "T"});
  resolution.push_back(matched.Histo2D<double, int, double>({"res_xL", ";x_{L} reco - true", 200, -0.4, 0.4, 3, -0.5, 2.5}, "dxL", "kind", "resolutionWeight"));
  resolution.push_back(matched.Histo2D<double, int, double>({"res_t", ";-t reco - true (GeV^{2})", 200, -0.5, 0.5, 3, -0.5, 2.5}, "dt", "kind", "resolutionWeight"));
  resolution.push_back(matched.Histo2D<double, int, double>({"res_x", ";x reco / true", 200, 0, 2, 3, -0.5, 2.5}, "rx", "kind", "resolutionWeight"));
  resolution.push_back(matched.Histo2D<double, int, double>({"res_Q2", ";Q^{2} reco / true", 200, 0, 2, 3, -0.5, 2.5}, "rQ2", "kind", "resolutionWeight"));
  resolution.push_back(matched.Histo2D<double, int, double>({"res_xM", ";x_{M} reco / true", 200, 0, 3, 3, -0.5, 2.5}, "rxM", "kind", "resolutionWeight"));
  auto kinds = df.Histo1D<int>({"kinds", ";0 none, 1 calorimetric, 2 p#pi^{-}", 3, -0.5, 2.5}, "kind");

  // ---- write: the generator model at the top level, each physics model in its own directory
  std::vector<ROOT::RDF::Experimental::RResultMap<TH1D>> v1;
  std::vector<ROOT::RDF::Experimental::RResultMap<TH2D>> v2;
  std::vector<ROOT::RDF::Experimental::RResultMap<TH3D>> v3;
  for (auto &h : one) v1.push_back(ROOT::RDF::Experimental::VariationsFor(h));
  for (auto &h : two) v2.push_back(ROOT::RDF::Experimental::VariationsFor(h));
  for (auto &h : three) v3.push_back(ROOT::RDF::Experimental::VariationsFor(h));

  TFile out(output.c_str(), "RECREATE");
  auto save = [&](auto &maps) {
    for (auto &map : maps) {
      const std::string name = map["nominal"].GetName();     // variations carry a suffix
      for (const auto &key : map.GetKeys()) {
        const std::string dir = key == "nominal" ? "asGenerated" : key.substr(key.find(':') + 1);
        TDirectory *d = out.GetDirectory(dir.c_str());
        if (!d) d = out.mkdir(dir.c_str());
        d->WriteObject(&map[key], name.c_str());
      }
    }
  };
  save(v1); save(v2); save(v3);
  for (auto &h : resolution) out.WriteObject(h.GetPtr(), h->GetName());
  out.WriteObject(kinds.GetPtr(), "kinds");
  out.WriteObject(response.GetPtr(), "response");
  auto writeEdges = [&](const char *name, const std::vector<double> &v) { TVectorD t(v.size(), v.data()); out.WriteObject(&t, name); };
  writeEdges("edgesQ2", edges.Q2); writeEdges("edgesX", edges.X); writeEdges("edgesXL", edges.XL); writeEdges("edgesXM", edges.XM);
  const double cuts[] = {yLow, yHigh, bins.tMax, bins.xLowOPE, nEvents};
  writeEdges("cuts", std::vector<double>(cuts, cuts + 5));
  std::cout << "EXTRACT " << argv[1] << " " << energy << ": " << nEvents << " events; selected n/npi0 " << kinds->GetBinContent(2) << ", p pi- " << kinds->GetBinContent(3) << std::endl;
  std::cout << "  covered generated events: x_L > 0.7 " << covered.at(1) << ", 0.5-0.7 " << covered.at(2) << ", rest " << covered.at(3) << "\n";
  // for the comparison with theory/models.py
  for (const auto &[name, f] : fluxes) std::cout << "  flux(0.8, 0.3) " << name << " " << f(0.8, 0.3) << "\n";
  std::cout << "  F2 " << main_ << "(0.1, 10) " << (*f2.at(main_))(0.1, 10) << "\n";
}
