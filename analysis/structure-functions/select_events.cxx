// Selected generator events for the 10M step: reads one group of afterburner files, writes one file per region.
//   select_events <energy> <region 1-3> <group from 1> <directory of the source files> <output file>
// event_number becomes (source file - 1) * 1000 + number in the source file.
#include "strata.hxx"
#include <HepMC3/GenEvent.h>
#include <HepMC3/GenParticle.h>
#include <HepMC3/ReaderRootTree.h>
#include <HepMC3/WriterRootTree.h>
#include <cstdio>
#include <filesystem>
#include <iostream>

int main(int argc, char **argv) {
  if (argc != 6) { std::cerr << "usage: select_events <energy> <region> <group> <source directory> <output>\n"; return 2; }
  const std::string energy = argv[1], source = argv[4], output = argv[5];
  const int region = std::stoi(argv[2]), group = std::stoi(argv[3]), size = strata::groupSize(energy, region);
  const int first = strata::uniformFiles + (group - 1) * size + 1;
  if (region < 1 || region > 3 || group < 1 || first + size - 1 > strata::lastFile) { std::cerr << "no such group\n"; return 2; }

  std::unique_ptr<HepMC3::WriterRootTree> writer;
  long read = 0, written = 0;
  for (int file = first; file < first + size; ++file) {
    char name[80];
    std::snprintf(name, sizeof name, "/msf_k_lambda_%s_1000evt_%05d.hepmc3.tree.root", energy.c_str(), file);
    if (!std::filesystem::exists(source + name)) { std::cerr << "missing " << source + name << "\n"; return 3; }   // the reader crashes on it
    HepMC3::ReaderRootTree reader(source + name);
    if (reader.failed()) { std::cerr << "cannot read " << source + name << "\n"; return 3; }
    int n = 0;
    for (;; ++n) {
      HepMC3::GenEvent event;
      if (!reader.read_event(event) || reader.failed()) break;
      const auto &p = event.particles();
      if (p.size() < 4 || p[0]->pid() != 11 || p[1]->pid() != 2212 || p[2]->pid() != 11 || p[3]->pid() != 3122) {
        std::cerr << "unexpected particles in " << name << " event " << n << "\n"; return 4; }
      // same construction as in skim.cxx: momentum and fixed mass
      const double mass[4] = {sullivan::kElectron, sullivan::kProton, sullivan::kElectron, 1.1156};
      sullivan::P4 v[4];
      for (int i = 0; i < 4; ++i) v[i] = sullivan::withMass(p[i]->momentum().px(), p[i]->momentum().py(), p[i]->momentum().pz(), mass[i]);
      if (strata::region(sullivan::kinematics({v[0], v[1]}, v[2], v[3])) != region) continue;
      event.set_event_number((file - 1) * strata::eventsPerSource + n);
      if (!writer) writer = std::make_unique<HepMC3::WriterRootTree>(output, reader.run_info());
      writer->write_event(event);
      if (writer->failed()) { std::cerr << "write error\n"; return 5; }
      ++written;
    }
    if (n != strata::eventsPerSource) { std::cerr << name << " has " << n << " events\n"; return 6; }
    read += n;
  }
  if (!writer) { std::cerr << "no event selected\n"; return 7; }
  writer->close();
  std::cout << "SELECTED " << written << " of " << read << " region " << region << " files " << first << "-" << first + size - 1 << std::endl;
}
