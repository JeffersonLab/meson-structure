// Regions of the K-Lambda phase space for the 10M step. The first 1000 source files (1M events per beam energy) are
// simulated completely. Source files 1001-10000 are divided into three disjoint regions, simulated one after another:
//   1 "high"  measured region with x_L > 0.7     2 "middle"  measured region with 0.5 < x_L < 0.7     3 "rest"
// The borders lie slightly outside the cuts of the analysis, for events that migrate in. Events of one region from a
// fixed group of source files go to one file with number 20000 * region + group, so the file number says which
// generated events were covered:  weight in nb = generator weight * 1e7 / (generated events covered in the region).
#pragma once
#include "sullivan.hxx"
#include <map>
#include <set>
#include <stdexcept>
#include <string>

namespace strata {
constexpr int uniformFiles = 1000, lastFile = 10000, eventsPerSource = 1000, fileOffset = 20000;

inline int region(const sullivan::Kinematics &k) {
  if (!(k.Q2 > 2.9 && k.y > 0.045 && k.y < 0.96 && k.mt < 1.0 && k.xL > 0.49)) return 3;
  return k.xL > 0.69 ? 1 : 2;
}
// source files per output file: about 1000 selected events; every number divides 9000
inline int groupSize(const std::string &energy, int region) {
  static const std::map<std::string, std::pair<int, int>> size = {{"5x41", {10, 6}}, {"9x100", {12, 8}}, {"9x130", {12, 8}}, {"9x275", {15, 9}}};
  return region == 1 ? size.at(energy).first : region == 2 ? size.at(energy).second : 1;
}
inline int regionOfFile(int file) { return file <= lastFile ? 0 : file / fileOffset; }   // 0: complete source file

// Generated events covered in regions 1-3. `uniformEvents` = rows from complete source files; `parts` = 10 * file + part.
inline std::map<int, double> covered(const std::string &energy, double uniformEvents, const std::set<int> &parts) {
  std::map<int, double> out = {{1, uniformEvents}, {2, uniformEvents}, {3, uniformEvents}};
  bool selected = false;
  int lastUniform = 0;
  for (int p : parts) {
    const int file = p / 10, r = regionOfFile(file);
    if (r == 0) { lastUniform = std::max(lastUniform, file); continue; }
    selected = true;
    if (!parts.count(10 * file) || !parts.count(10 * file + 1))
      throw std::runtime_error("file " + std::to_string(file) + " needs both parts");
    if (p % 10 == 0) out[r] += double(groupSize(energy, r)) * eventsPerSource;
  }
  if (selected && lastUniform > uniformFiles)
    throw std::runtime_error("complete source files above 1000 would be counted twice with the selected ones");
  return out;
}
} // namespace strata
