"""F2 of a hadron from its parton distributions: u, d, s at next-to-leading order (MSbar, mu = Q) and charm with its mass
(photon-gluon fusion at lowest order, mu2 = Q2 + 4 m_c^2). HERA charm data of the proton are 1.30 times this
and 0.73 times massless charm (proton_charm_check.py)."""
import numpy as np
E2 = {1: 1/9, 2: 4/9, 3: 1/9, 4: 4/9}; CF, TR, MC = 4/3, .5, 1.28
gx, gw = np.polynomial.legendre.leggauss(64)

def _run(a, l0, l1, nf):
    b0, b1 = (33 - 2*nf)/(12*np.pi), (153 - 19*nf)/(24*np.pi**2); n = 400; h = (l1 - l0)/n
    d = lambda a: -a*a*(b0 + b1*a)
    for _ in range(n): k1 = d(a); k2 = d(a + h*k1/2); k3 = d(a + h*k2/2); k4 = d(a + h*k3); a += h*(k1 + 2*k2 + 2*k3 + k4)/6
    return a
_cache = {}
def alpha_s(q2, mz=.118):
    """Two-loop running, nf = 4 below 4.5 GeV and 5 above."""
    if q2 not in _cache:
        lb = np.log(4.5**2); a = _run(mz, np.log(91.1876**2), lb, 5); l = np.log(q2); _cache[q2] = _run(a, lb, l, 4 if l < lb else 5)
    return _cache[q2]

def f2_nlo(xf, x, q2, flavours=(1, 2, 3)):
    """(LO, NLO) with massless quarks; xf(pid, x, q2) = x f."""
    S = lambda y: sum(E2[f]*(xf(f, y, q2) + xf(-f, y, q2)) for f in flavours); G = lambda y: sum(E2[f] for f in flavours)*2*xf(21, y, q2)
    lo = float(S(np.array([x]))[0]); tot = 0.
    edges = [x, x + .5*(1 - x), 1 - .05*(1 - x), 1 - 1e-3*(1 - x), 1 - 1e-6*(1 - x)] if x > .2 else [x, 3*x if 3*x < .5 else .5*(x + 1), .5 if 3*x < .5 else .75*(1 - x) + x, .95, .999, 1 - 1e-6]
    edges = sorted(edges); end = edges[-1]
    for l, h in zip(edges[:-1], edges[1:]):
        w = .5*(np.log(h) - np.log(l))*gw; z = np.exp(.5*(np.log(h) - np.log(l))*gx + .5*(np.log(h) + np.log(l))); w = w*z
        s = S(x/z)
        plus = 2*np.log(1 - z)/(1 - z) - 1.5/(1 - z)
        reg = -(1 + z)*np.log(1 - z) - (1 + z*z)/(1 - z)*np.log(z) + 3 + 2*z
        tot += (w*CF*(plus*(s - lo) + reg*s)).sum() + (w*TR*((z*z + (1 - z)**2)*np.log((1 - z)/z) - 1 + 8*z*(1 - z))*G(x/z)).sum()
    L = np.log(1 - x); tot += CF*lo*(L*L - 1.5*L - np.pi**2/3 - 4.5)
    return lo, lo + alpha_s(q2)/(2*np.pi)*tot

def f2_charm(xf, x, q2, m=MC, mu2=None):
    """Glueck-Reya: F2c = 2 e_c^2 (as/2pi) int dz C(z) [y g(y)], y = x/z, z < 1/(1 + 4 m^2/Q2)."""
    mu2 = mu2 or q2 + 4*m*m; r = m*m/q2; hi = 1/(1 + 4*r)
    if x >= hi: return 0.
    l = np.linspace(np.log(x), np.log(hi), 9); out = 0.
    for a, b in zip(l[:-1], l[1:]):
        z = np.exp(.5*(b - a)*gx + .5*(a + b)); w = .5*(b - a)*gw*z
        beta = np.sqrt(np.clip(1 - 4*r*z/(1 - z), 0, 1)); lg = np.log((1 + beta)/np.clip(1 - beta, 1e-15, None))
        c = .5*((z*z + (1 - z)**2 + 4*z*(1 - 3*z)*r - 8*z*z*r*r)*lg + beta*(-1 + 8*z*(1 - z) - 4*z*(1 - z)*r))
        out += (w*c*xf(21, x/z, mu2)).sum()
    return 2*4/9*alpha_s(mu2)/(2*np.pi)*out

def reader(grid):
    """xf(pid, x, q2) inside the x and Q range of the grid (frozen at its edges)."""
    x0 = grid.raw[0][0][0]*1.0001; q0, q1 = grid.raw[0][1][0]**2*1.0001, grid.raw[-1][1][-1]**2*.9999
    return lambda f, y, q: grid.xfx(f, np.clip(y, x0, .99999), min(max(q, q0), q1)) if f in grid.pids else 0*y

def f2(grid, x, q2):
    xf = reader(grid); return f2_nlo(xf, x, q2)[1] + f2_charm(xf, x, q2)
