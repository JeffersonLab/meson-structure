"""Read LHAPDF6 grid files (format lhagrid1) without the LHAPDF library.

`Grid(path)` holds one member; `xfx(pid, x, Q2)` returns x*f(x, Q2) with cubic splines in log x and log Q
inside each Q subgrid (LHAPDF uses local cubic interpolation; the two agree to well below a per cent).
"""
from pathlib import Path

import numpy as np
from scipy.interpolate import RectBivariateSpline


class Grid:
    def __init__(self, path):
        self.raw = []                       # (x, Q, pids, values) of each subgrid
        for block in (Path(path).read_text().split("---")[1:] if path else []):
            lines = block.strip().splitlines()
            if len(lines) >= 4:
                x, q, pids = np.array(lines[0].split(), float), np.array(lines[1].split(), float), [int(p) for p in lines[2].split()]
                self.raw.append((x, q, pids, np.array(" ".join(lines[3:]).split(), float).reshape(len(x), len(q), len(pids))))
        if self.raw:
            self.build()

    def build(self):
        self.subgrids = []
        for x, q, pids, values in self.raw:
            order = min(3, len(q) - 1)
            splines = {pid: RectBivariateSpline(np.log(x), np.log(q), values[:, :, i], kx=3, ky=order, s=0)
                       for i, pid in enumerate(pids)}
            self.subgrids.append((q[0], q[-1], splines))
        self.pids = sorted(self.subgrids[0][2])

    def xfx(self, pid, x, Q2):
        x, q = np.broadcast_arrays(np.asarray(x, float), np.sqrt(np.asarray(Q2, float)))
        out = np.full(x.shape, np.nan)
        for q_low, q_high, splines in self.subgrids:
            inside = (q >= q_low) & (q <= q_high)
            if inside.any():
                out[inside] = splines[pid](np.log(x[inside]), np.log(q[inside]), grid=False) if pid in splines else 0.0
        return out


def member(directory, index):
    directory = Path(directory)
    return Grid(directory / f"{directory.name}_{index:04d}.dat")


def mean_member(directory, indices):
    """One grid that holds the mean of several members."""
    members = [member(directory, i) for i in indices]
    out = Grid(None)
    out.raw = [(b[0][0], b[0][1], b[0][2], np.mean([v[3] for v in b], axis=0)) for b in zip(*[m.raw for m in members])]
    out.build()
    return out


CHARGE2 = {1: 1 / 9, 2: 4 / 9, 3: 1 / 9, 4: 4 / 9, 5: 1 / 9}


def f2_lo(grid, x, Q2, flavors=(1, 2, 3, 4)):
    """Leading-order F2 = sum of e_q^2 x (q + qbar); the same for a meson and its antiparticle."""
    return sum(CHARGE2[p] * (grid.xfx(p, x, Q2) + grid.xfx(-p, x, Q2)) for p in flavors)
