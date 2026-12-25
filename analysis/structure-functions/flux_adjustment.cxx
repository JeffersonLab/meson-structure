// Functions for flux_adjustment.py: model weights and reconstructed kinematics of the K-Lambda skims, as in extract.cxx.
#include "strata.hxx"
#include "models.hxx"
#include "sullivan.hxx"
#include <ROOT/RVec.hxx>
#include <TGraph.h>
#include <memory>
using namespace sullivan;

static const auto fluxes = models::fluxes(true);
static std::map<std::string, std::shared_ptr<models::F2Table>> f2;
static Beams beams;
static TGraph response;      // E reco / E true of the calorimetric Lambda against E true

void setEnergy(std::string energy) { beams = nominalBeams(energy); response.Set(0); }
void addResponse(double e, double ratio) { response.AddPoint(e, ratio); }
void loadF2(std::string name, std::string file) { f2[name] = std::make_shared<models::F2Table>(file); }

// weight of one model relative to the generator; "generator" twice = 1
double modelWeight(std::string flux, std::string f2Name, double xL, double mt, double xM, double Q2) {
  if (flux == "generator" && f2Name == "generator") return 1;
  const double g = fluxes.at("generator")(xL, mt) * (*f2.at("generator"))(xM, Q2);
  return g > 0 && xM < 0.95 ? fluxes.at(flux)(xL, mt) * (*f2.at(f2Name))(xM, Q2) / g : 0;
}

double energyScale(double e) {
  if (response.GetN() == 0) return 1;
  const double low = response.GetPointX(0), high = response.GetPointX(response.GetN() - 1);
  double eTrue = e;
  for (int i = 0; i < 4; ++i) eTrue = e / response.Eval(std::clamp(eTrue, low, high));
  return eTrue / e;
}

// {1 if a Lambda and an electron were found, x_L, -t, x_B, x_M, Q2, y}
ROOT::RVecD reconstructed(int electron, double ex, double ey, double ez, float chargedMass, double cx, double cy, double cz,
                          float neutralMass, double nx, double ny, double nz) {
  const ROOT::RVecD none(7, 0.);
  if (electron < 0) return none;
  P4 lambda;
  if (std::abs(chargedMass - kLambda) < 0.02) lambda = withMass(cx, cy, cz, kLambda);
  else if (std::abs(neutralMass - kLambda) < 0.08) {
    const double p = std::sqrt(nx * nx + ny * ny + nz * nz), e = std::sqrt(p * p + kLambda * kLambda);
    const double eNew = std::max(e * energyScale(e), kLambda * 1.0001), s = std::sqrt(eNew * eNew - kLambda * kLambda) / p;
    lambda = P4(nx * s, ny * s, nz * s, eNew);
  } else return none;
  const Kinematics k = kinematics(beams, withMass(ex, ey, ez, sullivan::kElectron), lambda);
  return {1, k.xL, k.mt, k.xB, k.xM, k.Q2, k.y};
}

int regionOf(double xL, double mt, double Q2, double y) {
  Kinematics k;
  k.xL = xL; k.mt = mt; k.Q2 = Q2; k.y = y;
  return strata::region(k);
}
int sourceFiles(std::string energy, int region) { return strata::groupSize(energy, region); }
