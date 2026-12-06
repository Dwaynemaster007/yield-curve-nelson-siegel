# Yield Curve: Nelson-Siegel

Fit a Nelson-Siegel curve to observed yields and derive discount factors and forward rates.

Part of my path toward quantitative finance and treasury work. I'm Thubelihle Dlamini, a Pricing Analyst and MSc Financial Engineering student.

> **The yields in `example.py` are illustrative numbers I typed in. They are not market data.** Replace them with real observed yields to use the model on real data.

## What's inside

- `nelson_siegel(tau, beta0, beta1, beta2, lam)`: level, slope and curvature factors
- `fit_nelson_siegel(maturities, yields)`: bounded least-squares fit, returns parameters and RMSE
- `forward_rate(params, t1, t2)`: forward rate implied by the fitted curve
- `discount_factor(rate, tau)`: continuously compounded discount factor

## Run it

```bash
pip install -r requirements.txt
python example.py      # prints the fit and saves curve.png
pytest
```

The tests confirm the short- and long-end limits, that the fit recovers known parameters from noiseless data, and that forward rates are consistent with the zero curve.

## Licence

MIT
