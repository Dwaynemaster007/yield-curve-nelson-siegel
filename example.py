"""Fit a Nelson-Siegel curve to an ILLUSTRATIVE set of yields and save a chart.

The yields below are made-up, hand-typed numbers for demonstration. They are NOT
market data. Replace them with real observed yields (for example, government bond
or treasury bill yields) to use this on real data.
"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from yieldcurve import fit_nelson_siegel, forward_rate, nelson_siegel

maturities = np.array([0.25, 0.5, 1, 2, 3, 5, 7, 10, 15, 20])
yields = np.array([0.0405, 0.0412, 0.0425, 0.0441, 0.0452, 0.0468, 0.0479, 0.0490, 0.0498, 0.0501])

params, rmse = fit_nelson_siegel(maturities, yields)
print("beta0 (level), beta1 (slope), beta2 (curvature), lambda:", np.round(params, 5))
print(f"RMSE: {rmse * 1e4:.2f} bp")
print("1y-2y forward rate:", f"{forward_rate(params, 1, 2):.4%}")

grid = np.linspace(0.1, 20, 200)
plt.figure(figsize=(7, 4))
plt.scatter(maturities, yields * 100, label="Illustrative yields", color="black")
plt.plot(grid, nelson_siegel(grid, *params) * 100, label="Nelson-Siegel fit")
plt.xlabel("Maturity (years)")
plt.ylabel("Yield (%)")
plt.title("Nelson-Siegel fit to illustrative yields")
plt.legend()
plt.tight_layout()
plt.savefig("curve.png", dpi=150)
