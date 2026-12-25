#!/bin/bash
# Skims of the four energies of a channel, 20 input files (10,000 events) per task.
#   sbatch --array=0-39 --export=ALL,CHANNEL=pi_n skim.slurm.sh                          campaign, files 1-100
#   sbatch --array=0-359 --export=ALL,CHANNEL=k_lambda,SAMPLE=signal-ext skim.slurm.sh   extension, files 101-1000
#   sbatch --array=0-359 --export=ALL,CHANNEL=k_lambda,SAMPLE=signal-10m,REGION=1 skim.slurm.sh   selected events (strata.hxx)
#          region 1: 0-359, region 2: 0-599, region 3: 0-3599; tasks beyond the last group of an energy end at once
# Task = 4 * chunk + energy. Output: sf-analysis/skim/<sample>/<channel>/<energy>/<chunk>.root, renamed when complete.
#SBATCH --account=eic
#SBATCH --partition=production
#SBATCH --job-name=sf_skim
#SBATCH --time=01:00:00
#SBATCH --cpus-per-task=2
#SBATCH --mem-per-cpu=2500M
#SBATCH --output=/farm_out/romanov/msf-2027-01/sf_skim/%x_%A_%a.log
set -euo pipefail
BASE=/work/eic3/users/romanov/meson-structure-2027-01
IMAGE=/work/eic3/users/romanov/eicdev-eic-full-2027-01.sif
SAMPLE=${SAMPLE:-campaign}
: "${CHANNEL:?}"
ENERGIES=(5x41 9x100 9x130 9x275)
energy=${ENERGIES[$((SLURM_ARRAY_TASK_ID % 4))]}
chunk=$((SLURM_ARRAY_TASK_ID / 4))
REGION=${REGION:-0}
last=100000
if [ "$REGION" != 0 ]; then
  case $REGION in 1) groups=(900 750 750 600);; 2) groups=(1500 1125 1125 1000);; 3) groups=(9000 9000 9000 9000);; esac
  reco=$BASE/$SAMPLE/reco; first=$((REGION * 20000 + chunk * 10 + 1)); last=$((REGION * 20000 + groups[SLURM_ARRAY_TASK_ID % 4]))
  [ "$first" -le "$last" ] || { echo "no such group"; exit 0; }
elif [ "$SAMPLE" = campaign ]; then reco=$BASE/reco; first=$((chunk * 10 + 1)); else reco=$BASE/$SAMPLE/reco; first=$((chunk * 10 + 101)); fi
out=$BASE/sf-analysis/skim/$SAMPLE/$CHANNEL/$energy
mkdir -p "$out"
name=$(printf '%05d' "$first")
[ -s "$out/$name.root" ] && { echo "exists: $out/$name.root"; exit 0; }
files=()
for i in $(seq "$first" $((first + 9))); do
  [ "$i" -le "$last" ] || break
  for part in 0 1; do
    f=$(printf '%s/%s/%s/msf_%s_%s_1000evt_%05d.c000%d.edm4eic.root' "$reco" "$CHANNEL" "$energy" "$CHANNEL" "$energy" "$i" "$part")
    [ -s "$f" ] || { echo "missing input $f" >&2; exit 3; }
    files+=("$f")
  done
done
singularity exec --env TMPDIR=/tmp -B /work/eic3 "$IMAGE" \
  "$BASE/sf-analysis/bin/skim" "$CHANNEL" "$energy" "$out/.$name.$SLURM_JOB_ID.root" "$SLURM_CPUS_PER_TASK" "${files[@]}" 2>&1 | tail -c 4000
mv "$out/.$name.$SLURM_JOB_ID.root" "$out/$name.root"
