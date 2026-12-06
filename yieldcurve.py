"""Nelson-Siegel yield curve fitting, plus discount factors and forward rates."""
from __future__ import annotations

import numpy as np
from scipy.optimize import least_squares


def nelson_siegel(tau, beta0, beta1, beta2, lam):
    """Nelson-Siegel zero rate for maturity tau (years). beta0=level, beta1=slope, beta2=curvature."""
    tau = np.asarray(tau, dtype=float)
    x = tau / lam
    slope = (1 - np.exp(-x)) / x
    return beta0 + beta1 * slope + beta2 * (slope - np.exp(-x))


def fit_nelson_siegel(maturities, yields, lam0=2.0):
    """Least-squares fit of the four Nelson-Siegel parameters. Returns (params, rmse)."""
    maturities, yields = np.asarray(maturities, float), np.asarray(yields, float)

    def resid(p):
        return nelson_siegel(maturities, p[0], p[1], p[2], p[3]) - yields

    x0 = [yields[-1], yields[0] - yields[-1], 0.0, lam0]
    sol = least_squares(resid, x0, bounds=([-1, -1, -1, 0.05], [1, 1, 1, 30]))
    return sol.x, float(np.sqrt(np.mean(sol.fun**2)))


def discount_factor(rate, tau):
    """Continuously compounded discount factor."""
    return np.exp(-np.asarray(rate) * np.asarray(tau))


def forward_rate(params, t1, t2):
    """Continuously compounded forward rate between t1 and t2 implied by the fitted curve."""
    r1 = nelson_siegel(t1, *params)
    r2 = nelson_siegel(t2, *params)
    return (r2 * t2 - r1 * t1) / (t2 - t1)
