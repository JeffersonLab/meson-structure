"""Build runner argv lists and dispatch them locally or via submitit (slurm)."""
from __future__ import annotations

import os
import shlex
import subprocess
import sys
from pathlib import Path
from typing import Any, Optional, Sequence

from omegaconf import DictConfig


def build_argv(
    analysis_dir: Path,
    meta: DictConfig,
    campaign: DictConfig,
    params: dict[str, Any],
    repo_root: Path,
) -> list[str]:
    """Construct argv that runs the analysis (host or container-wrapped).

    The container runtime is selected by `campaign.container_runtime`:
      - "singularity" / "apptainer" (default): `singularity exec -B ... <sif>`
      - "docker": `docker run --rm -v ... <image>` — same EIC stack image, for
        hosts without CVMFS/apptainer. The container is bind-mounted at the same
        absolute paths so runner scripts using absolute paths work unchanged.
    """
    runner_path = analysis_dir / meta.entry
    argv: list[str] = ["python", str(runner_path)]
    if meta.command:
        argv.append(str(meta.command))
    argv.extend(_kwargs_to_flags(params))

    if not meta.use_container:
        # Host mode: launch the runner with the SAME interpreter running the
        # launcher (e.g. a project venv), not whatever "python" is on PATH.
        return [sys.executable, *argv[1:]]

    container = meta.container or campaign.get("container")
    if not container:
        return [sys.executable, *argv[1:]]

    bind_dirs = list(campaign.get("bind_dirs", [])) + [str(repo_root)]
    # De-duplicate while preserving order.
    binds: list[str] = []
    seen: set[str] = set()
    for path in bind_dirs:
        path = str(path)
        if path and path not in seen:
            binds.append(path)
            seen.add(path)

    runtime = str(campaign.get("container_runtime", "singularity")).lower()

    if runtime == "docker":
        docker: list[str] = [
            "docker", "run", "--rm",
            "--user", f"{os.getuid()}:{os.getgid()}",
            "-e", "HOME=/tmp",
            "-e", "MPLCONFIGDIR=/tmp/mpl",
            "-e", "MPLBACKEND=Agg",
        ]
        for path in binds:
            docker.extend(["-v", f"{path}:{path}"])
        docker.extend(["-w", str(analysis_dir), str(container), *argv])
        return docker

    # Default: singularity/apptainer.
    bind_args: list[str] = []
    for path in binds:
        bind_args.extend(["-B", f"{path}:{path}"])
    # The host TMPDIR (e.g. /scratch/<user> on ifarm) does not exist inside the
    # container; ROOT/cling then fails with "unable to make temporary file".
    return ["singularity", "exec", "--env", "TMPDIR=/tmp", *bind_args, str(container), *argv]


def _kwargs_to_flags(params: dict[str, Any]) -> list[str]:
    out: list[str] = []
    for key, value in params.items():
        if value is None or value is False:
            continue
        flag = f"--{key.replace('_', '-')}"
        if value is True:
            out.append(flag)
        else:
            out.extend([flag, str(value)])
    return out


def submit(
    argv: Sequence[str],
    *,
    mode: str,                       # local | slurm | dry-run
    log_dir: Path,
    job_name: str,
    sbatch: dict[str, Any],
    cwd: Optional[Path] = None,
) -> Optional[Any]:
    """Dispatch `argv` according to `mode`.

    - dry-run: print and return None.
    - local:   run synchronously via subprocess. No timeout, no parallelism.
               Stdout/stderr stream to the caller's terminal.
    - slurm:   submit via submitit AutoExecutor; returns the Job for polling.
    """
    if mode == "dry-run":
        print(f"[dry-run] {job_name}")
        print(f"          cwd: {cwd or '.'}")
        print(f"          cmd: {_quote_cmd(argv)}")
        return None

    if mode == "local":
        return _run_local_sync(argv, cwd=cwd, job_name=job_name)

    if mode == "slurm":
        return _submit_slurm(argv, log_dir=log_dir, job_name=job_name,
                             sbatch=sbatch, cwd=cwd)

    raise ValueError(f"unknown mode: {mode!r}")


def _run_local_sync(
    argv: Sequence[str], *, cwd: Optional[Path], job_name: str
) -> int:
    """Run synchronously, streaming output. Raises CalledProcessError on failure."""
    print(f"[local] {job_name}")
    print(f"        cwd: {cwd or Path.cwd()}")
    print(f"        cmd: {_quote_cmd(argv)}", flush=True)
    proc = subprocess.run(list(argv), cwd=str(cwd) if cwd else None)
    print(f"[local] {job_name} exit={proc.returncode}")
    if proc.returncode != 0:
        sys.exit(proc.returncode)
    return 0


def _submit_slurm(
    argv: Sequence[str],
    *,
    log_dir: Path,
    job_name: str,
    sbatch: dict[str, Any],
    cwd: Optional[Path],
):
    import submitit  # imported lazily so `local` doesn't pay for it

    log_dir.mkdir(parents=True, exist_ok=True)
    executor = submitit.AutoExecutor(folder=str(log_dir), cluster="slurm")
    executor.update_parameters(
        name=job_name,
        timeout_min=_walltime_minutes(sbatch.get("time", "04:00:00")),
        mem_gb=int(sbatch.get("mem_gb", 5)),
        cpus_per_task=int(sbatch.get("cpus_per_task", 1)),
        slurm_account=sbatch.get("account", "eic"),
        slurm_partition=sbatch.get("partition", "production"),
        nodes=1,
        tasks_per_node=1,
        stderr_to_stdout=False,
    )
    # submitit pickles the callable by reference. A function of this package cannot be
    # imported on the compute node (`analysis/` is not on its sys.path), so the job died
    # with "No module named 'launcher'". CommandFunction lives in submitit itself; it runs
    # the command, streams its output to the job log and raises on a non-zero exit code.
    print(f"[slurm] {job_name} cmd: {_quote_cmd(argv)}", flush=True)
    command = submitit.helpers.CommandFunction([str(a) for a in argv], cwd=str(cwd) if cwd else None, verbose=True)
    return executor.submit(command)


def _quote_cmd(argv: Sequence[str]) -> str:
    return " ".join(shlex.quote(a) for a in argv)


def _walltime_minutes(walltime: str) -> int:
    """Parse `D-HH:MM:SS`, `HH:MM:SS`, or `MM:SS` into total minutes."""
    days = 0
    if "-" in walltime:
        d, walltime = walltime.split("-", 1)
        days = int(d)
    parts = [int(p) for p in walltime.split(":")]
    while len(parts) < 3:
        parts.insert(0, 0)
    hours, minutes, seconds = parts
    return days * 1440 + hours * 60 + minutes + (1 if seconds else 0)
