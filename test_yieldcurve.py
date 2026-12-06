import numpy as np
import pytest

from yieldcurve import discount_factor, fit_nelson_siegel, forward_rate, nelson_siegel


def test_limits():
    p = (0.05, -0.02, 0.01, 2.0)
    assert nelson_siegel(1e-6, *p) == pytest.approx(0.05 - 0.02, abs=1e-5)  # level + slope at the short end
    assert nelson_siegel(500, *p) == pytest.approx(0.05, abs=1e-3)  # level at the long end


def test_recovers_known_parameters():
    true = (0.05, -0.02, 0.015, 1.8)
    m = np.array([0.25, 0.5, 1, 2, 3, 5, 7, 10, 20, 30])
    est, rmse = fit_nelson_siegel(m, nelson_siegel(m, *true))
    assert rmse < 1e-8
    assert nelson_siegel(m, *est) == pytest.approx(nelson_siegel(m, *true), abs=1e-7)


def test_forward_consistent_with_zero_rates():
    p = (0.05, -0.02, 0.01, 2.0)
    f = forward_rate(p, 2, 5)
    lhs = discount_factor(nelson_siegel(5, *p), 5)
    rhs = discount_factor(nelson_siegel(2, *p), 2) * np.exp(-f * 3)
    assert lhs == pytest.approx(rhs, rel=1e-12)
