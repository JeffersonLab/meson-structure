// Kinematics of tagged DIS, e(k) p(P) -> e'(k') B X, and candidate building from EDM4eic columns.
// Every quantity is a Lorentz invariant, so crossing angle and beam effects need no boost:
//   Q2 = -q^2,  xB = Q2/(2P.q),  y = P.q/P.k,  xL = B.k/P.k,  t = (P-B)^2,  xM = Q2/(2(P-B).q)
#pragma once
#include <Math/Vector4D.h>
#include <ROOT/RVec.hxx>
#include <limits>
#include <TVector3.h>
#include <algorithm>
#include <cmath>
#include <string>

namespace sullivan {
using P4 = ROOT::Math::PxPyPzEVector;
template <class T> using Vec = ROOT::VecOps::RVec<T>;

constexpr double kElectron = 0.00051099895, kProton = 0.93827208, kNeutron = 0.93956542;
constexpr double kLambda = 1.115683, kPiMinus = 0.13957039, kPi0 = 0.1349768;
constexpr double kNaN = std::numeric_limits<double>::quiet_NaN();

inline P4 withMass(double px, double py, double pz, double m) {
  return P4(px, py, pz, std::sqrt(px * px + py * py + pz * pz + m * m));
}

// Nominal beams of an energy tag "9x130": electron along -z, proton at -25 mrad in the x-z plane.
struct Beams {
  P4 k, P;
};
inline Beams nominalBeams(const std::string &tag) {
  const auto cut = tag.find('x');
  const double e = std::stod(tag.substr(0, cut)), p = std::stod(tag.substr(cut + 1)), angle = -0.025;
  return {withMass(0, 0, -e, kElectron), withMass(p * std::sin(angle), 0, p * std::cos(angle), kProton)};
}

struct Kinematics {
  double xB = kNaN, Q2 = kNaN, y = kNaN, xL = kNaN, mt = kNaN, xM = kNaN, MX2 = kNaN;
};
inline void setElectron(Kinematics &r, const Beams &b, const P4 &scattered) {
  const P4 q = b.k - scattered;
  r.Q2 = -q.M2();
  r.xB = r.Q2 / (2 * b.P.Dot(q));
  r.y = b.P.Dot(q) / b.P.Dot(b.k);
}
inline Kinematics kinematics(const Beams &b, const P4 &scattered, const P4 &baryon) {
  Kinematics r;
  setElectron(r, b, scattered);
  const P4 q = b.k - scattered, m = b.P - baryon;
  r.xL = baryon.Dot(b.k) / b.P.Dot(b.k);
  r.mt = -m.M2();
  r.xM = r.Q2 / (2 * m.Dot(q));
  r.MX2 = (m + q).M2();
  return r;
}

struct Baryon {
  P4 p{0, 0, 0, 0};
  float mass = -1;     // reconstructed invariant mass; -1: no candidate
  float vertexZ = 0;   // mm
  int candidates = 0;
  bool found() const { return mass > 0; }
};

// The most energetic neutron of the ZDC.
inline Baryon zdcNeutron(const Vec<int> &pdg, const Vec<float> &e, const Vec<float> &px, const Vec<float> &py,
                         const Vec<float> &pz) {
  Baryon out;
  int best = -1;
  for (size_t i = 0; i < pdg.size(); ++i) {
    if (pdg[i] != 2112)
      continue;
    ++out.candidates;
    if (best < 0 || e[i] > e[best])
      best = i;
  }
  if (best >= 0) {
    // |p| from the calorimeter energy and the neutron mass, direction from the cluster
    const double energy = std::max<double>(e[best], kNeutron + 1e-6);
    const TVector3 dir = TVector3(px[best], py[best], pz[best]).Unit();
    const TVector3 mom = std::sqrt(energy * energy - kNeutron * kNeutron) * dir;
    out.p = P4(mom.X(), mom.Y(), mom.Z(), energy);
    out.mass = kNeutron;
  }
  return out;
}

struct Neutral {
  double e;
  TVector3 x; // cluster position, mm
  bool zdc;
};
inline void addNeutrals(std::vector<Neutral> &out, int wanted, bool zdc, const Vec<int> &pdg, const Vec<float> &e,
                        const Vec<float> &x, const Vec<float> &y, const Vec<float> &z) {
  for (size_t i = 0; i < pdg.size(); ++i)
    if (pdg[i] == wanted)
      out.push_back({e[i], TVector3(x[i], y[i], z[i]), zdc});
}

// Lambda -> n gamma gamma. The decay vertex lies on the Lambda line of flight, where the photon opening angle
// gives the pi0 mass. Search between the origin and the FIRST photon cluster: EICrecon's LambdaReconstruction
// searches up to the ZDC (35.8 m) also when a photon is measured at 3-7 m, passes the cluster and diverges.
inline Baryon neutralLambda(const std::vector<Neutral> &neutrons, const std::vector<Neutral> &photons) {
  Baryon best;
  double bestChi2 = 1e30;
  for (const auto &n : neutrons) {
    if (n.e <= kNeutron)
      continue;
    const double pn = std::sqrt(n.e * n.e - kNeutron * kNeutron);
    for (size_t i = 0; i < photons.size(); ++i)
      for (size_t j = i + 1; j < photons.size(); ++j) {
        const auto &a = photons[i], &b = photons[j];
        const double s = kPi0 / (2 * std::sqrt(a.e * b.e));
        if (s >= 1)
          continue;
        const double expected = 2 * std::asin(s);
        double low = 0, high = 0.999 * std::min(a.x.Z(), b.x.Z());
        if (high <= 0)
          continue;
        TVector3 vertex, total;
        TVector3 va, vb, vn;
        auto evaluate = [&](double z) {
          // direction of flight from the previous step; the first one uses the origin
          vertex = total.Z() > 0 ? total * (z / total.Z()) : TVector3(-0.025 * z, 0, z);
          va = a.e * (a.x - vertex).Unit();
          vb = b.e * (b.x - vertex).Unit();
          vn = pn * (n.x - vertex).Unit();
          total = va + vb + vn;
          return va.Angle(vb);
        };
        double z = 0;
        if (evaluate(0) < expected)
          for (int step = 0; step < 25; ++step) {
            z = 0.5 * (low + high);
            (evaluate(z) < expected ? low : high) = z;
          }
        const double e = n.e + a.e + b.e;
        const double m2 = e * e - total.Mag2();
        const double mPi2 = 2 * a.e * b.e * (1 - std::cos(va.Angle(vb)));
        if (m2 <= 0)
          continue;
        ++best.candidates;
        const double dPi = (std::sqrt(mPi2) / kPi0 - 1) / 0.1, dL = (std::sqrt(m2) / kLambda - 1) / 0.1;
        // as in EICrecon: 10 % windows; ZDC neutrons are preferred at equal quality
        const double chi2 = dPi * dPi + dL * dL + (n.zdc ? 0 : 1e-6);
        if (chi2 < bestChi2) {
          bestChi2 = chi2;
          best.mass = std::sqrt(m2);
          best.vertexZ = z;
          // four-momentum with the Lambda mass: energy as measured, direction of the sum
          const TVector3 mom = std::sqrt(std::max(0., e * e - kLambda * kLambda)) * total.Unit();
          best.p = P4(mom.X(), mom.Y(), mom.Z(), e);
        }
      }
  }
  return best;
}

// Lambda -> p pi- candidate of EICrecon closest to the Lambda mass; three-momentum kept, energy from the Lambda mass.
inline Baryon chargedLambda(const Vec<float> &e, const Vec<float> &m, const Vec<float> &px, const Vec<float> &py,
                            const Vec<float> &pz, const Vec<float> &vz) {
  Baryon out;
  out.candidates = e.size();
  int best = -1;
  for (size_t i = 0; i < e.size(); ++i)
    if (best < 0 || std::abs(m[i] - kLambda) < std::abs(m[best] - kLambda))
      best = i;
  if (best >= 0) {
    out.p = withMass(px[best], py[best], pz[best], kLambda);
    out.mass = m[best];
    out.vertexZ = vz[best];
  }
  return out;
}
} // namespace sullivan
