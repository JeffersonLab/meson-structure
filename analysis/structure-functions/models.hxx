// Physics models of the tagged cross section: flux of the meson in the proton and F2 of the meson.
// Same formulas as theory/models.py; `extract` prints reference values that test_models.py compares.
#pragma once
#include <algorithm>
#include <cmath>
#include <fstream>
#include <functional>
#include <map>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

namespace models {
constexpr double mp = 0.93827203;
struct Channel { double mB, mM; };
inline Channel channel(bool kaon) { return kaon ? Channel{1.1156, 0.493667} : Channel{0.93956536, 0.13957018}; }

// d2N/(dx_L d|t|) [GeV^-2]; u = |t|
using Flux = std::function<double(double, double)>;
inline Flux makeFlux(bool kaon, double coupling, std::function<double(double, double)> ff2) {
  const Channel c = channel(kaon);
  return [=](double z, double u) {
    return coupling / (4 * M_PI) * (1 - z) * (u + std::pow(c.mB - mp, 2)) / std::pow(u + c.mM * c.mM, 2) * ff2(z, u);
  };
}
inline double tMin(bool kaon, double z) {
  const Channel c = channel(kaon);
  return (1 - z) / z * (c.mB * c.mB - z * mp * mp);
}
inline std::map<std::string, Flux> fluxes(bool kaon) {
  const Channel c = channel(kaon);
  const double m2 = c.mM * c.mM, f = 0.093, gA = 1.27, D = 0.85, F = 0.41;
  auto sExp = [=](double L) { return [=](double z, double u) { return std::exp(-2 * (u + m2) / (1 - z) / (L * L)); }; };
  auto sDipole = [=](double L) { return [=](double z, double u) { return std::pow((L * L + mp * mp) / (L * L + mp * mp + (u + m2) / (1 - z)), 4); }; };
  auto tDipole = [=](double L) { return [=](double, double u) { return std::pow((L * L - m2) / (L * L + u), 4); }; };
  auto pauliVillars = [=](double L) { return [=](double, double u) { return 1 - std::pow((u + m2) / (u + L * L), 2); }; };
  auto h1 = [=](double R) { return [=](double z, double u) { return std::exp(-R * R * (u + m2) / (1 - z)); }; };
  const double gPi = 2 * gA * gA * mp * mp / (f * f) / (4 * M_PI);
  const double gK = std::pow((D + 3 * F) / (2 * std::sqrt(3.)), 2) * std::pow(c.mB + mp, 2) / (f * f) / (4 * M_PI);
  if (kaon)
    return {{"generator", makeFlux(true, 15.56, sDipole(1.003))}, {"nominal", makeFlux(true, gK, tDipole(1.1))},
            {"low", makeFlux(true, gK, tDipole(1.0))},            {"high", makeFlux(true, gK, tDipole(1.2))},
            {"alternative", makeFlux(true, gK, pauliVillars(0.545))},
            {"sExponential", makeFlux(true, gK, sExp(1.532))}};
  return {{"generator", makeFlux(false, 2 * 14.40, sDipole(1.630))}, {"nominal", makeFlux(false, gPi, sExp(1.62))},
          {"low", makeFlux(false, gPi, sExp(1.46))},                 {"high", makeFlux(false, gPi, sExp(1.78))},
          {"alternative", makeFlux(false, 2 * 13.6, h1(0.93))}};
}

// F2(x, Q2) read from theory/f2_tables.py; bilinear in logit x and ln Q2 of ln F2.
class F2Table {
  std::vector<double> lx, lq, value;
public:
  explicit F2Table(const std::string &file) {
    std::ifstream in(file);
    std::string note;
    if (!std::getline(in, note)) throw std::runtime_error("cannot read " + file);
    size_t nx, nq;
    in >> nx >> nq;
    lx.resize(nx); lq.resize(nq); value.resize(nx * nq);
    for (auto &v : lx) { in >> v; v = std::log(v / (1 - v)); }
    for (auto &v : lq) { in >> v; v = std::log(v); }
    for (auto &v : value) { in >> v; v = std::log(v); }
    if (!in) throw std::runtime_error("truncated table " + file);
  }
  double operator()(double x, double Q2) const {
    if (!(x > 0 && x < 1)) return 0;
    const double u = std::clamp(std::log(x / (1 - x)), lx.front(), lx.back()), v = std::clamp(std::log(Q2), lq.front(), lq.back());
    const size_t i = std::min<size_t>(lx.size() - 2, std::upper_bound(lx.begin(), lx.end(), u) - lx.begin() - 1);
    const size_t j = std::min<size_t>(lq.size() - 2, std::upper_bound(lq.begin(), lq.end(), v) - lq.begin() - 1);
    const double a = (u - lx[i]) / (lx[i + 1] - lx[i]), b = (v - lq[j]) / (lq[j + 1] - lq[j]);
    auto at = [&](size_t p, size_t q) { return value[p * lq.size() + q]; };
    return std::exp((1 - a) * ((1 - b) * at(i, j) + b * at(i, j + 1)) + a * ((1 - b) * at(i + 1, j) + b * at(i + 1, j + 1)));
  }
};
} // namespace models
