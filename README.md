# Forecast accuracy and production risk

Two independent planning problems illustrate how to check a forecasting method against a baseline and a simulation against an exact answer.

## Production decision

For the specified discrete demand model, producing 9,000 units maximises expected profit. Compared with 7,800 units, this adds £15,600 in expected profit at the same 10% probability of a loss. The downside is larger. If demand is only 5,000 units, the loss rises from £140,000 to £200,000.

| Units produced | Expected profit | Probability of loss | Simulation mean | Monte Carlo standard error |
| ---: | ---: | ---: | ---: | ---: |
| 7,800 | £36,400 | 10% | £36,420 | £263 |
| 9,000 | £52,000 | 10% | £52,028 | £376 |
| 12,000 | £7,000 | 50% | £6,721 | £692 |

The model uses a £100 sale price, £80 unit cost, £30 salvage value and £100,000 fixed cost. Demand is 5,000, 9,000, 13,000 or 16,000 units with probabilities 0.1, 0.4, 0.3 and 0.2. All quantities share the same 50,000 draws with seed 42. Standard errors describe simulation noise, conditional on these assumptions.

The [tests](test_study.py) enumerate every integer quantity up to maximum demand. Beyond that point each additional unit loses £50. The 9,000-unit alternative extends the original two production scenarios.

### What does the extra production risk buy?

At demand of 5,000 units, the extra 1,200 units all go to salvage. Each costs £80 and recovers £30, so the extra loss is £60,000. At every other demand level in this model, all 1,200 sell at a £20 margin, adding £24,000. Weighting the two outcomes gives **0.9 × £24,000 − 0.1 × £60,000 = £15,600**.

The break-even probability of low demand is 24,000 / 84,000, or **28.6%**. Above that probability, 7,800 units beat 9,000 on expected profit under the same demand levels and costs.

## Monthly prescribing items in Wales

The recovered report gives the first and last ten monthly observations for Memantine Hydrochloride. January 2022 through October 2022 and December 2024 through September 2025 are separate evaluation blocks. The 25 intervening observations are unavailable in those tables.

Each method uses six warm-up months per block and makes four one-step forecasts using only past values. The resulting eight absolute percentage errors per method give the following means.

| Forecast | MAPE |
| --- | ---: |
| Last observation | 3.512% |
| Six-month moving average | 3.849% |
| Exponential smoothing with α = 0.6 | **3.030%** |

The smoother starts at the first observation in each block. These results apply to the eight common forecast dates only. They cannot establish full-series performance or seasonality.

## Reproduce

Python 3.12, standard library only. Run from the repository root.

```bash
python -m unittest -v
python study.py
```

[Inputs and calculations](study.py) use the aggregate observations in Tables 1 and 2 and the discrete demand assumptions in Part B of my Business Analytics coursework. The report and calculation workbook are excluded. [Saved results](results.json) include unrounded expected profit and the simulation estimates. The forecasting series and production scenario are independent.
